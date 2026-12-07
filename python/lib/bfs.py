# 幅優先探索 (BFS)
# 辺の重みがすべて 1 のときの最短距離を求める。計算量 O(頂点数 + 辺数)
# 使うときは必要な関数だけ main() の上にコピーする（deque は template.py で import 済み）
from collections import deque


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
