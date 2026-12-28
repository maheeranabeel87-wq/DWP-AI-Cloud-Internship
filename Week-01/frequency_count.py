# DWP AI & Cloud Internship
# Week 1 - Day 2
# Frequency Counting from Scratch


def frequency_count(values):
    frequency = {}

    for value in values:
        if value in frequency:
            frequency[value] += 1
        else:
            frequency[value] = 1

    return frequency


if __name__ == "__main__":

    print("--- Frequency Counting ---")

    numbers = [10, 20, 10, 30, 20, 10]

    print("Original list:", numbers)
    print("Frequency:", frequency_count(numbers))


    print("\n--- Server Status Frequency ---")

    server_status = [
        "Online",
        "Offline",
        "Online",
        "Warning",
        "Online",
        "Offline"
    ]

    print(frequency_count(server_status))


    print("\n--- Edge Cases ---")

    print("Empty list:", frequency_count([]))
    print("Duplicates:", frequency_count([5, 5, 5]))
    print("Single value:", frequency_count([10]))
    print("Negative values:", frequency_count([-1, -2, -1]))
    print("Unsorted values:", frequency_count([30, 10, 20, 10]))

    print("\nAverage time complexity: O(n)")
    print("Space complexity: O(k)")
    print("Worst-case space complexity: O(n)")