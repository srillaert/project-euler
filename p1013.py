from math import ceil
from prime_sieve import PrimeSieve

def sum_power_of_24(sieve, till):
	primes_till = pow(till, 1/24)
	result = 0
	for p in sieve.get_primes():
		if p >= primes_till:
			break
		sum_divisors = sum(pow(p, i) for i in range(25))
		if sum_divisors % 25 == 0:
			result += pow(p, 24)
	return result

def sum_divisors_divisible_by_25(p1, p2):
	sum_divisors = sum(pow(p1, i//5) * pow(p2, i%5) for i in range(25))
	return sum_divisors % 25 == 0

def sum_powers_of_4(sieve, till):
	result = 0
	for p1 in sieve.get_primes():
		for p2 in sieve.get_primes():
			if p2 >= p1:
				break;
			n = pow(p1, 4) * pow(p2, 4)
			if n >= till:
				break
			if sum_divisors_divisible_by_25(p1, p2):
				result += n
	return result

def sum_numbers(till):
	primes_till = ceil(pow(till, 1/4))
	sieve = PrimeSieve(primes_till)
	result = sum_power_of_24(sieve, till) + sum_powers_of_4(sieve, till)
	return result

if __name__ == "__main__":
	till = pow(10, 15)
	solution = sum_numbers(till)
	print(solution)