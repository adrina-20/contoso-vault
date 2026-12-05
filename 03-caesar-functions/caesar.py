ALPHABET_SIZE: int = 26

def shift_char(character: str, key: int) -> str:
    if "A" <= character <= "Z":
        shifted: int = ord(character) + key

        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE

        if shifted < ord("A"):
            shifted += ALPHABET_SIZE

        shifted_character: str = chr(shifted)

    elif "a" <= character <= "z":
        shifted = ord(character) + key

        if shifted > ord("z"):
            shifted -= ALPHABET_SIZE

        if shifted < ord("a"):
            shifted += ALPHABET_SIZE

        shifted_character = chr(shifted)

    else:
        shifted_character = character

    return shifted_character

#add encryption 
def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    character: str

    for character in message:
        ciphertext += shift_char(character, key)

    return ciphertext


#add decryption 
def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)


#main program 
message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = encrypt(message, key)
print("Ciphertext:", ciphertext)

plaintext: str = decrypt(ciphertext, key)
print("Plaintext:", plaintext)

assert plaintext == message
