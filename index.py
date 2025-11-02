import random

random_numbers = [random.randint(1, 100) for _ in range(15)]


even_numbers = []
odd_numbers = []


for number in random_numbers:
    
    if number % 2 == 0:
        even_numbers.append(number)
   
    else:
        odd_numbers.append(number)


print(f"Original List:" ,random_numbers)
print(f"\nEven Numbers: ",even_numbers)
print(f"Odd Numbers:" ,odd_numbers)

