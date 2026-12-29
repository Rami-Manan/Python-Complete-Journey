"""
Program 065: Reverse a List
Description : Reverses the order of elements in a list.
Explanation : Shows three approaches: slicing [::-1] (creates a new
              list), the reverse() method (reverses in place), and
              reversed() (returns an iterator).
"""

numbers = [1, 2, 3, 4, 5]

print(f"Original: {numbers}")
print(f"Using slicing: {numbers[::-1]}")
print(f"Using reversed(): {list(reversed(numbers))}")

numbers.reverse()  # reverses the list in place
print(f"After .reverse(): {numbers}")
