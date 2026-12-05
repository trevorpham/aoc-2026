from pathlib import Path

map: list[str] = (Path(__file__).parent / "input.txt").read_text().splitlines()
count: int = 0

for i, row in enumerate(map[:len(map)-1]):
    for j, cell in enumerate(row[:len(row)-1]):
        if cell == '#':
            for side_len in range(1, min(len(row)-j, len(map)-i)):
                # each '#' is potentially the top left corner of a square
                if (
                    map[i][j+side_len] == '#' and
                    map[i+side_len][j] == '#' and
                    map[i+side_len][j+side_len] == '#'
                ):
                    count += 1

print(f"Part 1: {count}")

#map: list[str] = (Path(__file__).parent / "sample.txt").read_text().splitlines()

count = 0
for i, row in enumerate(map[:len(map)-1]):
    for j, cell in enumerate(row[:len(row)-1]):
        if cell == '#':
            for side_len in range(1, len(row)):
                for k in range(side_len):
                    try: # check bounds
                        top_right = map[i+k][j+side_len-k]
                        bot_right = map[i+side_len-k][j-k]
                        bot_left = map[i+side_len][j+side_len-2*k]

                        if (j-k < 0 or j+side_len-k < 0 or j+side_len-2*k < 0):
                            raise IndexError("Negative indices are not allowed for checking rotations")
                    except IndexError:
                        continue

                    if (
                        top_right == '#' and
                        bot_right == '#' and
                        bot_left == '#'
                    ):
                        count += 1

print(f"Part 2: {count}")