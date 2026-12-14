import heapq
import os

# Variant B: A* search with a Manhattan-distance heuristic.
# The heap is keyed by (f, -g) so ties on f prefer the deeper node,
# which keeps open grids from fanning out over every equal-f cell.
# g-scores live in a flat list; walls are tested on the raw bytes.
# The heuristic is split into per-row and per-column distance arrays
# so a neighbour's h is two list lookups and an add, no abs() calls.


def solve(data):
    tokens = data.split()
    t = int(tokens[0])
    idx = 1
    answers = []
    heappop = heapq.heappop
    heappush = heapq.heappush
    for _ in range(t):
        rows = int(tokens[idx])
        cols = int(tokens[idx + 1])
        idx += 2
        grid = b"".join(tokens[idx:idx + rows])
        idx += rows
        start = grid.find(83)  # 'S'
        goal = grid.find(69)  # 'E'
        goal_r, goal_c = divmod(goal, cols)
        h_row = [abs(r - goal_r) for r in range(rows)]
        h_col = [abs(c - goal_c) for c in range(cols)]
        size = rows * cols
        gscore = [-1] * size
        gscore[start] = 0
        start_r, start_c = divmod(start, cols)
        heap = [(h_row[start_r] + h_col[start_c], 0, start)]
        answer = -1
        last_row_start = size - cols
        while heap:
            _f, neg_g, pos = heappop(heap)
            g = -neg_g
            if g != gscore[pos]:
                continue
            if pos == goal:
                answer = g
                break
            r, c = divmod(pos, cols)
            hr = h_row[r]
            hc = h_col[c]
            ng = g + 1
            # Each neighbour: skip walls and cells already reached
            # with a g no worse than the one offered here.
            if c:
                nb = pos - 1
                if grid[nb] != 35 and (gscore[nb] < 0 or ng < gscore[nb]):
                    gscore[nb] = ng
                    heappush(heap, (ng + hr + h_col[c - 1], -ng, nb))
            if c + 1 < cols:
                nb = pos + 1
                if grid[nb] != 35 and (gscore[nb] < 0 or ng < gscore[nb]):
                    gscore[nb] = ng
                    heappush(heap, (ng + hr + h_col[c + 1], -ng, nb))
            if pos >= cols:
                nb = pos - cols
                if grid[nb] != 35 and (gscore[nb] < 0 or ng < gscore[nb]):
                    gscore[nb] = ng
                    heappush(heap, (ng + h_row[r - 1] + hc, -ng, nb))
            if pos < last_row_start:
                nb = pos + cols
                if grid[nb] != 35 and (gscore[nb] < 0 or ng < gscore[nb]):
                    gscore[nb] = ng
                    heappush(heap, (ng + h_row[r + 1] + hc, -ng, nb))
        answers.append(str(answer))
    return "\n".join(answers) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
