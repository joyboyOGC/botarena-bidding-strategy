#!/usr/bin/env python3
import sys

def main():
    lines = sys.stdin.read().strip().splitlines()
    if not lines:
        return
    n = int(lines[0])
    for i in range(1, min(n+1, len(lines))):
        parts = lines[i].split()
        if len(parts) < 5:
            print("pass")
            continue
        order = int(parts[0])
        size = int(parts[1])
        ceiling = int(parts[2])
        capacity = int(parts[3])
        seat = int(parts[4])
        cost = 3 * size
        if size > capacity or ceiling <= cost:
            print("pass")
        else:
            bid = cost + 1
            if bid > ceiling:
                print("pass")
            else:
                print(bid)

if __name__ == "__main__":
    main()
