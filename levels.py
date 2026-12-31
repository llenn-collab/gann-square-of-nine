from gann_square_of_nine import calculate

def ask(operation, **numbers):
    return calculate({
        "lineage_profile": "odd_square_center_1",
        "boundary_params": {"center_value": 1},
        "inputs": {"module": "spiral_square", "operation": operation,
                   "input_ports": {"calendrical": None}, **numbers},
    }).output["result"]

price = 24150
ring = ask("locate_cell", cell_value=price)["ring"]
levels = []
for line in range(16):
    row = ask("ray_series", ray_index=line, ring_from=max(1, ring - 1), ring_to=ring + 1)
    angle = row["angle"]["num"] / row["angle"]["den"]
    levels += [(cell["cell_value"], angle) for cell in row["cells"]]
levels.sort()
print("below:", [x for x in levels if x[0] < price][-3:])
print("above:", [x for x in levels if x[0] >= price][:3])
