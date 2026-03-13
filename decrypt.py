from cryptography.fernet import Fernet

with open("key.key", "rb") as file:    key = file.read()

fernet = Fernet(key)

with open("encrypted.enc", "rb") as enc_file:    encrypted = enc_file.read()

decrypted = fernet.decrypt(encrypted)

with open("decrypted.txt", "wb") as dec_file:    dec_file.write(decrypted)

print("File decrypted successfully")
