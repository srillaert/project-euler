from p1013 import *

def test_sum_divisors_divisible_by_25():
	assert pow(11, 4) * pow(31, 4) == 13521270961
	assert sum_divisors_divisible_by_25(11, 31)

def test_get_sum_numbers():
	first_number = 13521270961
	sum = get_sum_numbers(first_number + 1)
	assert sum == first_number