import os

path = "/storage/emulated/0/Download/150mb_words.txt"
word = "Pneumonoultramicroscopicsilicovolcanoconiosis "

target = 150_000_000
chunk = (word * 1000 + "\n") * 20

with open(path, "wb") as f:
    data = chunk.encode()
    full, remainder = divmod(target, len(data))

    for _ in range(full):
        f.write(data)

    f.write(data[:remainder])

print("Created:", path)
EOimport os

path = "/storage/emulated/0/Download/150mb_words.txt"
word = "Pneumonoultramicroscopicsilicovolcanoconiosis "

target = 150_000_000
chunk = (word * 1000 + "\n") * 20

with open(path, "wb") as f:
    data = chunk.encode()
    full, remainder = divmod(target, len(data))

    for _ in range(full):
        f.write(data)

    f.write(data[:remainder])

print("Created:", path)
print("Size:", os.path.getsize(path), "bytes")ÈOimport os

path = "/storage/emulated/0/Download/150mb_words.txt"
word = "Pneumonoultramicroscopicsilicovolcanoconiosis "

target = 150_000_000
chunk = (word * 1000 + "\n") * 20

with open(path, "wb") as f:
    data = chunk.encode()
    full, remainder = divmod(target, len(data))

    for _ in range(full):
        f.write(data)

    f.write(data[:remainder])

print("Created:", path)
print("Size:", os.path.getsize(path), "bytes")EOF
