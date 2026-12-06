Numbers = [10, 25, 8, 40, 15]

Smallest = Numbers[0]

for i in Numbers:
    if i < Smallest:
        Smallest = i

print("Smallest number:", Smallest)
