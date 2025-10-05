from modules import hash_cracker, web_cracker

def show_menu():
    print("""
     Kraken: The Ultimate Password Cracker
    ---------------------------------------
    1. Crack hashed password (local)
    2. Brute-force HTTP login
    3. Exit
    """)

def main():
    while True:
        show_menu()
        choice = input("Choose an option: ")
        if choice == "1":
            hash_val = input("Enter hash to crack: ")
            algo = input("Algorithm (md5/sha256): ").lower()
            wordlist = "wordlists/common.txt"
            hash_cracker.crack_hash(hash_val, wordlist, algo)
        elif choice == "2":
            url = input("Target login URL: ")
            username = input("Username: ")
            user_field = input("Form field for username [default: username]: ") or "username"
            pass_field = input("Form field for password [default: password]: ") or "password"
            wordlist = "wordlists/common.txt"
            web_cracker.brute_force_http_login(url, username, wordlist, user_field, pass_field)
        elif choice == "3":
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
