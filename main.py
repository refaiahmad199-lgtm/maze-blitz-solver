#!/usr/bin/env python3
"""Maze Blitz solver: shortest 4-directional path S -> E for a batch of mazes.

Reads the single file in /input/<id>.in and writes /output/<id>.out.
Falls back to stdin/stdout when /input is empty (local testing).
"""

import os
import sys


def _expand(frontier, own, other, depth, grid, w):
    """Expand one BFS level; return (next_frontier, best_contact).

    best_contact is the shortest complete S->E path seen crossing into
    the other side's visited region during this level (INF if none).
    Neighbour checks are unrolled: no tuple/iterator overhead per cell.
    """
    nd = depth + 1
    nxt = []
    append = nxt.append
    best = 1 << 30
    wall = 35  # '#'
    for x in frontier:
        nb = x - 1
        if grid[nb] != wall:
            o = other[nb]
            if o >= 0:
                cand = nd + o
                if cand < best:
                    best = cand
            elif own[nb] < 0:
                own[nb] = nd
                append(nb)
        nb = x + 1
        if grid[nb] != wall:
            o = other[nb]
            if o >= 0:
                cand = nd + o
                if cand < best:
                    best = cand
            elif own[nb] < 0:
                own[nb] = nd
                append(nb)
        nb = x - w
        if grid[nb] != wall:
            o = other[nb]
            if o >= 0:
                cand = nd + o
                if cand < best:
                    best = cand
            elif own[nb] < 0:
                own[nb] = nd
                append(nb)
        nb = x + w
        if grid[nb] != wall:
            o = other[nb]
            if o >= 0:
                cand = nd + o
                if cand < best:
                    best = cand
            elif own[nb] < 0:
                own[nb] = nd
                append(nb)
    return nxt, best


def solve_one(rows, r, c):
    """Bidirectional BFS on a wall-padded flat grid.

    Padding with a '#' border removes all boundary checks in the inner
    loop: the four neighbours of cell x are always x-1, x+1, x-w, x+w.
    Always expanding the smaller frontier keeps the searched area near
    half of one-way BFS on open mazes and finishes almost instantly
    when S (or E) sits in a small sealed pocket. The search stops once
    the best contact found cannot be beaten: any still-undiscovered
    path must cross between the two unexpanded frontiers, so its length
    is at least depth_s + depth_e + 1.
    """
    w = c + 2
    grid = bytearray(b"#" * ((r + 2) * w))
    for i, row in enumerate(rows):
        start = (i + 1) * w + 1
        grid[start:start + c] = row
    start = grid.find(83)  # 'S'
    goal = grid.find(69)   # 'E'
    if start < 0 or goal < 0:
        return -1

    n = len(grid)
    dist_s = [-1] * n
    dist_e = [-1] * n
    dist_s[start] = 0
    dist_e[goal] = 0
    front_s = [start]
    front_e = [goal]
    depth_s = 0
    depth_e = 0
    best = 1 << 30
    while front_s and front_e:
        if best <= depth_s + depth_e + 1:
            break
        if len(front_s) <= len(front_e):
            front_s, cand = _expand(front_s, dist_s, dist_e, depth_s, grid, w)
            depth_s += 1
        else:
            front_e, cand = _expand(front_e, dist_e, dist_s, depth_e, grid, w)
            depth_e += 1
        if cand < best:
            best = cand
    return best if best < (1 << 30) else -1


def solve(data):
    """Parse the whole batch with one C-level split and solve each maze."""
    tokens = data.split()
    if not tokens:
        return b""
    t = int(tokens[0])
    pos = 1
    out = []
    for _ in range(t):
        r = int(tokens[pos])
        c = int(tokens[pos + 1])
        pos += 2
        rows = tokens[pos:pos + r]
        pos += r
        out.append(str(solve_one(rows, r, c)))
    return ("\n".join(out) + "\n").encode()


def main():
    names = []
    if os.path.isdir("/input"):
        names = [n for n in os.listdir("/input")
                 if os.path.isfile(os.path.join("/input", n))]
    if names:
        name = sorted(names)[0]
        ident = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
        with open(os.path.join("/input", name), "rb") as fh:
            result = solve(fh.read())
        os.makedirs("/output", exist_ok=True)
        out_path = os.path.join("/output", ident + ".out")
        with open(out_path, "wb") as fh:
            fh.write(result)
        os.chmod(out_path, 0o644)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
