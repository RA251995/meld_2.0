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

"""Work out which identical stretches of a comparison to fold away

Folding is calculated against a reference pane (the middle pane in a
three-way comparison, otherwise the left pane). Between changes every
pane holds the same lines, so a fold hides the same number of lines at
corresponding positions in each pane, which keeps the panes aligned.
"""

from typing import Dict, Iterable, List, NamedTuple, Optional, Sequence

#: Unchanged lines kept visible on each side of a change
FOLD_CONTEXT_LINES = 3

#: Don't bother folding fewer lines than this
FOLD_MIN_HIDDEN_LINES = 4


class Fold(NamedTuple):
    #: The first hidden line in each pane
    starts: Sequence[int]
    #: The number of hidden lines, the same in every pane
    length: int
    #: Whether the fold runs to the end of the files. Files can differ
    #: in whether they end with a newline, so such a fold should hide
    #: everything from its start in each pane.
    at_end: bool = False

    def contains(self, pane: int, line: int) -> bool:
        return self.starts[pane] <= line < self.starts[pane] + self.length


def calculate_folds(
    changes: Iterable[Dict[int, Optional[object]]],
    reference: int,
    line_counts: Sequence[int],
    context: int = FOLD_CONTEXT_LINES,
    min_hidden: int = FOLD_MIN_HIDDEN_LINES,
) -> List[Fold]:
    """Calculate the folds for the unchanged stretches of a comparison

    :param changes: The changes in order. Each maps every non-reference
        pane to the chunk between the reference pane and that pane
        (with the reference pane on the chunk's "a" side), or None if
        that pane doesn't change there.
    :param reference: The pane that the chunks are relative to
    :param line_counts: The number of lines in each pane
    """
    num_panes = len(line_counts)
    others = [p for p in range(num_panes) if p != reference]

    # Where each pane's previous change ended, and how far each pane's
    # line numbers are offset from the reference pane's.
    prev_ends = [0] * num_panes
    offsets = [0] * num_panes

    # Unchanged stretches, as their start line in each pane and length
    gaps = []

    for change in changes:
        chunks = [c for c in change.values() if c is not None]
        if not chunks:
            continue
        ref_start = min(c.start_a for c in chunks)
        ref_end = max(c.end_a for c in chunks)

        starts = [0] * num_panes
        ends = [0] * num_panes
        starts[reference], ends[reference] = ref_start, ref_end
        for pane in others:
            chunk = change.get(pane)
            if chunk is not None:
                before = chunk.start_b - chunk.start_a
                after = chunk.end_b - chunk.end_a
            else:
                before = after = offsets[pane]
            starts[pane] = ref_start + before
            ends[pane] = ref_end + after
            offsets[pane] = after

        gaps.append((list(prev_ends), ref_start - prev_ends[reference]))
        prev_ends = ends

    # The stretch after the last change runs to the end of the files
    tail = min(count - end for count, end in zip(line_counts, prev_ends))
    gaps.append((list(prev_ends), max(tail, 0)))

    folds = []
    for index, (gap_starts, length) in enumerate(gaps):
        is_first = index == 0
        is_last = index == len(gaps) - 1

        # Keep context around changes, but there's no need for context
        # against the start or end of the files. If the files have no
        # changes at all, keep the top few lines so there's something
        # to show.
        lead = 0 if is_first and not is_last else context
        trail = 0 if is_last else context

        hidden = length - lead - trail
        if hidden < min_hidden:
            continue
        starts = tuple(s + lead for s in gap_starts)
        folds.append(Fold(starts, hidden, at_end=is_last))

    return folds
