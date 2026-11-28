ALPHABET_SIZE: int = 26 

message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = ""

for character in message:
    if "A" <= character <= "Z":
        shifted: int = ord(character) + key
        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE
        ciphertext += chr(shifted)
    else:
        ciphertext += character

print("Ciphertext:", ciphertext)
