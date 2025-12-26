import getpass

def init():
    print("Welcome to Vaultage Client!")

    print("Please login")

    username = input("Username: ")
    
    try:
        password = getpass.getpass()
    except:
        pass # silent death

    return [username, password]

def main():
    [username, password] = init()



    print(f"Welcome {username}! Your password is {password}")

def handle_req(body):
    if ":" not in body:
        return [400, "err"]
    
    body = body.split(":")
    
    if body[0] == "reg": # reg:username:password # register
        return handle_reg(body[1], body[2])

    elif body[0] == "log": # log:username:password # login
       return handle_log(body[1], body[2])

    elif body[0] == "otp": # otp:getsecret:username # get user's secret generated
       return handle_otp(body[1], body[2:])

    else:
        return [400, "err"]

main()