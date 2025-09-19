with open('output.txt', 'w') as f:
    f.write("This is a new file.\n")
    f.write("It has two lines.\n")

  # Task 1.3
with open('sample.txt', 'r') as e:
    with open('copy.txt', 'w') as f:
        for line in e:
            f.write(line)
         

