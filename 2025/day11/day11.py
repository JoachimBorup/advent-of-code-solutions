import sys

graph = {
    device: outputs.split()
    for line in sys.stdin
    for device, outputs in [line.split(":")]
}

def count_paths(start: str, required_nodes: list[str]) -> int:
    node_bits = {node: 1 << i for i, node in enumerate(required_nodes)}
    full_mask = (1 << len(required_nodes)) - 1  # all bits set means all required nodes visited
    memo = {}

    def dfs(node, mask):
        if node in node_bits:
            mask |= node_bits[node]
        if node == "out":
            return 1 if mask == full_mask else 0

        key = (node, mask)
        if key in memo:
            return memo[key]

        total = 0
        for next in graph[node]:
            total += dfs(next, mask)

        memo[key] = total
        return total

    return dfs(start, 0)

print(f"Part 1: {count_paths("you", [])}")
print(f"Part 2: {count_paths("svr", ["fft", "dac"])}")
