import random
numbers = []
for x in range(10):
    num = random.randint(1,50)
    numbers.append(num)
print(f"List of Numbers {numbers}")
largest = max(numbers)
print(f"Largest number is {largest}")

count = 0
for num in numbers:
    if num >25:
        count += 1
print(f"There are {count} numbers greater than 25")
