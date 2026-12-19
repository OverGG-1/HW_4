x = 0x4E49_4345_2054_5259
word = [0] * 73
powers = [1, 2, 4, 8, 16, 32, 64]

for i in range(1, 72):
    if i not in powers:
        word[i] = x & 1
        x >>= 1

s = 0
for i in range(1, 72):
    if word[i]:
        s ^= i

for p in powers:
    word[p] = int(bool(s & p))

word[72] = sum(word[1:72]) % 2

for i in range(1, 73, 24):
    print(" ".join(
        "".join(map(str, word[j:j+8]))
        for j in range(i, i+24, 8)
    ))