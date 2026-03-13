from cryptography.fernet import Fernet

with open("key.key","rb") as file:    key = file.read()

fernet = Fernet(key)

with open("sample.txt", "rb") as file:    original = file.read()

encrypted = fernet.encrypt(original)

with open("encrypted.enc" , "wb") as enc_file:    enc_file.write(encrypted)

print("File encrypted successfully!")
