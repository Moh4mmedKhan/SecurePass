import secrets
import string
import math
import time

# -------------------------
# ASCII Art Splash
# -------------------------
def show_title():
    ascii_art =r"""  
  _________                                 __________                       
 /   _____/ ____   ____  __ _________   ____\______   \_____    ______ ______
 \_____  \_/ __ \_/ ___\|  |  \_  __ \_/ __ \|     ___/\__  \  /  ___//  ___/
 /        \  ___/\  \___|  |  /|  | \/\  ___/|    |     / __ \_\___ \ \___ \ 
/_______  /\___  >\___  >____/ |__|    \___  >____|    (____  /____  >____  >
        \/     \/     \/                   \/               \/     \/     \/  
"""
    print(ascii_art)
    print("Welcome to SecurePass — by Mohammed\n")
    time.sleep(1)


def explain_entropy():
    print("\n🔑 Entropy = randomness measure in bits.")
    print("More entropy = harder to guess.")

def generate_password(length=16, use_upper=True, use_digits=True, use_symbols=True):
    chars = string.ascii_lowercase
    if use_upper: chars += string.ascii_uppercase
    if use_digits: chars += string.digits
    if use_symbols: chars += string.punctuation
    return ''.join(secrets.choice(chars) for _ in range(length))

def password_strength(password):
    length = len(password)
    categories = 0
    if any(c.islower() for c in password): categories += 1
    if any(c.isupper() for c in password): categories += 1
    if any(c.isdigit() for c in password): categories += 1
    if any(c in string.punctuation for c in password): categories += 1

    # Calculate entropy
    pool_size = 0
    if any(c.islower() for c in password): pool_size += 26
    if any(c.isupper() for c in password): pool_size += 26
    if any(c.isdigit() for c in password): pool_size += 10
    if any(c in string.punctuation for c in password): pool_size += len(string.punctuation)

    entropy = length * math.log2(pool_size) if pool_size else 0

    if entropy < 28: strength = "Very Weak"
    elif entropy < 36: strength = "Weak"
    elif entropy < 60: strength = "Moderate"
    elif entropy < 128: strength = "Strong"
    else: strength = "Very Strong"

    return strength, entropy

def brute_force_time(password, guesses_per_second=1_000_000_000):
    pool_size = 0
    if any(c.islower() for c in password): pool_size += 26
    if any(c.isupper() for c in password): pool_size += 26
    if any(c.isdigit() for c in password): pool_size += 10
    if any(c in string.punctuation for c in password): pool_size += len(string.punctuation)

    total_combinations = pool_size ** len(password)
    seconds = total_combinations / guesses_per_second

    # to readable units
    units = ['seconds', 'minutes', 'hours', 'days', 'years']
    i = 0
    while seconds > 60 and i < len(units)-1:
        seconds /= 60
        i += 1

    return f"{seconds:.2f} {units[i]}"

# -------------------------
# Interactive Menu
# -------------------------
def main_menu():
    while True:
        print("\n--- SecurePass Menu ---")
        print("1. Generate Password")
        print("2. Check Password Strength")
        print("3. Exit")        
        choice = input("Choose an option (1-3): ")

        if choice == '1':
            try:
                length = int(input("Password length (e.g., 16): "))
            except ValueError:
                print("Invalid number! Using default length 16.")
                length = 16
            use_upper = input("Include uppercase? (y/n): ").lower() == 'y'
            use_digits = input("Include digits? (y/n): ").lower() == 'y'
            use_symbols = input("Include symbols? (y/n): ").lower() == 'y'
            password = generate_password(length, use_upper, use_digits, use_symbols)
            print(f"\nGenerated password: {password}")
            strength, entropy = password_strength(password)
            print(f"Strength: {strength} | Entropy: {entropy:.2f} bits")
            print(f"Estimated brute-force (10^9 guesses/sec): {brute_force_time(password)}")
            print("Thank You, have a great day!")
         
            if input("\nDo you want to know what entropy means? (1=yes, 0=no): ") == "1":
                explain_entropy()

        elif choice == '2':
            password = input("Enter password to check: ")
            strength, entropy = password_strength(password)
            print(f"\nStrength: {strength} | Entropy: {entropy:.2f} bits")
            print(f"Estimated brute-force time: {brute_force_time(password)}")
            print("Thank You, have a great day!")

            if input("\nDo you want to know what entropy means? (1=yes, 0=no): ") == "1":
                explain_entropy()

        elif choice == '3':
            print("Exiting SecurePass... Stay Secure!")
            break

        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    show_title()
    main_menu()
