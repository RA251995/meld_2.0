# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 2 of the License, or (at
# your option) any later version.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
# General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.

"""Helpers for pushing only the selected lines of a change

This follows Beyond Compare's "Copy to Right" with a selection: only the
selected lines are copied, and each one replaces the line it's aligned
with in the other pane.
"""

from typing import NamedTuple, Optional, Tuple

from gi.repository import Gtk


class LineSelection(NamedTuple):
    #: First selected line
    start: int
    #: Line after the last selected line
    end: int
    #: Whether the selection reaches the start of the buffer
    at_start: bool
    #: Whether the selection reaches the end of the buffer
    at_end: bool


def get_selected_lines(buf: Gtk.TextBuffer) -> Optional[LineSelection]:
    """Get the lines selected in buf, or None if there's no selection

    A partially selected line counts as selected, except that a
    selection ending at the very start of a line doesn't include that
    line.
    """
    bounds = buf.get_selection_bounds()
    if not bounds:
        return None
    start_it, end_it = bounds
    start = start_it.get_line()
    end = end_it.get_line()
    if end_it.get_line_offset() > 0 or end == start:
        end += 1
    return LineSelection(start, end, start_it.is_start(), end_it.is_end())


ChunkEdit = Tuple[int, int, int, int]


def selection_chunk_edit(
        chunk, selection: LineSelection) -> Optional[ChunkEdit]:
    """Work out how pushing a selection affects one chunk

    Lines in a chunk are aligned by position. Where one side of a chunk
    is shorter, it's padded at its end with filler, as Beyond Compare
    shows it. A selected line aligned with filler is inserted, and
    selecting across the filler on the source side deletes the lines
    it's aligned with. Selecting all of a chunk's source lines replaces
    the whole chunk, as pushing the chunk would.

    Returns (src_start, src_end, dst_start, dst_end), meaning "replace
    lines dst_start:dst_end of the destination with lines
    src_start:src_end of the source", or None if the selection doesn't
    touch the chunk.
    """
    sel_start, sel_end, at_start, at_end = selection
    src_len = chunk.end_a - chunk.start_a
    dst_len = chunk.end_b - chunk.start_b

    # Whether the selection spans the filler at the end of the source
    # side of the chunk, i.e., the gap before line chunk.end_a.
    gap = chunk.end_a
    spans_gap = (
        (sel_start < gap or at_start) and (gap < sel_end or at_end))

    if src_len == 0:
        if not spans_gap:
            return None
        return (gap, gap, chunk.start_b, chunk.end_b)

    src_start = max(chunk.start_a, sel_start)
    src_end = min(chunk.end_a, sel_end)
    if src_start >= src_end:
        return None

    whole_chunk = (src_start == chunk.start_a and src_end == chunk.end_a)
    if whole_chunk or (spans_gap and src_len < dst_len):
        dst_end = chunk.end_b
    else:
        dst_end = chunk.start_b + min(src_end - chunk.start_a, dst_len)
    dst_start = chunk.start_b + min(src_start - chunk.start_a, dst_len)
    return (src_start, src_end, dst_start, dst_end)
