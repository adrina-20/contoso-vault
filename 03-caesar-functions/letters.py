# Function to count letters in a message
def count_letters(message: str) -> int:
    count: int = 0
    character: str

    # Go through each character in the message
    for character in message:

        # Count uppercase letters
        if "A" <= character <= "Z":
            count += 1

        # Count lowercase letters
        elif "a" <= character <= "z":
            count += 1

    return count


# Get the message from the user
message: str = input("Message: ")

# Count the letters in the message
letters: int = count_letters(message)

# Display the total number of letters
print("Letters:", letters)
