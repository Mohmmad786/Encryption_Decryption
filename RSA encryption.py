import math


def generate_keys(p, q):
  # 1. Calculate n (modulus)
  n = p * q

  # 2. Calculate Euler's totient function: phi(n) = (p-1)*(q-1)
  phi = (p - 1) * (q - 1)

  # 3. Choose public exponent 'e' such that 1 < e < phi and gcd(e, phi) = 1
  e = 2
  while e < phi:
    if math.gcd(e, phi) == 1:
      break
    e += 1

  # 4. Calculate private exponent 'd' (modular inverse of e mod phi)
  d = pow(e, -1, phi)

  # Public key: (e, n), Private key: (d, n)
  return ((e, n), (d, n))


def encrypt(message, public_key):
  e, n = public_key
  # Convert each character to its ASCII value and encrypt: c = (m^e) mod n
  cipher = [pow(ord(char), e, n) for char in message]
  return cipher


def decrypt(cipher, private_key):
  d, n = private_key
  # Decrypt each number and convert back to character: m = (c^d) mod n
  plain = [chr(pow(char, d, n)) for char in cipher]
  return "".join(plain)


# --- Example Usage ---
if __name__ == "__main__":
  # Two prime numbers (use much larger primes in real-world applications)
  p = 61
  q = 53

  public_key, private_key = generate_keys(p, q)
  print(f"Public Key (e, n): {public_key}")
  print(f"Private Key (d, n): {private_key}\n")

  original_message = "Hello RSA!"
  print(f"Original Message: {original_message}")

  encrypted_msg = encrypt(original_message, public_key)
  print(f"Encrypted Ciphertext: {encrypted_msg}")

  decrypted_msg = decrypt(encrypted_msg, private_key)
  print(f"Decrypted Message: {decrypted_msg}")
