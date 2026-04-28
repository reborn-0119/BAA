import math

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    return None

p = 3
q = 11

n = p * q
phi = (p - 1) * (q - 1)

e = 7
while gcd(e, phi) != 1:
    e += 1

d = mod_inverse(e, phi)

print("Public Key (e, n):", (e, n))
print("Private Key (d, n):", (d, n))

# Message
message = 5
print("Original Message:", message)

# Encryption
cipher = (message ** e) % n
print("Encrypted Message:", cipher)

# Decryption
decrypted = (cipher ** d) % n
print("Decrypted Message:", decrypted)