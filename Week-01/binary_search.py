# DWP AI & Cloud Internship
# Week 1 - Day 3
# Binary Search from Scratch


def binary_search(numbers, target):

    low = 0
    high = len(numbers) - 1

    while low <= high:

        mid = (low + high) // 2

        if numbers[mid] == target:
            return mid

        elif numbers[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1


if __name__ == "__main__":

    numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]

    print("--- Binary Search ---")

    print("Original list:", numbers)
    print("Target:", 80)
    print("Index:", binary_search(numbers, 80))

    print("\n--- Edge Cases ---")

    print("Missing target:", binary_search(numbers, 100))
    print("Empty list:", binary_search([], 10))
    print("First element:", binary_search(numbers, 10))
    print("Last element:", binary_search(numbers, 90))
    print("Single element:", binary_search([50], 50))
    print("Duplicates:", binary_search([10, 20, 20, 30], 20))

    print("\nTime complexity: O(log n)")
    print("Auxiliary space complexity: O(1)")