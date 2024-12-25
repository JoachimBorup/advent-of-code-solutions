import re
import sys

wires, gates = sys.stdin.read().strip().split('\n\n')
wires = {w: int(v) for w, v in (line.split(': ') for line in wires.split('\n'))}
gates = {out: (a, op, b) for a, op, b, out in (re.findall(r'\w+', line) for line in gates.split('\n'))}

def get_value(wire):
    if wire in wires:
        return wires[wire]

    a, op, b = gates[wire]
    if op == 'AND':
        wires[wire] = get_value(a) & get_value(b)
    elif op == 'OR':
        wires[wire] = get_value(a) | get_value(b)
    elif op == 'XOR':
        wires[wire] = get_value(a) ^ get_value(b)
    else:
        raise ValueError(f'Unknown gate: {op}')

    return wires[wire]

z_wires = sorted((wire for wire in gates if wire[0] == 'z'), reverse=True)
highest_z = max(z_wires, key=lambda w: int(w[1:]))

wrong_wires = set()
for out, (a, op, b) in gates.items():
    # z wires are only produced by XOR gates
    if out.startswith('z') and op != 'XOR' and out != highest_z:
        wrong_wires.add(out)

    # XOR gates must have inputs from x and y wires, or output to z wires
    if op == 'XOR' and not {'x', 'y'} & {a[0], b[0]} and not out.startswith('z'):
        wrong_wires.add(out)

    # Wires from AND gates are only used in OR gates
    if op == 'AND' and 'x00' not in [a, b]:
        for s_a, s_op, s_b in gates.values():
            if s_op != 'OR' and out in [s_a, s_b]:
                wrong_wires.add(out)

    # Wires from XOR gates are never used in OR gates
    if op == 'XOR':
        for s_a, s_op, s_b in gates.values():
            if s_op == 'OR' and out in [s_a, s_b]:
                wrong_wires.add(out)

print(f"Part 1: {int(''.join(str(get_value(wire)) for wire in z_wires), 2)}")
print(f"Part 2: {','.join(sorted(wrong_wires))}")
