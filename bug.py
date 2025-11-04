def calculate_average(numbers):
    total = 0
    for i in range(len(numbers)):
        total += numbers[i]
    average = total / len(numbers) # Potential ZeroDivisionError if numbers is empty
    return average

data = []
result = calculate_average(data)
print(result)
