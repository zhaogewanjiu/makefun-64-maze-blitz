import os


def solve(data):
    lines = data.split(b'\n')
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        r, c = map(int, lines[idx].split())
        idx += 1
        rows = lines[idx:idx + r]
        idx += r
        w = c + 2
        # Flat grid padded with a wall border so neighbour checks need no bounds tests.
        grid = bytearray(b'#' * w)
        start = goal = -1
        for row in rows:
            grid += b'#' + row[:c] + b'#'
        grid += b'#' * w
        start = grid.find(83)  # 'S'
        goal = grid.find(69)   # 'E'
        dist = [-1] * len(grid)
        dist[start] = 0
        q = [start]
        head = 0
        while head < len(q):
            cur = q[head]
            head += 1
            if cur == goal:
                break
            nd = dist[cur] + 1
            for nb in (cur - w, cur + w, cur - 1, cur + 1):
                if dist[nb] < 0 and grid[nb] != 35:  # not '#'
                    dist[nb] = nd
                    q.append(nb)
        out.append(str(dist[goal]))
    return '\n'.join(out)


def main():
    names = os.listdir('/input')
    name = names[0]
    with open('/input/' + name, 'rb') as fh:
        data = fh.read()
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'w') as fh:
        fh.write(solve(data))


if __name__ == '__main__':
    main()
