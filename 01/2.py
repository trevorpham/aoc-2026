input: list[str] = []
with open("1.txt", "r") as f:
    line: str = f.readline()
    while line:
        input.append(line[:-1])
        line = f.readline()

counts: dict[str, int] = {}

for n in input:
    counts[n] = counts.get(n, 0) + 1

smallest: list[tuple[str, int]] = []
for _ in range(min(3, len(counts))):
    min_key: str = min(counts, key=counts.get)
    smallest.append((min_key, counts.pop(min_key)))

product: int = 1
for x in smallest:
    product *= int(x[0])

print(product)
