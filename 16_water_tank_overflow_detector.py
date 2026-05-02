n = int(input())
inflows = list(map(int, input().split()))

tank = 0
capacity = 1000

for i, inflow in enumerate(inflows, 1):
    tank += inflow
    if tank > capacity:
        print(i)
        break
