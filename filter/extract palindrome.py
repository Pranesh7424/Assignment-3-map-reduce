words = ["madam", "hello", "level", "world", "radar"]
palindromes = list(filter(lambda w: w == w[::-1], words))
print(palindromes)
