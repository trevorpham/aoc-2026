# Some scratch work for tracing a pattern to derive the index mapping

seed: str = "pwbtjcvn"
password_start: int = 1344 - 1
password_length: int = 16

n: int = 1
print("Index bounds are inclusive")
print("[src] -> [dst] (total suffix length)")
while(len(seed) < password_start+password_length):
    length: int = len(seed)
    begin: int = n-1
    end: int = 2*(n-1)+1
    suffix: str = seed[begin:end]
    reverse: str = suffix[::-1]
    seed = seed + suffix
    print(f"[{begin}:{end-1}] -> [{length+len(suffix)-1}:{length}] ({len(seed) - 8}): {suffix}")
    n += 1