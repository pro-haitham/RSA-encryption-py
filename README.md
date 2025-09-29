# RSA-encryption-py
RSA encryption Using python 


RSA Encryption Tool in Python
This project is a simple, command-line tool that demonstrates the RSA public-key encryption algorithm. It allows a user to generate a public/private key pair, encrypt a message, and then decrypt it.

This implementation is intended for educational purposes to show the core mathematical steps of the RSA algorithm.

Features
Key Generation: Creates a 1024-bit RSA key pair (a public key and a private key) and saves them into separate files (Pub.txt and Priv.txt).

Encryption: Takes a text message from the user, encrypts it using the public key, and saves the resulting ciphertext to cipher.txt.

Decryption: Reads the ciphertext and the private key from their respective files and decrypts the message, printing the original text to the console.

File-Based: All keys and the encrypted message are stored in local .txt files for clarity and persistence between steps.

Requirements
Python 3.6 or newer

The pycryptodome library

Before running the script, you must install the required library. You can do this using pip.

Installation Command:

pip install pycryptodome

How to Use
Save the Code: Save the script as a Python file (e.g., rsa_tool.py).

Install the Library: Open your terminal or command prompt and run the installation command above.

Run the Script: Navigate to the directory where you saved the file and run it from your terminal:

python rsa_tool.py

On some Windows systems, you may need to use the py command instead:

py rsa_tool.py

Follow the Prompts: When you run the script, it will:
a. Automatically generate the Pub.txt and Priv.txt key files.
b. Prompt you to enter the text you want to encrypt.
c. Encrypt your message and save it to cipher.txt.
d. Immediately decrypt the message and show you the original text.

Disclaimer
This is a "textbook" implementation of RSA. It does not include critical security features like cryptographic padding (e.g., OAEP), which are necessary to prevent certain types of attacks. As such, this script should NOT be used for securing sensitive data in a real-world application. Its primary purpose is for learning and demonstration.
