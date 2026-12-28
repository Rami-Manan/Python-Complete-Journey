"""
Program 064: Sum of List Elements
Description : Calculates the total of all numbers in a list manually.
Explanation : A running total is accumulated by looping through every
              element (Python's built-in sum() does this in one call,
              shown for comparison).
"""

numbers = [10, 20, 30, 40, 50]

total = 0
for num in numbers:
    total += num

print(f"Manual sum: {total}")
print(f"Built-in sum(): {sum(numbers)}")
