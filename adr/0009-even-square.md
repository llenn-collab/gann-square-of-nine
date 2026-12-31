# ADR-0009: The even square

Status: ACCEPTED (Run 3). Closes GAP-002.

**1. Three plates, one numbering.** Plates pp. 415, 416 and 417 all put 1 to 4 in a 2 x 2 block and start each ring at the 0 degree line. Every number has the same ring, step and angle on all three.

**2. Two ways of drawing it.** On p. 415 zero degrees is on the left and the numbers run clockwise, as on the odd chart p. 402. On pp. 416 and 417 zero degrees is on the right and the numbers run counterclockwise. The second is the mirror image of the first. This is the toggle `chart_layout`. The default is `clockwise_from_left`, because it matches the base chart.

**3. Which cells are on a line.** ADR-0007 is applied without change. Because the lines meet at a corner of four cells, only the diagonals go through cell centers. The other twelve lines return no cells. This is how the lines are drawn on the plates, and no page lists cells for those twelve lines on an even square.

**4. Price.** Each plate writes a price in every cell, rising by the same amount per cell: 12 on p. 415, 30 on p. 416, and 25 from a base of 1500 on p. 417. The rule is specified. The base and step are inputs, because no page says how to choose them. The defaults 0 and 1 are an engineering choice.

**5. Only one way.** The price of a cell is specified. The cell of a price that falls between two cells is not, because no page says how to round it.

**6. New input check.** `E_PARAMS_INVALID` was added, because this profile takes different `boundary_params` from the odd square. It adds no rule to the charts.
