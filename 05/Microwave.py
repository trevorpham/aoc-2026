from collections.abc import Callable

class Microwave:
    def __init__(self):
        self.display: str = '0'
        self.buttons: list[Callable[[], str]] = [self.b1, self.b2, self.b3, self.b4, self.b5, self.b6, self.b7, self.b8, self.b9]

    def get_display(self) -> str:
        return self.display

    def set_display(self, val: str) -> None:
        self.display = val

    def get_buttons(self) -> list[Callable[[], str]]:
        return self.buttons

    def clear_display(self) -> None:
        self.display = '0'

    def append(self, val: str) -> str:
        self.display += val
        self.display = self.display.lstrip('0') or '0'
        return self.display

    def multiply(self, val: int) -> str:
        numeric = int(self.display)
        numeric *= val
        self.display = str(numeric)
        return self.display

    def divide(self, val: int) -> str:
        numeric = int(self.display)
        numeric //= val
        self.display = str(numeric)
        return self.display

    def to_octal(self) -> str:
        numeric = int(self.display)
        numeric = oct(numeric)
        self.display = str(numeric).lstrip("0o") or '0'
        return self.display

    def backspace(self) -> str:
        if len(self.display) == 1:
            self.display = '0'
        else:
            self.display = self.display[:-1]
        return self.display

    def change_digit(self, find: str, replace: str) -> str:
        new_chars = []
        for c in self.display:
            if c == find:
                new_chars.append(replace)
            else:
                new_chars.append(c)
        self.display = ''.join(new_chars).lstrip('0') or '0'
        return self.display

    def b1(self) -> str:
        self.backspace()
        return self.display

    def b2(self) -> str:
        self.append('9')
        return self.display

    def b3(self) -> str:
        self.append('2')
        return self.display

    def b4(self) -> str:
        self.multiply(5)
        return self.display

    def b5(self) -> str:
        self.to_octal()
        return self.display

    def b6(self) -> str:
        self.change_digit(find='1', replace='9')
        return self.display

    def b7(self) -> str:
        self.change_digit(find='0', replace='3')
        return self.display

    def b8(self) -> str:
        self.multiply(9)
        return self.display

    def b9(self) -> str:
        self.divide(2)
        return self.display