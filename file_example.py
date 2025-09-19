num = 1
with open('sample.txt', 'r') as f:
    for line in f:
        print(f"{num}: {line.strip()}")
        num += 1
