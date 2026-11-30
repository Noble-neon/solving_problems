word = input().strip()
result = ''
if all(i.isupper() for i in word[1:]):
    if word[0].islower():
        result += word[0].upper()
    else:
        result += word[0].lower()
    for j in word[1:]:
        result += j.lower()
    print(result)
else:
    print(word)