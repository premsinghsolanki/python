lang = "Python"
name = "prem singh"

print(len(lang))          # 6
print(len(name))          # 10, every whitespace counts 1
print(lang[0], lang[-1]) # P n
print(lang + " 3")        # Python 3
# print(name + 5)        # TypeError: can only concatenate str (not "int") to str
print(name + " 05")      # prem singh 05
print("!" * 3) # !!!
print ( " ❤️  " * 100)
print("tho" in lang)      # True
print("m si" in name)      # True