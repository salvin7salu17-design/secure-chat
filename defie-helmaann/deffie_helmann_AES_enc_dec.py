from Crypto.Cipher import AES
import os

# Shared prime and base for Diffie-Hellman
p = 23
g = 5

def calculate_shared_secret(private_key, public_key, prime):
    # Calculate the shared secret key using the private and received public key
    print("public_key:",public_key,type(public_key))
    print("private_key:",private_key,type(private_key))
    print("prime:",prime,type(prime))
    shared_secret = pow(public_key, private_key, prime)
    return shared_secret

def encrypt_message(shared_secret, message):
    # Generate a random IV (Initialization Vector)
    iv = os.urandom(16)

    # AES encryption using the shared secret key
    cipher = AES.new(shared_secret.to_bytes(16, byteorder='big'), AES.MODE_CFB, iv)
    encrypted_message = cipher.encrypt(message.encode())
    return encrypted_message, iv

def decrypt_message(shared_secret, encrypted_message, iv):
    # AES decryption using the shared secret key and IV
    cipher = AES.new(shared_secret.to_bytes(16, byteorder='big'), AES.MODE_CFB, iv)
    decrypted_message = cipher.decrypt(encrypted_message).decode()
    return decrypted_message

# Alice and Bob generate private keys, public keys, and shared secret keys
alice_private_key = 6  # Choose a random value
bob_private_key = 15  # Choose a random value

alice_public_key = pow(g, alice_private_key, p)
bob_public_key = pow(g, bob_private_key, p)

shared_secret_alice = calculate_shared_secret(alice_private_key, bob_public_key, p)
shared_secret_bob = calculate_shared_secret(bob_private_key, alice_public_key, p)

print("shared secret data type:",type(shared_secret_alice))
print("shared secret data:",shared_secret_alice)

# Message to be encrypted
message = "Hello, Bob!"

# Alice encrypts the message
encrypted_message, iv = encrypt_message(shared_secret_alice, message)
print("shared secret data type:",type(iv))
print("shared secret data:",shared_secret_alice)

# Bob decrypts the message
decrypted_message = decrypt_message(shared_secret_bob, encrypted_message, iv)

print(f"Original Message: {message}")
print(f"Encrypted Message: {encrypted_message.hex()}")
print(f"Decrypted Message: {decrypted_message}")
