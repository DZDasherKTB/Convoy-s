#!/usr/bin/env python3
"""
Conway's Game of Life
Author: Dashpreet Singh | github.com/DZDasherKTB
"""
 
import os, time, random
 
W, H = 20, 20
 
# --- Init grid (ITERATION) ---
grid = [[random.choice([0, 1]) for _ in range(W)] for _ in range(H)]
 
def neighbours(g, r, c):
    # ITERATION: count live neighbours around cell (r, c)
    total = 0
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == dc == 0:
                continue
            nr, nc = r + dr, c + dc
            if 0 <= nr < H and 0 <= nc < W:
                total += g[nr][nc]
    return total
 
def next_gen(g):
    # ITERATION: apply Conway's rules to every cell
    new = [[0]*W for _ in range(H)]
    for r in range(H):
        for c in range(W):
            n = neighbours(g, r, c)
            if g[r][c]:
                new[r][c] = 1 if n in (2, 3) else 0  # survive
            else:
                new[r][c] = 1 if n == 3 else 0        # birth
    return new
 
def draw(g, gen):
    print("\033[H")
    for row in g:
        print("".join("█" if c else " " for c in row))  # ITERATION: render row
    print(f" gen={gen}  ctrl+c to quit")
 
os.system("clear")
print("\033[?25l")  # hide cursor
 
gen = 0
try:
    while True:          # ITERATION: main simulation loop
        draw(grid, gen)
        grid = next_gen(grid)
        gen += 1
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\033[?25h")
    print(f"\nStopped at gen {gen}")