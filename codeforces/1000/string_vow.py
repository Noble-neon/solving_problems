vowels = 'aoueyi'

word = input()
result = ''
for ch in word.lower():
	if ch not in vowels:
		result += '.'
		result += ch
print(result)