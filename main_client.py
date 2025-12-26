import getpass
import requests

def reg(): # register new user
    print("Create a new account")

    username = input("Username: ")
    
    while True:
        try:
            password = getpass.getpass()
            password2 = getpass.getpass("Repeat password: ")

            if password != password2:
                print("The passwords don't match!")
                continue
            else:
                break
        except:
            pass # silent death

    return [username, password]


def init():
    print("Welcome to Vaultage Client!")

    print("Please login")

    username = input("Username: ")
    
    try:
        password = getpass.getpass()
    except:
        pass # silent death

    return [username, password]

def display_options():
    print("1: Login\n2: Register")
    return input("> ")

def main():
    while True:
        op = display_options()

        if op == '1':
            [username, password] = init()

            r = requests.post('https://127.0.0.1:4443', data={'log': f'{username}:{password}'}, verify='cert.pem')

            try:
                r = r.text.split(":")[1]
                if r == 'logok':
                    print("Almost there! Please enter your OTP.")
                    otp = input("> ")
            except:
                print("Something went wrong. Login unsuccessful.")

        elif op == '2':
            [username, password] = reg()

            r = requests.post('https://127.0.0.1:4443', data={'reg': f'{username}:{password}'}, verify='cert.pem')

            try:
                r = r.text.split(":")[1]
                if r == 'regok':
                    print("User registered successfully!\nPlease login now.")
            except:
                print("Something went wrong. Registeration unsuccessful.")


    # print(f"Welcome {username}! Your password is {password}")

main()