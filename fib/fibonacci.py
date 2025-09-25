# Pair: Kakuru Peter Bingwa & Zulayika Nalukenge


def fibonacci(n):
    # We’ll evolve this function through TDD
    if n == 0:
        return 0
    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)
