passwords = []

try:
    with open("passwords.txt", "r") as file:
        for line in file:
            site, username, password = line.strip().split(",", 2)
            passwords.append((site, username, password))
except FileNotFoundError:
    pass

while True:
    print("1. Add Password")
    print("2. View Password")
    print("3. Exit")
    choice = input("Choose number:").lower()

    if choice == "1":
        site = input("Website: ").lower()
        username = input("Username: ")
        password = input("Password: ")

        passwords.append((site, username, password))

        with open("passwords.txt", "a") as file:
            file.write(f"{site},{username},{password}\n")

        print("Saved!")

    elif choice == "2":
       search_site = input("Enter the website name:").lower()

       found = False

       for site, username, password in passwords:
           if site.lower() == search_site.lower():
               print(f"Username: {username} | Password:{password}")
               found = True
               break

       if not found:
           print("No account was found for this website")

    elif choice == "3":
        break
