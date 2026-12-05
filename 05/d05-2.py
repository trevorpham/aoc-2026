from collections.abc import Callable
from Microwave import Microwave

m: Microwave = Microwave()

# record unique display values
visited_values: dict[str, int] = {}
stack: list[str] = ['0']

while stack:
    value = stack.pop()
    visited_values[value] = 1
    for press_btn in m.buttons:
        m.set_display(value)
        new_display_val: str = press_btn()
        already_seen: int | None = visited_values.get(new_display_val)

        if not already_seen and len(new_display_val) <= 4:
            stack.append(new_display_val)

sum: int = 0
for unique_value in visited_values:
    sum += int(unique_value)

print(sum)