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


# ここに解答を書く（関数の中の方がグローバルより速い）
# 元の 2 次元 DP の形を残して、場合分けを整理した版（N = 6000 だと遅いので提出は d.py）
def main():
    n = I()
    lp = [[0] * 2 for _ in range(n)]

    dp = [[inf] * n for _ in range(n - 1)]

    for i in range(n):
        lp[i][0], lp[i][1] = MI()

    # 【変更1】N = 1 のときは dp が空になるので先に処理する
    if n == 1:
        print(lp[0][1] if lp[0][0] <= 1 else -1)
        return

    for i in range(n - 1):
        for j in range(n):
            # 【変更2】1つ前の行（i == 0 のときは「まだ誰とも戦っていない」状態）
            if i == 0:
                skip = 0 if j == 0 else inf
                before = 0 if j == 1 else inf
            else:
                skip = dp[i - 1][j]
                before = dp[i - 1][j - 1] if j >= 1 else inf

            # 【変更3】スキップは必ずできるので、まず前の値を引き継ぐ
            dp[i][j] = skip

            # 【変更4】倒せるのは「倒す前のレベル j >= L」のときだけ
            if j >= 1 and j >= lp[i][0]:
                dp[i][j] = min(dp[i][j], before + lp[i][1])

    # 【変更5】最後は「レベル >= L」なら倒せるので、k >= L-1 の最小値を取る
    best = min(dp[-1][max(lp[n - 1][0] - 1, 0):], default=inf)
    if best == inf:
        print(-1)
        return

    print(best + lp[n - 1][1])

main()
