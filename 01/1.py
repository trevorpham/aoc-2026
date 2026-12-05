input: list[str] = []
with open("1.txt", "r") as f:
    line: str = f.readline()
    while line:
        input.append(line[:-1])
        line = f.readline()

counts: dict[str, int] = {}

for n in input:
    counts[n] = counts.get(n, 0) + 1

largest: list[tuple[str, int]] = []
for _ in range(min(3, len(counts))):
    max_key: str = max(counts, key=counts.get)
    largest.append((max_key, counts.pop(max_key)))

product: int = 1
for x in largest:
    product *= int(x[0])

print(product)
