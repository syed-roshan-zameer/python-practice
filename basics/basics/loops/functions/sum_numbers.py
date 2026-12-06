def sum_numbers(n):
    Total = 0

    for i in range(1, n + 1):
        Total += i

    return Total

Result = sum_numbers(10)
print("Sum:", Result)
