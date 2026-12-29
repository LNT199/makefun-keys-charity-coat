sentence = "Ruth, we locked up because your spare is in the coat you told the charity shop to 'keep everything in the pockets' — Mrs. Lane found it, and she's selling the coat, spare included, for £40."
print(sentence)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(sentence)
except OSError:
    pass
