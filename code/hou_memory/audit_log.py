"""What is saved of a turn's memory record.

The engine's record of a turn lists every memory with its text and every
link path that reaches it. Saved whole, a world runs to hundreds of MB, and
most of that is paths no tool reads and text that is saved again every turn.

The saved record keeps every memory and every score. A memory that came to
mind, with links or without, keeps all its paths. Any other memory keeps its
strongest path. A memory's text is left out, because it is in the being's
memory file (<tag>_hou_memory.json), which is written every turn. The engine
and what a being recalls are not touched. FULL_AUDIT=1 saves the record whole.
"""
import os


def slim(event: dict, text_elsewhere=None) -> dict:
    """The record of one turn as it is saved. The engine's record is not changed.
    text_elsewhere: the ids of memories whose text is in the being's memory file.
    None means all of them, which is true while a world runs."""
    if os.environ.get("FULL_AUDIT"):
        return event
    rows = []
    for row in event.get("rows", []):
        keep = dict(row)
        if not (row.get("selected") or row.get("selected_without_graph")) and len(row.get("routes") or []) > 1:
            keep["routes"] = row["routes"][:1]  # strongest first
        if text_elsewhere is None or row.get("id") in text_elsewhere:
            keep.pop("text", None)
        rows.append(keep)
    return {**event, "rows": rows}


def with_text(event: dict, memories) -> dict:
    """A saved record with each memory's text put back, from the being's memory file."""
    texts = {m.get("memory_id"): m.get("text", "") for m in memories or []}
    return {**event, "rows": [row if "text" in row else {**row, "text": texts.get(row.get("id"), "")}
                              for row in event.get("rows", [])]}
