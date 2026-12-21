from math import factorial, gcd, isqrt


def primes_through(limit):
    mask = bytearray(b'\x01') * (limit + 1)
    mask[:2] = b'\x00\x00'
    for prime in range(2, isqrt(limit) + 1):
        if mask[prime]:
            start = prime * prime
            mask[start:limit + 1:prime] = b'\x00' * ((limit - start) // prime + 1)
    return [number for number in range(2, limit + 1) if mask[number]]


def distinct_factors(number):
    factors = set()
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            factors.add(divisor)
            while number % divisor == 0:
                number //= divisor
        divisor += 1
    if number > 1:
        factors.add(number)
    return factors


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def main():
    primes = primes_through(48**3)
    window = small = large = tail = 0
    for index in range(2, 49):
        base = factorial(index)
        cutoff = index**3
        divisors = [order for order in range(1, 2*index + 1) if 2*index % order == 0]
        factors = set()
        for prime in primes:
            if prime > cutoff:
                break
            if pow(base, index, prime) != prime - 1:
                continue
            factors.add(prime)
            require(prime > index and pow(base, 2*index, prime) == 1, (index, prime))
            order = next(candidate for candidate in divisors if pow(base, candidate, prime) == 1)
            bound = gcd(2*index, prime - 1)
            require(bound % order == 0 and pow(base, index, prime) != 1, (index, prime, order))
            require(all(pow(base, order // factor, prime) != 1 for factor in distinct_factors(order)),
                    (index, prime, order))
            if prime**4 <= index**7:
                window += 1
            elif order**4 <= index:
                require((base**order - 1) % prime == 0, (index, prime, order))
                small += 1
            else:
                require(1 <= (prime - 1) // order <= cutoff, (index, prime, order))
                large += 1
        if index <= 5:
            complete = distinct_factors(base**index + 1)
            require(factors == {prime for prime in complete if prime <= cutoff}, index)
            tail += len(complete - factors)

    print('For 2 <= n <= 48, prime divisors p <= n^3 satisfy p > n and ord_p(n!) divides gcd(2n,p-1).')
    print(f'With epsilon = 1/4: {window} near n, {small} middle-range with small order, '
          f'and {large} middle-range with large order (counting pairs (n,p)).')
    print(f'Complete factorizations for 2 <= n <= 5 give {tail} pairs (n,p) above n^3.')


if __name__ == '__main__':
    main()
