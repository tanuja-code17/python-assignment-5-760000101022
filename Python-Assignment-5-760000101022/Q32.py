f = open("sample.txt", "r")
data = f.read()
upper = 0
lower = 0
for ch in data:
    if ch.isupper():
        upper = upper + 1
    elif ch.islower():
        lower = lower + 1
f.close()
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
