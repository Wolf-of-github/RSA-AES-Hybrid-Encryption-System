#!/usr/bin/env python3
import os
import sys
import random
from math import gcd

BITS = 1024
RANDOM = random.SystemRandom()

def rand_odd_int(bits):
    n = int.from_bytes(os.urandom(bits // 8), byteorder='big') | 1
    return n | (1 << (bits - 1))

def miller_rabin_check(n, k=5):
    if n <= 3:
        return n == 2 or n == 3
    if n % 2 == 0:
        return False
    
    r, d = 0, n - 1
    while d % 2 == 0:
        d //= 2
        r += 1
    
    for _ in range(k):
        a = RANDOM.randrange(2, n - 2)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def find_prime(bits):
    while True:
        p = rand_odd_int(bits)
        if miller_rabin_check(p):
            return p

def inverse_modulo(a, m):
    m0, x0, x1 = m, 0, 1
    while a > 1:
        q = a // m
        m, a = a % m, m
        x0, x1 = x1 - q * x0, x0
    return x1 % m0

def create_rsa_pair(bits=BITS):
    e = 65537
    while True:
        p = find_prime(bits // 2)
        q = find_prime(bits // 2)
        if p != q:
            n = p * q
            phi = (p - 1) * (q - 1)
            if gcd(e, phi) == 1:
                d = inverse_modulo(e, phi)
                return (n, e), (n, d)

def store_key(filename, key):
    with open(filename, 'w') as f:
        for value in key:
            f.write(str(value) + '\n')

def run():
    if len(sys.argv) != 2:
        print("Usage: ./genkeys.py <username>")
        sys.exit(1)

    username = sys.argv[1]
    public_key, private_key = create_rsa_pair()

    store_key(f"{username}.pub", public_key)
    store_key(f"{username}.prv", private_key)
    print(f"Keys generated for {username}: {username}.pub and {username}.prv")

if __name__ == "__main__":
    run()