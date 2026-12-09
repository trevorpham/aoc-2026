from pathlib import Path

def get(i: int, j: int, board: list[list[str]]) -> str:
    if 0 <= i < len(board) and 0 <= j < len(board[0]):
        return board[i][j]
    return "#"

def resolve_tile(i: int, j: int, board: list[list[str]]) -> str:
    char: str = board[i][j]
    if char != '.': 
        return char

    left:  str = get(i, j-1, board)
    right: str = get(i, j+1, board)
    up:    str = get(i-1, j, board)
    down:  str = get(i+1, j, board)
    adj:   str = left + right + up + down

    LEFT_OPEN:  str = "FL-."
    RIGHT_OPEN: str = "J7-."
    UP_OPEN:    str = "F7|."
    DOWN_OPEN:  str = "LJ|."
    OPEN: list[str] = [LEFT_OPEN, RIGHT_OPEN, UP_OPEN, DOWN_OPEN] # 1, 2, 4, 8

    open_count: int = 0
    for k in range(4):
        if adj[k] in OPEN[k]:
            open_count += 1

    if open_count in {0,1}:
        return char

    if open_count == 3:
        if adj.count('.') == 1:
            adj = adj.replace('.', '#')
        else:
            return char

    if open_count == 4:
        if adj.count('.') == 2:
            adj = adj.replace('.', '#')
        else:
            return char
    
    open_code: int = 0
    for k in range(4):
        if adj[k] in OPEN[k]:
            open_code += 2 ** k

    match open_code:
        case 3:  return '-' # left+right open
        case 5:  return 'J' # left+up open
        case 9:  return '7' # left+down open
        case 6:  return 'L' # right+up open
        case 10: return 'F' # right+down open
        case 12: return '|' # up+down open
        case _:  raise ValueError(f"Unable to resolve tile at ({i}, {j}).")

def resolve(board: list[list[str]]) -> None:
    resolving: bool = True
    while resolving:
        any_changed: bool = False
        for i, row in enumerate(board):
            for j, col in enumerate(row):
                resolve: str = resolve_tile(i, j, board)
                if board[i][j] != resolve:
                    board[i][j] = resolve
                    any_changed = True
        if not any_changed: resolving = False

def get_cost(board: list[list[str]]) -> int:
    base_cost: dict[str, int] = {'.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    cost: int = 0
    for i, row in enumerate(board):
        for j, col in enumerate(row):
            cost += base_cost[board[i][j]] * (1 + i + j * 1000)
    return cost

def main() -> None:
    input: list[str] = (Path(__file__).parent / "input.txt").read_text().splitlines()
    board: list[list[str]] = [list(line) for line in input]
    resolve(board)
    cost: int = get_cost(board)
    print(cost)

if __name__ == "__main__":
    main()