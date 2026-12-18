from math import isqrt


def odd_sum(n: int) -> int:
    return sum(2 * k - 1 for k in range(1, n + 1))


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return False
    return True


if __name__ == "__main__":
    ok = all(odd_sum(n) == n * n for n in range(1, 1000))
    print("conjecture sum(2k-1) = n^2 holds for n=1..999:", ok)
    primes = [p for p in range(2, 200) if is_prime(p)]
    beyond = [p for p in primes if p > 3]
    print("primes > 3 are 1 or 5 mod 6 up to 200:",
          all(p % 6 in (1, 5) for p in beyond))
    print("first 12 primes:", primes[:12])
