"""
Program 066: Remove Duplicates from a List
Description : Removes duplicate values while keeping the result usable.
Explanation : Converting a list to a set() automatically drops duplicates
              because sets only store unique elements. We convert back
              to a list afterward. dict.fromkeys() is shown as an
              alternative that preserves original order.
"""

numbers = [1, 2, 2, 3, 4, 4, 4, 5]

unique_unordered = list(set(numbers))               # order not guaranteed
unique_ordered = list(dict.fromkeys(numbers))        # preserves first-seen order

print(f"Original: {numbers}")
print(f"Unique (order not preserved): {unique_unordered}")
print(f"Unique (order preserved): {unique_ordered}")
