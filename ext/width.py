"""How wide the coach's text table may be."""

import shutil


def table_width(limit: int = 100) -> int:
    """The terminal's width in columns, at most `limit`."""
    columns, _rows = shutil.get_terminal_size()
    return min(columns, limit)
