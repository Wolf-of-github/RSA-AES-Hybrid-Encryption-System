# RSA–AES Hybrid Encryption System

A small command-line project implementing a hybrid cryptographic system using RSA and AES for secure file encryption and decryption. Developed for CSCI 531 – Applied Cryptography (Spring 2025).

## Overview

This project demonstrates how hybrid encryption combines RSA (asymmetric encryption) for secure key exchange and AES-128 (symmetric encryption) for efficient file encryption. The system consists of two programs: `genkeys.py` for RSA key generation and `crypt.py` for file encryption and decryption using RSA + AES. The implementation showcases core cryptographic concepts including prime generation, modular arithmetic, symmetric encryption, and secure key wrapping.

## Project Structure

- genkeys.py  
- crypt.py  
- README.md  

(Generated keys, encrypted files, and test messages are not meant to be committed.)

## Key Generation (genkeys.py)

Usage: `python3 genkeys.py alice`

The program generates two large primes using Miller–Rabin primality testing, computes n = p × q, φ(n) = (p − 1)(q − 1), sets the public exponent e = 65537, computes the private exponent d as the modular inverse of e mod φ(n), and outputs `alice.pub` containing (n, e) and `alice.prv` containing (n, d).

## File Encryption & Decryption (crypt.py)

### Encryption

Usage: `python3 crypt.py -e bob.pub message.txt message.cip`

The program loads the RSA public key, generates a random 16-byte AES key, encrypts the plaintext using AES-128 in ECB mode with padding, encrypts the AES key using the RSA public key, base64-encodes both the encrypted AES key and ciphertext, and writes the structured encrypted output file containing: (1) the length of the base64 RSA-encrypted AES key, (2) the base64 RSA-encrypted AES key, and (3) the base64 AES ciphertext.

### Decryption

Usage: `python3 crypt.py -d bob.prv message.cip message.txt`

The program loads the RSA private key, reads the encrypted AES key and ciphertext, base64-decodes them, decrypts the AES key using RSA, decrypts the ciphertext using the recovered AES key, removes padding, and restores the original plaintext file.

## Concepts Demonstrated

- RSA key generation from scratch  
- Miller–Rabin primality testing  
- Modular inverse computation  
- AES-128 symmetric encryption  
- Hybrid encryption design  
- Base64 encoding for secure storage  

## Educational Scope

This is an academic implementation designed to demonstrate how asymmetric and symmetric cryptography work together in hybrid encryption systems. It is intended for educational and demonstration purposes and is not production-hardened.

## Author

Ishaan Apte  
MS Computer Science  
University of Southern California  
Spring 2025