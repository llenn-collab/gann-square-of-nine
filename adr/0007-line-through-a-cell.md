# ADR-0007: When a line passes through a cell

Status: ACCEPTED (Run 2). Closes GAP-007.

**Decision.** A line passes through a cell when it goes through the center of that cell.

**Why.** This is what the specified lines do. On the spiral, the 22 1/2 degree lines go through cell centers on even rings and between two cells on odd rings, where no cell is on them (CK-6b).

**What it settles.** Plate p. 405 has four more lines, which join the middle of each side of the 19 x 19 square to the middle of the next side. They were checked on an enlarged view. The square is 19 cells wide, so the middle of a side is the middle of a cell edge, and each line runs between neighbouring cells: at the height of every row center it is exactly on the border of two columns. It goes through no cell center, so no cell is on it and `line_ids` never names it. No page names any number on these lines.
