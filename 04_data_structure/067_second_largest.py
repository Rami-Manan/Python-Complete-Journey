"""
Program 067: Find the Second Largest Number in a List
Description : Finds the second-largest distinct value in a list.
Explanation : Track the largest and second-largest seen so far while
              scanning once through the list; only distinct values
              count for 'second largest'.
"""

numbers = [12, 45, 2, 89, 33, 89, 7]

largest = second = float("-inf")
for num in numbers:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num

print(f"List: {numbers}")
print(f"Largest: {largest}, Second Largest: {second}")
