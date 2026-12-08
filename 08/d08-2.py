from math import sqrt, ceil

# 2026 Day 8 Part 2
# No consumer-grade hardware has enough memory to hold a 100 trillion character
# string. Instead, find a math formula that returns the character at any given
# position.
#
# Let suffix be the substring sliced right after the initial seed and the suffix
# length be s. Because the length of the appended segment increases by 1 each
# iteration, the length of the seed and the iteration number N are related by the
# triangular numbers.
#
# At the end of any iteration N, the suffix length is equal to s = N*(N+1) / 2.
# to obtain a a password of length m starting at position i the seed should be at
# least i+m in length after N = k iterations. Solving for k and taking the
# positive root, then the ceiling, we get k = ceil((sqrt(8*s + 1) - 1) / 2).
# The ceiling accounts for a possible last incomplete row of a triangular lattice.
#
# This equation also can be used to map between a source and destination index. 
# We can determine the character at any destination index by calculating the 
# position of its source recursively while accounting for the string reversal
# operation until we reach an index within the original seed.

def triangular_row(i: int, offset: int) -> int:
    i_: int = i - offset + 1 # compensate for 0-based indexing
    return ceil((sqrt(8*i_ + 1) - 1) / 2)

def src(i: int, offset: int) -> int:
    if i < offset: return i
    # find the triangular row the source index lives in and the row's upper bound
    row: int  = triangular_row(i, offset)
    ub:  int  = ((row)*(row+1) // 2) + offset - 1
    # then offset row by i's reverse relative position in its triangular 
    # row to recover the source index. again compensate for 0-based indexing.
    src_: int = row + ub - i - 1
    return src(src_, offset)

def main() -> None:
    seed: str = "pwbtjcvn"
    password_start:  int = 100_000_000_000_000 + 1344 - 1
    password_length: int = 16
    offset: int   = len(seed)
    password: str = ""
    for i in range(password_start, password_start+password_length):
        src_index: int = src(i, offset)
        password = password + seed[src_index]
    print(f"Password of length 16 starting at position {password_start}: {password}")

if __name__ == "__main__":
    main()