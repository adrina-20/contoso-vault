ALPHABET_SIZE: int = 26

def shift_char(character: str, key: int) -> str:
    if character.isalpha():
        if character.isupper():
            alphabet_start: int = ord("A")
        else:
            alphabet_start: int = ord("a")
    
        shifted: int = (ord(character) - alphabet_start + key) % ALPHABET_SIZE
        shifted_character: str = chr(shifted + alphabet_start)

    else:
        shifted_character = character

    return shifted_character

def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    character: str

    for character in message:
        ciphertext += shift_char(character, key)

    return ciphertext


def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)


message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = encrypt(message, key)
print("Ciphertext:", ciphertext)

plaintext: str = decrypt(ciphertext, key)
print("Plaintext:", plaintext)


assert plaintext == message
