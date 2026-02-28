#!/usr/bin/env python3
import sys
import os
import base64
from Crypto.Cipher import AES

def fill_block(data):
    padding_len = 16 - len(data) % 16
    return data + bytes([padding_len] * padding_len)

def strip_pad(data):
    padding_len = data[-1]
    return data[:-padding_len]

def rsa_enc(m, e, n):
    return pow(m, e, n)

def rsa_dec(c, d, n):
    return pow(c, d, n)

def load_key(filename):
    with open(filename, 'r') as f:
        lines = f.read().splitlines()
        n = int(lines[0])
        exp = int(lines[1])
    return n, exp

def aes_enc(data, key_bytes):
    cipher = AES.new(key_bytes, AES.MODE_ECB)
    return cipher.encrypt(fill_block(data))

def aes_dec(ciphertext, key_bytes):
    cipher = AES.new(key_bytes, AES.MODE_ECB)
    return strip_pad(cipher.decrypt(ciphertext))

def grab_file(filename):
    with open(filename, 'rb') as f:
        return f.read()

def dump_file(filename, data):
    with open(filename, 'wb') as f:
        f.write(data)

def do_encrypt(pubkey_file, in_file, out_file):
    n, e = load_key(pubkey_file)
    plaintext = grab_file(in_file)
    aes_key = os.urandom(16)
    aes_key_int = int.from_bytes(aes_key, byteorder='big')
    encrypted_key_int = rsa_enc(aes_key_int, e, n)
    encrypted_key_bytes = encrypted_key_int.to_bytes((n.bit_length() + 7) // 8, byteorder='big')
    encrypted_key_b64 = base64.b64encode(encrypted_key_bytes)
    ciphertext = aes_enc(plaintext, aes_key)
    ciphertext_b64 = base64.b64encode(ciphertext)
    with open(out_file, 'wb') as f:
        f.write(f"{len(encrypted_key_b64)}\n".encode())
        f.write(encrypted_key_b64 + b'\n')
        f.write(ciphertext_b64)

def do_decrypt(prvkey_file, in_file, out_file):
    n, d = load_key(prvkey_file)
    with open(in_file, 'rb') as f:
        key_len = int(f.readline())
        encrypted_key_b64 = f.read(key_len)
        ciphertext_b64 = f.read()
    encrypted_key_bytes = base64.b64decode(encrypted_key_b64)
    ciphertext = base64.b64decode(ciphertext_b64)
    encrypted_key_int = int.from_bytes(encrypted_key_bytes, byteorder='big')
    aes_key_int = rsa_dec(encrypted_key_int, d, n)
    aes_key = aes_key_int.to_bytes(16, byteorder='big')
    plaintext = aes_dec(ciphertext, aes_key)
    dump_file(out_file, plaintext)

def launch():
    if len(sys.argv) != 5:
        print("Usage: ./crypt.py <-e|-d> <keyfile> <inputfile> <outputfile>")
        sys.exit(1)
    mode, keyfile, infile, outfile = sys.argv[1:]
    if mode == '-e':
        do_encrypt(keyfile, infile, outfile)
        print(f"Encrypted {infile} → {outfile}")
    elif mode == '-d':
        do_decrypt(keyfile, infile, outfile)
        print(f"Decrypted {infile} → {outfile}")
    else:
        print("Unknown mode. Use -e to encrypt or -d to decrypt.")
        sys.exit(1)

if __name__ == "__main__":
    launch()