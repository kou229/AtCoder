# https://github.com/kou229/AtCoder
import sys
from collections import defaultdict, deque, Counter
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
from itertools import accumulate, permutations, combinations, product
from functools import lru_cache
from math import gcd, inf

sys.setrecursionlimit(10**6)
input = sys.stdin.readline


# 整数を1つ読む
#   入力: 5        → n = I()
def I():
    return int(input())


# 1行の整数をばらして受け取る（アンパック専用。a[0] のようには使えない）
#   入力: 3 4      → n, m = MI()
def MI():
    return map(int, input().split())


# 1行の整数をリストで受け取る
#   入力: 1 2 3    → a = LI()
#   N 行あるとき  → a = [LI() for _ in range(n)]
def LI():
    return list(map(int, input().split()))


# 整数の行を n 行読んで、行ごとのリストで受け取る
#   入力: N M のあとに A_i B_i が M 行
#     n, m = MI()
#     ab = LLI(m)              → ab = [[A1, B1], [A2, B2], ...]
#     for a, b in ab: ...      → 1行ずつ取り出す
#     A, B = map(list, zip(*ab))  → 列ごとに分ける（A = [A1, A2, ...]）※ m = 0 だと使えない
def LLI(n):
    return [list(map(int, input().split())) for _ in range(n)]


# 文字列を1つ読む（末尾の改行を取り除く）
#   入力: abc      → s = S()
def S():
    return input().rstrip("\n")


# グラフの BFS
#   g: 隣接リスト（g[v] = v から行ける頂点のリスト）、start: 始点
#   戻り値: dist[v] = start から v への最短距離（たどり着けなければ -1）
#
#   入力: N M のあとに辺 A_i B_i が M 行（1-indexed、無向）
#     n, m = MI()
#     g = [[] for _ in range(n)]
#     for _ in range(m):
#         a, b = MI()
#         g[a - 1].append(b - 1)
#         g[b - 1].append(a - 1)   ← 有向グラフならこの行は消す
#     dist = bfs(g, 0)
def bfs(g, start):
    dist = [-1] * len(g)
    dist[start] = 0
    q = deque([start])
    while q:
        v = q.popleft()
        for nv in g[v]:
            if dist[nv] != -1:
                continue
            dist[nv] = dist[v] + 1
            q.append(nv)
    return dist


# グリッドの BFS（上下左右に 1 マスずつ動く）
#   grid: 文字列のリスト、si, sj: スタートの行・列（0-indexed）、wall: 通れないマスの文字
#   戻り値: dist[i][j] = スタートから (i, j) への最短手数（たどり着けなければ -1）
#
#   入力: H W のあとに H 行の盤面（'.' が通路、'#' が壁）
#     h, w = MI()
#     grid = [S() for _ in range(h)]
#     dist = grid_bfs(grid, 0, 0)
#     print(dist[h - 1][w - 1])
#
#   移動のルールが違う問題（斜めも動ける、条件つきで進める など）は
#   この関数をコピーしてから DIRS や「進めるか」の判定を書き換える
def grid_bfs(grid, si, sj, wall="#"):
    h, w = len(grid), len(grid[0])
    DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    dist = [[-1] * w for _ in range(h)]
    dist[si][sj] = 0
    q = deque([(si, sj)])
    while q:
        i, j = q.popleft()
        for di, dj in DIRS:
            ni, nj = i + di, j + dj
            if not (0 <= ni < h and 0 <= nj < w):
                continue
            if grid[ni][nj] == wall or dist[ni][nj] != -1:
                continue
            dist[ni][nj] = dist[i][j] + 1
            q.append((ni, nj))
    return dist


# ここに解答を書く（関数の中の方がグローバルより速い）
def main():
    pass


main()
