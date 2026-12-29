# Linear Search from Scratch

def linear_search(numbers, target):

    for i in range(len(numbers)):
        if numbers[i] == target:
            return i

    return -1


if __name__ == "__main__":

    numbers = [25, 80, 45, 90, 65]
    target = 90

    print("Target:", target)
    print("Index:", linear_search(numbers, target))