POWERS = [1, 2, 4, 8, 16, 32, 64]


def syndrome(word):
    s = 0
    for i, bit in enumerate(word[:-1], start=1):
        if bit:
            s ^= i
    return s


def parity(word):
    return sum(word) % 2


def encode(x):
    word = [0] * 72

    for i in range(1, 72):
        if i not in POWERS:
            word[i - 1] = x & 1
            x >>= 1

    s = syndrome(word)

    for p in POWERS:
        word[p - 1] = int(bool(s & p))

    word[71] = parity(word)
    return word


def decode(word):
    word = word.copy()
    s = syndrome(word)
    p = parity(word)

    if s != 0:
        if p == 0:
            return "Double error"
        if s > 71:
            return "Invalid syndrome"
        word[s - 1] ^= 1
    elif p == 1:
        word[71] ^= 1

    x = 0
    j = 0

    for i in range(1, 72):
        if i not in POWERS:
            x |= word[i - 1] << j
            j += 1

    return x.to_bytes(8, "big").decode("ascii")


def parse_word(text):
    return list(map(int, "".join(text.split())))


def print_word(word):
    for i in range(0, 72, 24):
        print(" ".join(
            "".join(map(str, word[j:j+8]))
            for j in range(i, i+24, 8)
        ))



x = 0x4E49_4345_2054_5259

print("Task3")
encoded = encode(x)
print_word(encoded)


print("\nTask4")
first = parse_word("""
11100011 10100100 01000001
01010000 00010010 10001011
00001010 01001000 11100101
""")

second = parse_word("""
11100011 10100100 01000001
01010100 00010010 10001011
00001010 01001000 11100101
""")

for word in (first, second):
    print("Syndrome:", syndrome(word))
    print("Parity:", parity(word))
    print("Message:", decode(word))


print("\nTask5")
word = second.copy()

s = syndrome(word)
word[s - 1] ^= 1

print_word(word)
print("Syndrome:", syndrome(word))
print("Parity:", parity(word))

distance = sum(a != b for a, b in zip(word, encoded))
print("Distance:", distance)