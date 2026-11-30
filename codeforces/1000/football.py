n = int(input())
dict = {}
for _ in range(n):
    team = input()
    dict[team] = dict.get(team, 0) + 1

max_team = 0
for k, v in dict.items():
    if v >= max_team:
        max_team = v
        team = k

print(team)