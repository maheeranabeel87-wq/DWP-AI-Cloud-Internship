# DWP AI & Cloud Internship
# Week 1 - Day 3
# Merge Sort from Scratch


def merge_sort(numbers):

    # Base case
    if len(numbers) <= 1:
        return numbers

    # Divide the list
    mid = len(numbers) // 2

    left = merge_sort(numbers[:mid])
    right = merge_sort(numbers[mid:])

    # Merge the sorted halves
    return merge(left, right)


def merge(left, right):

    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


if __name__ == "__main__":

    numbers = [80, 25, 90, 45, 60, 10, 75, 30]

    print("--- Merge Sort ---")
    print("Original list:", numbers)
    print("Sorted list:", merge_sort(numbers))

    print("\n--- Edge Cases ---")

    print("Empty list:", merge_sort([]))
    print("Single element:", merge_sort([10]))
    print("Duplicates:", merge_sort([30, 10, 30, 20]))
    print("Negative numbers:", merge_sort([-5, -2, -10]))
    print("Already sorted:", merge_sort([10, 20, 30]))

    print("\nTime complexity: O(n log n)")
    print("Auxiliary space complexity: O(n)")

    # Quick Sort from Scratch

def quick_sort(numbers):

    # Base case
    if len(numbers) <= 1:
        return numbers

    # Select pivot
    pivot = numbers[len(numbers) // 2]

    left = []
    middle = []
    right = []

    # Partition the list
    for number in numbers:

        if number < pivot:
            left.append(number)

        elif number == pivot:
            middle.append(number)

        else:
            right.append(number)

    # Recursively sort and combine
    return quick_sort(left) + middle + quick_sort(right)


if __name__ == "__main__":

    numbers = [80, 25, 90, 45, 60, 10, 75]

    print("\n--- Quick Sort ---")

    print("Original list:", numbers)
    print("Sorted list:", quick_sort(numbers))

    print("\n--- Edge Cases ---")

    print("Empty list:", quick_sort([]))
    print("Single element:", quick_sort([10]))
    print("Duplicates:", quick_sort([30, 10, 30, 20]))
    print("Negative numbers:", quick_sort([-5, -2, -10]))
    print("Already sorted:", quick_sort([10, 20, 30]))
    print("Reverse sorted:", quick_sort([30, 20, 10]))

    print("\nAverage time complexity: O(n log n)")
    print("Worst-case time complexity: O(n^2)")