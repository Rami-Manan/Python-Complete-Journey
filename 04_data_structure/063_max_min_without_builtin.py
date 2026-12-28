"""
Program 063: Find Max/Min in a List Without Built-in Functions
Description : Manually finds the largest and smallest values in a list.
Explanation : Start by assuming the first element is both the max and
              min, then scan the rest of the list, updating whenever a
              larger or smaller value is found.
"""

numbers = [12, 45, 2, 89, 33, 7]

largest = numbers[0]
smallest = numbers[0]
for num in numbers[1:]:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num

print(f"List: {numbers}")
print(f"Largest: {largest}, Smallest: {smallest}")
