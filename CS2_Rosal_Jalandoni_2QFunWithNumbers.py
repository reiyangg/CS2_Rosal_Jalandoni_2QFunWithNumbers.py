age = int(input("Enter your age: "))
total_sum = 0

for counter in range(1, age + 1):
    total_sum += counter

print(f"The sum of numbers from 1 to {age} is: {total_sum}")
