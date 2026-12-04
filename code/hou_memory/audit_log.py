"""What is saved of a turn's memory record.

The engine's record of a turn lists every memory with every link path that
reaches it. Saved whole, the paths are 60 to 84 in 100 of a world's files and
a world runs to hundreds of MB. No tool reads most of them.

The saved record keeps every memory and every score. A memory that came to
mind, with links or without, keeps all its paths. Any other memory keeps its
strongest path. The engine and what a being recalls are not touched.
FULL_AUDIT=1 saves the record whole.
"""
import os


def slim(event: dict) -> dict:
    """The record of one turn as it is saved. The engine's record is not changed."""
    if os.environ.get("FULL_AUDIT"):
        return event
    rows = []
    for row in event.get("rows", []):
        if not (row.get("selected") or row.get("selected_without_graph")) and len(row.get("routes") or []) > 1:
            row = {**row, "routes": row["routes"][:1]}  # strongest first
        rows.append(row)
    return {**event, "rows": rows}
