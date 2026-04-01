"""
Name: Sydney Umezurike
Date: February 22, 2025
Description: This program validates user inputs for age, username, and email securely.
It continuously prompts for valid input rather than exiting on the first error.
Dynamic analysis is applied using icontract, specifically on the check_age function 
to ensure the converted age is a whole number between 0 and 150, while preserving 
the integrity of the rest of the code.
"""


import re
import icontract

@icontract.ensure(lambda result: isinstance(result, int) and 0 <= result <= 150,
                  "Postcondition: Age must be an integer between 0 and 150.")
def check_age(raw_age):
    """
    This function makes sure your age is a proper number between 0 and 150.
    
    Parameters:
        raw_age (str): The age you typed in as a string.
    
    Returns:
        int: Your age as an integer, if it is valid.
    
    Raises:
        ValueError: If 'raw_age' cannot be converted to an integer.
        icontract.ViolationError: If the age is not a number between 0 and 150.
    """
    # try:
    age = int(raw_age)
    # except ValueError:
    #     raise ValueError("Oops! Your age must be a number. Try again!")
    
    # if age < 0 or age > 150:
    #     raise ValueError("Your age should be between 0 and 150.")
    
    return age

@icontract.ensure(lambda result: 3 <= len(result) <= 20,
                  "Postcondition: Username must have between 3 and 20 characters.")
def check_username(raw_username):
    """
    This function makes sure your username isn’t too short or too long.
    
    Parameters:
        raw_username (str): The username you entered.
    
    Returns:
        str: Your username if it's between 3 and 20 characters.
    
    Raises:
        ValueError: If the username length isn’t within the range.
    """
    if len(raw_username) < 3 or len(raw_username) > 20:
        raise ValueError("Your username must be between 3 and 20 characters long.")
    return raw_username

@icontract.ensure(lambda result: re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', result) is not None,
                  "Postcondition: Email must match the expected format.")
def check_email(raw_email):
    """
    Checks if your email is formatted properly.
    
    Parameters:
        raw_email (str): The email address you entered.
    
    Returns:
        str: Your email if it matches the expected pattern.
    
    Raises:
        ValueError: If the email format doesn't match the expected pattern.
    """
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(pattern, raw_email):
        raise ValueError("That doesn't look like a valid email address.")
    
    return raw_email

def get_valid_input(prompt, validation_func):
    """
    Continuously prompts the user until the validation function accepts the input.
    
    Parameters:
        prompt (str): The prompt to display.
        validation_func (function): The function to validate the input.
    
    Returns:
        The validated input.
    """
    while True:
        user_response = input(prompt)
        try:
            return validation_func(user_response)
        except (ValueError, icontract.ViolationError) as error:
            print(f"Error: {error}\n")

def main():
    # Check your age by re-prompting until valid input is received
    user_age = get_valid_input("Enter your age: ", check_age)
    
    # Check your username by re-prompting until valid input is received
    user_name = get_valid_input("Enter a username: ", check_username)
    
    # Check your email address by re-prompting until valid input is received
    user_email = get_valid_input("Enter your email address: ", check_email)
    
    # After all checks are passed, show the inputs
    print("\nAll good! Your inputs have been validated:")
    print(f"Age: {user_age}")
    print(f"Username: {user_name}")
    print(f"Email: {user_email}")
    
    # Print my name and date
    print("\nProgrammed by Sydney Umezurike on February 22, 2025.")

if __name__ == "__main__":
    main()