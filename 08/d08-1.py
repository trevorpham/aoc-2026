from math import isqrt

# 2026 Day 8 Part 1
# Solution: Write out the whole string until long enough then read the
# desired substring.

seed: str = "pwbtjcvn"
password_start: int = 1344 - 1
password_length: int = 16

n: int = 1
while(len(seed) < password_start+password_length):
    suffix: str = seed[n-1 : 2*(n-1)+1][::-1]
    seed = seed + suffix
    n += 1

print(f"Part 1: Password of length {password_length} at position {password_start}:")
print(seed[password_start: password_start+password_length])