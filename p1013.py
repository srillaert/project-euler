from math import ceil
from prime_sieve import PrimeSieve

def sum_divisors_divisible_by_25(p1, p2):
	sum_divisors = 0
	for i in range(25):
		sum_divisors += pow(p1, i//5) * pow(p2, i%5)
	return sum_divisors % 25 == 0

def get_sum_numbers(till):
	primes_till = ceil(pow(till, 1/4))
	sum = 0
	sieve = PrimeSieve(primes_till)
	for p1 in sieve.get_primes():
		for p2 in sieve.get_primes():
			if p2 >= p1:
				break;
			n = pow(p1, 4) * pow(p2, 4)
			if n >= till:
				break
			if sum_divisors_divisible_by_25(p1, p2):
				sum += n
	return sum

if __name__ == "__main__":
	sum = get_sum_numbers(pow(10, 15))
	print(sum)

