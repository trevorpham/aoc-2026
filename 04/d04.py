from pathlib import Path

barcodes: list[str] = (Path(__file__).parent / "input.txt").read_text().splitlines()

# returns true if char and target are equal. '?' is a wildcard.
def match_char(char: str, target: str) -> bool:
    return char == target or char == '?' or target == '?'

# returns true if the two words are equal.
def match_repeat_pattern(pattern: str, text: str) -> bool:
    for cursor in range(0, len(text), len(pattern)):
        for i, char in enumerate(pattern):
            if cursor+i < len(text) and not match_char(char, text[cursor+i]):
                return False
    return True

def shortest_instruction_length(text: str) -> int:
    n: int = len(text)
    for length in range(1, n+1):
        for cursor in range(length, n, length):
            current: str = text[cursor:cursor+length]
            previous_slices: list[str] = [text[lookback:lookback+length] for lookback in range(0, cursor, length)]
            if len(current) < length:
                current += '?' * (length - len(current))
            if not all(match_repeat_pattern(current, previous) for previous in previous_slices):
                break
            if cursor+length >= n:
                return length
            
    return n

def solve_part_1() -> int:
    sum: int = 0
    for word in barcodes:
        sum += shortest_instruction_length(word)
    return sum

def solve_part_2() -> int:
    barcode = "".join(barcodes)
    return shortest_instruction_length(barcode)

if __name__ == "__main__":
    print(f"Part 1: {solve_part_1()}")
    print(f"Part 2: {solve_part_2()}")
