
# Function to count letters in a message
def count_letters(message: str) -> int:
    count: int = 0
    character: str

    # Going through each character in the message
    for character in message:
     
        if character.isalpha():
            count += 1

    return count


# Geting the message from the user
message: str = input("Message: ")


letters: int = count_letters(message)

# Displaying the total number of letters
print("Letters:", letters)
