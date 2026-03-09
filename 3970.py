import sys
from bisect import bisect_left, bisect_right

input = sys.stdin.readline

n = int(input())
colors = list(map(int, input().split()))

m = int(input())
queries = list(map(int, input().split()))

for q in queries:
    left = bisect_left(colors, q)
    right = bisect_right(colors, q)
    print(right - left)