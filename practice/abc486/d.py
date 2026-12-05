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
def main():
    n = I()
    lp = LLI(n)

    # dp[k] = モンスターを k 体倒したとき（レベル k+1）の最小スタミナ
    dp = [inf] * (n + 1)
    dp[0] = 0

    # 最後のモンスター以外を処理する
    for i in range(n - 1):
        l, p = lp[i]
        # 戦えるのはレベル k+1 >= l、つまり k >= l-1 のとき
        # 同じモンスターを2回使わないよう、k を大きい方から回す
        for k in range(i, max(l - 1, 0) - 1, -1):
            if dp[k] + p < dp[k + 1]:
                dp[k + 1] = dp[k] + p

    # 最後のモンスターは「レベル l 以上」なら倒せる（ちょうど l でなくてよい）
    l, p = lp[n - 1]
    best = min(dp[max(l - 1, 0):n], default=inf)
    print(-1 if best == inf else best + p)

main()
