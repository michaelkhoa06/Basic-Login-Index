usernames = []
passwords = []

def register():
    username = input("Username: ").strip()
    if username in usernames:
        print("Username already exists")
        return
    usernames.append(username)
    password = input("Password: ")
    passwords.append(password)
    print("Registered!")

def login():
    username = input("Username: ").strip()
    password = input("Password: ")

    if username not in usernames:
        print("Username is not found")
        return

    i = usernames.index(username)   
    if passwords[i] == password:          
        print("Logged in!")
    else:
        print("Password is incorrect")


while True:
    print("1) Register")
    print("2) Login")
    print("3) Quit")
    choice = input("Pick: ")

    if choice == "1":
        register()
    elif choice =="2":
        login()
    elif choice == "3":
        break
    else:
        print("Invalid Choice")
