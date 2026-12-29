# DWP AI & Cloud Internship
# Week 1 - Day 2
# Unit Testing

from frequency_count import frequency_count


def test_normal_list():
    assert frequency_count([10, 20, 10]) == {
        10: 2,
        20: 1
    }


def test_empty_list():
    assert frequency_count([]) == {}


def test_duplicates():
    assert frequency_count([5, 5, 5]) == {5: 3}


def test_single_element():
    assert frequency_count([10]) == {10: 1}


def test_negative_numbers():
    assert frequency_count([-1, -2, -1]) == {
        -1: 2,
        -2: 1
    }


def test_unsorted_list():
    assert frequency_count([30, 10, 20, 10]) == {
        30: 1,
        10: 2,
        20: 1
    }


def test_strings():
    assert frequency_count(["Online", "Offline", "Online"]) == {
        "Online": 2,
        "Offline": 1
    }

    # Week 1 - Day 3
# Searching and Sorting Tests

from linear_search import linear_search
from binary_search import binary_search
from sorting import merge_sort, quick_sort


# Linear Search Tests

def test_linear_found():
    assert linear_search([25, 80, 45, 90], 90) == 3


def test_linear_missing():
    assert linear_search([10, 20, 30], 50) == -1


def test_linear_empty():
    assert linear_search([], 10) == -1


def test_linear_duplicates():
    assert linear_search([10, 20, 20], 20) == 1


def test_linear_unsorted():
    assert linear_search([90, 10, 50], 10) == 1


# Binary Search Tests

def test_binary_found():
    assert binary_search([10, 20, 30, 40], 30) == 2


def test_binary_missing():
    assert binary_search([10, 20, 30], 50) == -1


def test_binary_empty():
    assert binary_search([], 10) == -1


def test_binary_duplicates():
    assert binary_search([10, 20, 20, 30], 20) in [1, 2]


def test_binary_first():
    assert binary_search([10, 20, 30], 10) == 0


def test_binary_last():
    assert binary_search([10, 20, 30], 30) == 2


def test_binary_single():
    assert binary_search([10], 10) == 0


# Merge Sort Tests

def test_merge_unsorted():
    assert merge_sort([30, 10, 20]) == [10, 20, 30]


def test_merge_empty():
    assert merge_sort([]) == []


def test_merge_duplicates():
    assert merge_sort([30, 10, 30]) == [10, 30, 30]


def test_merge_negative():
    assert merge_sort([-5, -10, -2]) == [-10, -5, -2]


def test_merge_single():
    assert merge_sort([10]) == [10]


def test_merge_sorted():
    assert merge_sort([10, 20, 30]) == [10, 20, 30]


# Quick Sort Tests

def test_quick_unsorted():
    assert quick_sort([30, 10, 20]) == [10, 20, 30]


def test_quick_empty():
    assert quick_sort([]) == []


def test_quick_duplicates():
    assert quick_sort([30, 10, 30]) == [10, 30, 30]


def test_quick_negative():
    assert quick_sort([-5, -10, -2]) == [-10, -5, -2]


def test_quick_single():
    assert quick_sort([10]) == [10]


def test_quick_sorted():
    assert quick_sort([10, 20, 30]) == [10, 20, 30]


def test_quick_reverse():
    assert quick_sort([30, 20, 10]) == [10, 20, 30]