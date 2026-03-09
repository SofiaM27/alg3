import sys
from bisect import bisect_left

input = sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))

m = int(input())
queries = list(map(int, input().split()))

for k in queries:
    i = bisect_left(a, k)
    if i < n and a[i] == k:
        print("YES")
    else:
        print("NO")