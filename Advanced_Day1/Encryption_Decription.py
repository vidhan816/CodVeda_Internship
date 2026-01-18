def encrypt_text(text, shift):
    encrypted = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            encrypted += chr((ord(char) - base + shift) % 26 + base)
        else:
            encrypted += char
    return encrypted


def decrypt_text(text, shift):
    return encrypt_text(text, -shift)


def encrypt_file(input_file, output_file, shift):
    with open(input_file, 'r') as file:
        data = file.read()

    encrypted_data = encrypt_text(data, shift)

    with open(output_file, 'w') as file:
        file.write(encrypted_data)

    print("File encrypted successfully!")


def decrypt_file(input_file, output_file, shift):
    with open(input_file, 'r') as file:
        data = file.read()

    decrypted_data = decrypt_text(data, shift)

    with open(output_file, 'w') as file:
        file.write(decrypted_data)

    print("File decrypted successfully!")


print("File Encryption / Decryption Program")
print("1. Encrypt File")
print("2. Decrypt File")

choice = input("Enter your choice (1/2): ")
shift = 3 

if choice == '1':
    infile = input("Enter file name to encrypt: ")
    outfile = "encrypted.txt"
    encrypt_file(infile, outfile, shift)

elif choice == '2':
    infile = input("Enter file name to decrypt: ")
    outfile = "decrypted.txt"
    decrypt_file(infile, outfile, shift)

else:
    print("Invalid choice!")
