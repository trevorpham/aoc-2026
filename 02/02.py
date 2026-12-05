from pathlib import Path

input = (Path(__file__).parent / "input.txt").read_text().splitlines()[0]

all_colors: str = "roygbv"

color: dict[str, int] = {c: i for i, c in enumerate(all_colors)}
color_count: dict[str, int] = {c: 0 for c in all_colors}
for c in input:
    color_count[c] += 1

def distance(src: int, dst: int) -> int:
    diff: int = dst - src
    if diff <= 0:
        return diff + 6
    return diff

def p1_distance() -> int:
    total_distance: int = color[input[0]]
    for s in range(len(input) - 1):
        current: str = input[s]
        next: str = input[s+1]
        total_distance += distance(src=color[current], dst=color[next])
    return total_distance

def p2_distance() -> int:
    total_distance: int = 0
    current_color: int = color['r']
    if color_count['r'] > 0:
        total_distance += len(all_colors)

    while current_color > -len(all_colors):
        current_color_count: int = color_count[all_colors[current_color]]
        total_distance += (current_color_count - 1) * len(all_colors)

        next_color: int = current_color - 1
        color_change_dist = len(all_colors) - 1
        while color_count[all_colors[next_color]] <= 0:
            next_color -= 1
            color_change_dist -= 1

        if next_color > -len(all_colors):
            total_distance += color_change_dist

        current_color = next_color

    return total_distance

print(f"Part 1: {p1_distance()}")
print(f"Part 2: {p2_distance()}")