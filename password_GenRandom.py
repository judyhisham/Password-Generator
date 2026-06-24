import random
import string

UPPERCASE = string.ascii_uppercase
LOWERCASE = string.ascii_lowercase
DIGITS    = string.digits
SYMBOLS   = "!@#$%^&*()-_=+[]{}"


def build_charset(use_upper, use_lower, use_digits, use_symbols):
    charset = ""
    if use_upper:   charset += UPPERCASE
    if use_lower:   charset += LOWERCASE
    if use_digits:  charset += DIGITS
    if use_symbols: charset += SYMBOLS
    return charset

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    charset = build_charset(use_upper, use_lower, use_digits, use_symbols)

    guaranteed = []
    if use_upper:   guaranteed.append(random.choice(UPPERCASE))
    if use_lower:   guaranteed.append(random.choice(LOWERCASE))
    if use_digits:  guaranteed.append(random.choice(DIGITS))
    if use_symbols: guaranteed.append(random.choice(SYMBOLS))

    remaining = [random.choice(charset) for _ in range(length - len(guaranteed))]

    result = guaranteed + remaining
    random.shuffle(result)

    return "".join(result)


def check_strength(password):
    score = 0
    if len(password) >= 12: score += 1
    if len(password) >= 16: score += 1
    if any(c.isupper() for c in password): score += 1
    if any(c.islower() for c in password): score += 1
    if any(c.isdigit() for c in password): score += 1
    if any(c in SYMBOLS for c in password): score += 1

    if score <= 2: return "Weak"
    if score == 3: return "Fair"
    if score == 4: return "Good"
    return "Strong"

class PasswordHistory:
    def __init__(self, max_size=5):
        self.max_size = max_size
        self._history = []

    def save(self, password):
        if any(e["password"] == password for e in self._history):
            print("  (already in history, skipping)")
            return
        self._history.insert(0, {"password": password, "strength": check_strength(password)})
        if len(self._history) > self.max_size:
            self._history.pop()

    def show(self):
        if not self._history:
            print("  No saved passwords yet.")
            return
        for i, e in enumerate(self._history, 1):
            print(f"  {i}. {e['password']}   [{e['strength']}]")


def ask_yes_no(prompt):
    while True:
        ans = input(prompt + " (y/n): ").strip().lower()
        if ans in ("y", "n"):
            return ans == "y"
        print("  Please enter y or n.")

def ask_int(prompt, min_val, max_val):
    while True:
        try:
            val = int(input(prompt).strip())
            if min_val <= val <= max_val:
                return val
            print(f"  Enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("  That's not a valid number.")

def print_divider():
    print("\n" + "─" * 45 + "\n")


def main():
    print("\n╔═══════════════════════════════════════════╗")
    print("║         Secure Password Generator        ║")
    print("╚═══════════════════════════════════════════╝\n")

    history = PasswordHistory(max_size=5)

    while True:
        print("Options:")
        print("  1. Generate a password")
        print("  2. Check strength of your own password")
        print("  3. View saved passwords")
        print("  4. Exit")

        choice = input("\nChoose (1-4): ").strip()
        print_divider()

        if choice == "1":
            length = ask_int("Password length (8 to 64): ", 8, 64)

            print()
            use_upper   = ask_yes_no("Include uppercase letters (A-Z)?")
            use_lower   = ask_yes_no("Include lowercase letters (a-z)?")
            use_digits  = ask_yes_no("Include numbers (0-9)?")
            use_symbols = ask_yes_no("Include symbols (!@#$...)?")

            if not any([use_upper, use_lower, use_digits, use_symbols]):
                print("\n  You must select at least one character type.")
                print_divider()
                continue

            num_types = sum([use_upper, use_lower, use_digits, use_symbols])
            if length < num_types:
                print(f"\n  Length too short for {num_types} character types. Increase length.")
                print_divider()
                continue

            password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
            strength = check_strength(password)

            print(f"\n  Generated : {password}")
            print(f"  Strength  : {strength}")

            if ask_yes_no("\nSave this password to history?"):
                history.save(password)
                print("  Saved.")

        elif choice == "2":
            user_pw = input("Enter your password: ").strip()
            if not user_pw:
                print("  No password entered.")
            else:
                strength = check_strength(user_pw)
                print(f"\n  Password : {user_pw}")
                print(f"  Strength : {strength}")

                if ask_yes_no("\nSave this password to history?"):
                    history.save(user_pw)
                    print("  Saved.")

        elif choice == "3":
            print("Saved passwords (most recent first):\n")
            history.show()

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Enter 1, 2, 3, or 4.")

        print_divider()

if __name__ == "__main__":
    main()