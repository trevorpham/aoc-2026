from __future__ import annotations
from pathlib import Path
from enum import Enum
from collections.abc import Callable

# 2026 Day 7 Part 1
# Solution: Recursively decompose locations starting from SHOVEL, down to the
# base case of "<location> is at...".

input: list[str] = (Path(__file__).parent / "input.txt").read_text().splitlines()

class Type(Enum):
    BETWEEN = 0
    FROM = 1
    AT = 2
    NULL = 3

class Vector2:
    def __init__(self, x: int | str, y: int | None = None):
        if isinstance(x, str):
            args = x.split(',')
            self.x = int(args[0])
            self.y = int(args[1])
        elif x and y:
            self.x = x
            self.y = y

    def add(self, V: Vector2) -> Vector2:
        return Vector2(self.x + V.x, self.y + V.y)

    def midpoint(self, V: Vector2) -> Vector2:
        return Vector2(
            (self.x + V.x) // 2,
            (self.y + V.y) // 2
        )

class Location:
    def __init__(self, 
                 name:str="Dummy", 
                 type:Type=Type.NULL, 
                 ref1:Location=None, 
                 ref2:Location=None, 
                 offset:Vector2=None, 
                 pos:Vector2|None=None):
        self.name = name
        self.pos: Vector2 | None = pos
        self.type: Type | None = type
        self.ref1: Location | None = ref1
        self.ref2: Location | None = ref2
        self.offset: Vector2 | None = offset

def locate(L: Location) -> Vector2:
    if L.pos is not None:
        return L.pos
    match L.type:
        case Type.BETWEEN:
            v1: Vector2 = locate(L.ref1)
            v2: Vector2 = locate(L.ref2)
            L.pos = v1.midpoint(v2)
        case Type.FROM:
            v1: Vector2 = locate(L.ref1)
            L.pos = v1.add(L.offset)
    return L.pos

locations: dict[str, Location] = {}
for line in input:
    words: list[str] = line.split(' ')
    name: str = words[0]
    operation: str = words[2][0]
    if name not in locations: locations[name] = Location(name=name)
    loc: Location = locations[name]
    match operation:
        case 'a':
            type = Type.AT
            pos = Vector2(words[-1])
            loc.type = type
            loc.pos = pos
        case 'b':
            type = Type.BETWEEN
            ref1: str = words[3]
            ref2: str = words[5]
            if ref1 not in locations: locations[ref1] = Location(name=ref1)
            if ref2 not in locations: locations[ref2] = Location(name=ref2)
            loc.type = type
            loc.ref1 = locations[ref1]
            loc.ref2 = locations[ref2]
        case '+':
            type = Type.FROM
            ref1: str = words[-1]
            if ref1 not in locations: locations[ref1] = Location(name=ref1)
            offset = Vector2(words[2])
            loc.type = type
            loc.ref1 = locations[ref1]
            loc.offset = Vector2(words[2])
        case '-':
            type = Type.FROM
            ref1: str = words[-1]
            if ref1 not in locations: locations[ref1] = Location(name=ref1)
            offset = Vector2(words[2])
            loc.type = type
            loc.ref1 = locations[ref1]
            loc.offset = Vector2(words[2])

shovel: Vector2 = locate(locations["SHOVEL"])
print(f"Shovel location: ({shovel.x}, {shovel.y})")