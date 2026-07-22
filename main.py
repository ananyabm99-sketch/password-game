import random

print("Welcome to PyPassword Generator")
def generate_password():
    try:
        length=int(input("Enter the length of a password(MAX=20):"))
        
        if length<=20:
            password=""
            
            while len(password)<length:
                letter=random.choice("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
                symbol=random.choice("!@#$%^&*()")
                nums=random.choice("0123456789")
                if len(password) < length:
                    password += letter
                if len(password) < length:
                    password += symbol
                if len(password) < length:
                    password += nums
            print(password)
    except ValueError:
        print("Please enter a valid integer.")
    except Exception as e:
        print(f"An error occurred: {e}")
generate_password()