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
# 元のコードを残し、答えが変わるバグ 3 か所だけを【修正】で直した版
def main():
    n = I()
    lp = [[0] * 2 for _ in range(n)]

    dp = [[inf] * n for _ in range(n - 1)]

    for i in range(n - 1):
        dp[i][0] = 0

    for i in range(n):
        lp[i][0], lp[i][1] = MI()

    # 【修正3】N = 1 だと dp の行数が 0 になり dp[-1] で IndexError になる
    if n == 1:
        print(lp[0][1] if lp[0][0] <= 1 else -1)
        return

    for i in range(n - 1):
        if i + 1 < lp[i][0]:
            for j in range(n):
                if i != 0:
                    dp[i][j] = dp[i - 1][j]

            continue
        # 【修正1】レベル L になるのは L-1 体倒したとき（元は dp[i - 1][lp[i][0]] で 1 ずれていた）
        if dp[i - 1][lp[i][0] - 1] == inf and i != 0:
            for j in range(n):
                dp[i][j] = dp[i - 1][j]

            continue

        for j in range(1, n):
            if j >= lp[i][0]:
                if i == 0 and j == 1:
                    dp[i][j] = lp[i][1]
                else:
                    if dp[i - 1][j - 1] != inf:
                        dp[i][j] = min(dp[i - 1][j - 1] + lp[i][1], dp[i - 1][j])
            else:
                # 【修正2】レベル不足なので戦えない。スキップした値を引き継ぐ
                # （元は dp[i - 1][j - 1] + lp[i][1] で、戦ったことにしていた）
                if i != 0:
                    dp[i][j] = dp[i - 1][j]

    if lp[n - 1][0] > n:
        print(-1)
        return

    if dp[-1][lp[n - 1][0] - 1] == inf:
        print(-1)
        return

    print(dp[-1][lp[n - 1][0] - 1] + lp[n - 1][1])

main()
