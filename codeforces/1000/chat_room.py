s = input().strip()
hello = "hello"
j = 0

flag = "NO"
for ch in s:
  if ch == hello[j]:
    j += 1
    if j == len(hello):
      flag = "YES"
      break

print(flag)
