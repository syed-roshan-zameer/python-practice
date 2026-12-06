Numbers = [10, 15, 20, 25, 30, 35]

Even = 0
Odd = 0

for i in Numbers:
    if i % 2 == 0:
        Even += 1
    else:
        Odd += 1

print("Even:", Even)
print("Odd:", Odd)
