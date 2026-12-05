from collections.abc import Callable
from Microwave import Microwave

m = Microwave()

# record unique display values
display_values: dict[str, int] = {'0': 1}

# memoize button press results
d1: dict[str, str] = {}
d2: dict[str, str] = {}
d3: dict[str, str] = {}

for btn_id, press_btn in enumerate(m.buttons):
    m.clear_display()
    display_value: str = press_btn()
    d1[str(btn_id)] = display_value
    display_values[display_value] = 1

for combo in d1:
    for btn_id, press_btn in enumerate(m.buttons):
        m.set_display(d1[combo])
        display_value: str = press_btn()
        d2[combo+str(btn_id)] = display_value
        display_values[display_value] = 1

for combo in d2:
    for btn_id, press_btn in enumerate(m.buttons):
        m.set_display(d2[combo])
        display_value: str = press_btn()
        d3[combo+str(btn_id)] = display_value
        display_values[display_value] = 1

sum: int = 0
for unique_value in display_values:
    sum += int(unique_value)

print(sum)