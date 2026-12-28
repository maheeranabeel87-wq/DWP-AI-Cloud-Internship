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