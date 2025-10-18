words = ["ada", "level", "ses", "armud", "alma"]
uzu_word = 0
for word in words:
    if word == word[::-1]:
        if len(word)> uzu_word:
           uzu_word = len(word)
print(uzu_word)        

