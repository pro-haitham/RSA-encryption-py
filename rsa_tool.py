from Crypto.Util import number
import os

BIT_SIZE = 1024 # Using 1024 bits, but 2048 is more common now

def generate_key():
    """
    Generates a public/private key pair and saves them to files.
    """
    print("Generating RSA key pair...")
    
    # Step 1: Generate two large prime numbers, p and q.
    # getPrime is a secure way to generate primes.
    p = number.getPrime(BIT_SIZE // 2, randfunc=os.urandom)
    q = number.getPrime(BIT_SIZE // 2, randfunc=os.urandom)

    # Step 2: Calculate n = p * q
    n = p * q

    # Step 3: Calculate phi(n) = (p - 1) * (q - 1)
    phi = (p - 1) * (q - 1)

    # Step 4: Choose e. 65537 is a common and efficient choice.
    e = 65537

    # Step 5: Calculate d, the modular multiplicative inverse of e mod phi.
    # pow(e, -1, phi) is the Python 3.8+ way to do this.
    d = number.inverse(e, phi) # More compatible version
    # d = pow(e, -1, phi) # Python 3.8+

    # Save the keys to files
    # Public key is (e, n)
    with open("Pub.txt", "w") as f:
        f.write(f"{e}\n{n}")
        
    # Private key is (d, n)
    with open("Priv.txt", "w") as f:
        f.write(f"{d}\n{n}")
        
    print("Key generation complete!")

def encrypt(message_str):
    """
    Encrypts a message using the public key.
    """
    # Read the public key (e, n) from the file
    with open("Pub.txt", "r") as f:
        e = int(f.readline())
        n = int(f.readline())

    # Convert the message string into an integer.
    # The message is first encoded to bytes, then converted to a big integer.
    m = int.from_bytes(message_str.encode('utf-8'), 'big')

    # Encrypt: c = m^e mod n
    c = pow(m, e, n)
    
    # Save the encrypted message (ciphertext) to a file
    with open("cipher.txt", "w") as f:
        f.write(str(c))
        
    print(f"\nEncrypted message: {c}")

def decrypt():
    """
    Decrypts a message using the private key.
    """
    # Read the private key (d, n) and the ciphertext (c)
    with open("Priv.txt", "r") as f:
        d = int(f.readline())
        n = int(f.readline())

    with open("cipher.txt", "r") as f:
        c = int(f.readline())
        
    # Decrypt: m = c^d mod n
    m = pow(c, d, n)
    
    # Convert the decrypted integer back into a string.
    # The integer's bit length helps determine the number of bytes.
    # (m.bit_length() + 7) // 8 calculates the required bytes.
    decrypted_message = m.to_bytes((m.bit_length() + 7) // 8, 'big').decode('utf-8')
    
    print(f"\nDecrypted message: {decrypted_message}")

# Main execution block
if __name__ == "__main__":
    generate_key()
    
    user_input = input("\nPlease enter the text you want to encrypt: ")
    encrypt(user_input)
    
    decrypt()