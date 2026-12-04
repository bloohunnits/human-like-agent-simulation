"""Exercise the actual TerraLingua agent and prompt path with a scripted client."""
import copy
import json
import math
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

from associative_memory import MemoryConfig
from audit_log import slim, with_text
from entity_tags import extract_entities
from memory_agent import HouMemoryAgent
from variants import VARIANTS
try:
    from core.utils.llm_client import Response
except ImportError:  # these drive the older engine's agent; run them with code/terralingua/.venv
    raise unittest.SkipTest("needs the older engine in code/terralingua")


class ScriptedClient:
    def __init__(self):
        self.prompts = []

    def get_response(self, messages, chat_params):
        self.prompts.append(messages[-1]['content'])
        return Response(json.dumps({'action':'move', 'params':{'direction':'stay'},
                                    'message':'', 'internal_memory':'Wait here.'}), 0, 0)


def observation():
    return {'observation': {(0,0): [], (1,0): ['Ben(blue)', 'A(text): marker']},
            'message':{}, 'inventory':[], 'vision_radius':1, 'energy':100,
            'time':100, 'named_places':['well']}


class AgentTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.embedding = patch.object(HouMemoryAgent, '_shared_embedder', lambda _: np.array([.2, math.sqrt(.96)]))
        self.embedding.start()
        self.cfg = patch.object(HouMemoryAgent, 'memory_config', MemoryConfig())
        self.cfg.start()

    def tearDown(self):
        self.embedding.stop(); self.cfg.stop(); self.tmp.cleanup()

    def agent(self):
        return HouMemoryAgent(agent_name='Ada', agent_tag='being0', log_dir=Path(self.tmp.name), verbose=0)

    def run_step(self, agent, tick=100, client=None):
        client = client or ScriptedClient()
        action = agent.select_action(copy.deepcopy(observation()), {'move': {'params': {'direction':'stay'}}},
                                     0, {}, tick, {}, client)
        return action, client

    def test_wrapper_reads_tags_with_the_shared_reader(self):
        agent = self.agent()
        give = {'action': 'give', 'params': {'target': 'Cleo', 'amount': 5}}
        self.assertEqual(agent._extract_entities(observation(), {}),
                         {'people': ['Ben'], 'artifacts': ['marker'], 'places': ['well']})
        self.assertEqual(agent._extract_entities(observation(), give), extract_entities(observation(), give))
        self.assertEqual(agent._extract_entities(observation(), give)['people'], ['Ben', 'Cleo'])

    def test_energy_rise_is_recorded_and_survives_checkpoint(self):
        agent = self.agent()

        def step(agent, tick, energy):
            obs = observation(); obs['energy'] = energy; obs['time'] = tick
            agent.select_action(obs, {'move': {'params': {'direction': 'stay'}}}, 0, {}, tick, {}, ScriptedClient())

        step(agent, 100, 100)      # nothing to compare on the first tick
        step(agent, 101, 99)       # the per-tick drain
        step(agent, 102, 119.0)    # a gift or food
        texts = [m.text for m in agent.hou_store.memories]
        self.assertTrue(all('Energy rose' not in t for t in texts[:2]))
        self.assertIn('Energy rose from 99 to 119.', texts[2])
        state = agent.get_state_ckpt()
        self.assertEqual(state['associative_memory']['last_energy'], 119.0)
        fresh = self.agent()
        fresh.set_state_ckpt(state)
        step(fresh, 103, 118)      # a drain after the restore
        step(fresh, 104, 118.004)  # below the rounding floor, no line
        step(fresh, 105, 119.5)
        texts = [m.text for m in fresh.hou_store.memories][3:]
        self.assertTrue(all('Energy rose' not in t for t in texts[:2]))
        self.assertIn('Energy rose from 118 to 119.5.', texts[2])

    def test_energy_drop_beyond_drain_is_recorded(self):
        agent = self.agent()

        def step(tick, energy):
            obs = observation(); obs['energy'] = energy; obs['time'] = tick
            agent.select_action(obs, {'move': {'params': {'direction': 'stay'}}}, 0, {}, tick, {}, ScriptedClient())

        step(100, 100)
        step(101, 99)    # the per-tick drain, no line
        step(102, 93)    # a theft of 5 on top of the drain
        step(103, 92)
        texts = [m.text for m in agent.hou_store.memories]
        self.assertTrue(all('Energy fell' not in t for t in texts[:2]))
        self.assertIn('Energy fell from 99 to 93.', texts[2])
        self.assertNotIn('Energy fell', texts[3])

    def test_recovered_episode_enters_real_prompt_and_learning_is_persisted(self):
        agent = self.agent()
        memory = agent.memory_engine.add('Omar showed me the berry patch.', 0, {'entities':{'places':['well']}})
        memory.embedding = np.array([1.,0.])
        agent.history = [({'observation':'HIDDEN HISTORY SENTINEL','message':'','inventory':'','energy':1,'time':1}, 'move','','',{})]
        action, client = self.run_step(agent)
        self.assertIn('Omar showed me the berry patch.', client.prompts[0])
        self.assertNotIn('HIDDEN HISTORY SENTINEL', client.prompts[0])
        self.assertNotIn('recall_odds=', client.prompts[0])
        self.assertIn('Visible named places: well', client.prompts[0])
        self.assertEqual(memory.t_last_recalled,100)
        self.assertEqual(agent.memory_engine.last_event['selected'], [memory.memory_id])
        self.assertEqual(len(agent.memory_engine.last_event['edge_updates']),1)
        payload = json.loads(agent._hou_dump_path().read_text())
        self.assertEqual(payload['associative'], agent.memory_engine.to_dict())
        self.assertEqual(len(agent._audit_path().read_text().splitlines()),1)
        self.assertEqual(agent.hou_store.memories[-1].meta['entities']['people'], ['Ben'])
        self.assertTrue(agent.hou_store.memories[-1].text.startswith('Chose action'))
        # Repeat request: no API, new record, or second reinforcement.
        state = copy.deepcopy(agent._memory_payload())
        self.run_step(agent, client=client)
        self.assertEqual(len(client.prompts),1)
        self.assertEqual(agent._memory_payload(),state)

    def test_the_saved_record_is_the_slim_form_and_full_audit_saves_it_whole(self):
        for full in (False, True):
            agent = self.agent()
            for i in range(4):
                agent.memory_engine.add(f'Ben and Omar met at the well, time {i}.', i, {'entities': {'people': ['Ben'], 'places': ['well']}})
            with patch.dict(os.environ, {'FULL_AUDIT': '1'} if full else {}):
                if not full:
                    os.environ.pop('FULL_AUDIT', None)
                self.run_step(agent)
            saved = json.loads(agent._audit_path().read_text().splitlines()[-1])
            event = json.loads(json.dumps(agent.memory_engine.last_event, default=str))
            self.assertEqual(saved, event if full else json.loads(json.dumps(slim(event))))
            self.assertEqual([r['id'] for r in saved['rows']], [r['id'] for r in event['rows']])
            self.assertEqual(saved['selected'], event['selected'])
            agent._audit_path().unlink()

    def test_world_checkpoint_wins_over_newer_dump(self):
        agent = self.agent()
        self.run_step(agent, 100)
        checkpoint = copy.deepcopy(agent.get_state_ckpt())
        self.run_step(agent, 101)
        self.assertEqual(json.loads(agent._hou_dump_path().read_text())['completed_tick'],101)
        restored = self.agent()
        restored.set_state_ckpt(checkpoint)
        self.assertEqual(restored._completed_tick,100)
        self.assertEqual(len(restored.hou_store.memories),1)
        self.assertEqual(restored.memory_engine.to_dict(),checkpoint['associative_memory']['associative'])
        self.run_step(restored,101)
        self.assertEqual(restored._memory_payload(),agent._memory_payload())

    def test_variant_engine_runs_and_survives_checkpoint(self):
        actr = VARIANTS['actr'].engine
        with patch.object(HouMemoryAgent, 'memory_engine_class', actr):
            agent = self.agent()
            self.run_step(agent, 100)
            restored = self.agent()
            restored.set_state_ckpt(copy.deepcopy(agent.get_state_ckpt()))
            self.assertIs(type(agent.memory_engine), actr)
            self.assertIs(type(restored.memory_engine), actr)
            self.run_step(agent, 101)
            self.run_step(restored, 101)
            self.assertEqual(restored._memory_payload(), agent._memory_payload())

    def test_missing_checkpoint_state_fails_instead_of_empty_overwrite(self):
        agent = self.agent()
        checkpoint = agent.get_state_ckpt()
        del checkpoint['associative_memory']
        with self.assertRaisesRegex(ValueError,'synchronized'):
            agent.set_state_ckpt(checkpoint)

    def test_true_token_budget_and_plan_limit(self):
        agent = self.agent()
        huge = 'UNSELECTED ' * 800
        agent.memory_engine.add(huge,0,{'entities':{'places':['well']}})
        agent.memory_engine.add('Short eligible episode.',0,{'entities':{'places':['well']}})
        _, client = self.run_step(agent)
        self.assertNotIn('UNSELECTED',client.prompts[0])
        self.assertIn('Short eligible episode.',client.prompts[0])
        self.assertLessEqual(agent.memory_engine.last_event['token_count'],600)

    def test_failed_transport_retry_uses_original_selection(self):
        agent = self.agent()
        agent.memory_engine.add('Omar memory',0,{'entities':{'places':['well']}})
        bad = ScriptedClient()
        bad.get_response = lambda **kw: (_ for _ in ()).throw(RuntimeError('transport'))
        with self.assertRaises(RuntimeError):
            self.run_step(agent, client=bad)
        counts = [m.recall_count for m in agent.hou_store.memories]
        self.run_step(agent)
        self.assertEqual(agent.hou_store.memories[0].recall_count,counts[0])
        self.assertEqual(len(agent._audit_path().read_text().splitlines()),1)

    def test_plan_token_cap_and_retrieval_echo_guard(self):
        agent = self.agent()
        agent.current_plan = 'Visit the well.'
        echo = 'Current plan: Visit the well.\nWhat comes to mind:\n- an old episode'
        self.assertEqual(agent.validate_internal_memory(echo), agent.current_plan)
        long_plan = 'Walk north. ' * 200
        clipped = agent.validate_internal_memory(long_plan)
        self.assertLessEqual(agent._count_tokens(clipped),agent.internal_memory_size)
        self.assertTrue(clipped.startswith('Walk north.'))
        with patch.object(HouMemoryAgent, 'plan_notes', True):
            planner = self.agent()
        self.assertLessEqual(planner._count_tokens(planner.validate_internal_memory(long_plan)),60)
        self.assertIn('Plan (the internal_memory field)', planner.system_prompt)

    def test_audit_endpoint_reports_actual_trace_and_prompt(self):
        import webapp
        agent = self.agent()
        self.run_step(agent)
        with patch.dict(webapp.STATE, {'experiment_dir':agent.logger.log_dir,
                                      'stores':{'being0':agent.hou_store}, 'tag':'being0'}, clear=True):
            client = webapp.app.test_client()
            data = client.get('/api/live_audit').get_json()
            self.assertEqual(data['trace'],agent.memory_engine.last_event)
            self.assertIn('What comes to mind',data['agent_step']['input_prompt'])
            self.assertEqual(client.get('/api/live_audit?agent=../../x').status_code,400)
            with client.get('/audit') as response:
                self.assertEqual(response.status_code,200)

    def test_audit_endpoint_shows_an_earlier_turn_with_its_text(self):
        import webapp
        agent = self.agent()
        agent.memory_engine.add('Omar showed me the berry patch.', 0, {'entities':{'places':['well']}})
        self.run_step(agent)
        first = json.loads(json.dumps(agent.memory_engine.last_event, default=str))
        self.run_step(agent, tick=101)
        self.assertNotIn('text', json.loads(agent._audit_path().read_text().splitlines()[0])['rows'][0])
        with patch.dict(webapp.STATE, {'experiment_dir':agent.logger.log_dir,
                                      'stores':{'being0':agent.hou_store}, 'tag':'being0'}, clear=True):
            trace = webapp.app.test_client().get('/api/live_audit?tick=100').get_json()['trace']
        self.assertEqual(trace, json.loads(json.dumps(with_text(slim(first), agent.hou_store.to_dicts()))))
        self.assertEqual([r['text'] for r in trace['rows']], [r['text'] for r in first['rows']])
        self.assertTrue(all(r['text'] for r in trace['rows']))


if __name__ == '__main__':
    unittest.main()
