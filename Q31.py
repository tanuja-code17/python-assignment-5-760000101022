f = open("sample.txt", "r")
data = f.read()
vowels = "aeiouAEIOU"
count = 0
for ch in data:
    if ch in vowels:
        count = count + 1
f.close()
print("Number of vowels:", count)
