f = open("sample.txt", "r")
data = f.read()
digits = 0
special = 0
for ch in data:
    if ch.isdigit():
        digits = digits + 1
    elif not ch.isalpha() and not ch.isspace():
        special = special + 1
f.close()
print("Digits:", digits)
print("Special characters:", special)
