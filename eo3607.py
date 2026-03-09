import sys
from bisect import bisect_left, bisect_right

while True:
    line = sys.stdin.readline()
    if not line:
        break

    n = int(line)
    heights = list(map(int, sys.stdin.readline().split()))
    a, b = map(int, sys.stdin.readline().split())

    heights.sort()

    left = bisect_left(heights, a)
    right = bisect_right(heights, b)

    print(right - left)