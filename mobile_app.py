# server gets this IP and stores it and uses it to send OTP laterimport getpass
from time import sleep
import requests
import getpass
import http.server
import ssl
from handler import *
from urllib.parse import parse_qs, unquote

def init():
    print("\nPlease login")

    username = input("Username: ")
    
    try:
        password = getpass.getpass()
    except:
        pass # silent death

    return [username, password]

def setup():
    try:
        with open(".mobile_app_companion", "r") as f:
            ishere = f.readline()
            return [55, ""]
    
    except FileNotFoundError: # user first time opened authentication app
        print("Welcome to Vaultage MFA companion app.")
        sleep(2)
        with open(".mobile_app_companion", "w") as f:
            f.write("yes.")
        
        while True:
            [username, password] = init()

            print("Please wait while we register this application with the server.")
            r = requests.post('https://127.0.0.1:4443', data={'log': f'{username}:{password}'}, verify='cert.pem')

            if r.text.split(":")[1] != "logok":
                print("You have entered invalid credentials.\nRetrying..")
                continue

            else:
                print("Logged in successfully!")
                return [44, username]

def main():
    while True:
        res_set = setup()
        if res_set[0] == 44:
            r = requests.post('https://127.0.0.1:4443', data={'conn': f'{res_set[1]}:127.0.0.1-4444'}, verify='cert.pem')
            
            try:
                if r.text.split(":")[1] == "connok":
                    print("Successfully registered with the server. The app is ready to receive OTPs.\n")
            except:
                print("Something went wrong, exiting.")
                exit(400)

        elif res_set[0] == 55:
            # client already connected the MFA app with the server, just display the OTP
            
            class MyHandler(http.server.BaseHTTPRequestHandler):

                def do_POST(self):
                    length = int(self.headers.get('Content-Length', 0))
                    body = self.rfile.read(length).decode()

                    # print("\n[+] New message received:")
                    # handle incoming request
                    
                    data = parse_qs(body)
                    for key in data:
                        data[key] = [unquote(v) for v in data[key]]

                    for key, val in data.items():
                        body = f"{key}:{val[0]}"

                    # print(body)

                    # exit()

                    if body.split(":")[0] == "otp":
                        print(f"OTP: {body.split(":")[2]}")
                    # res = handle_req(body)

                    # response_body = b"res:" + str(res[1]).encode()
                    # self.send_response(res[0])
                    # self.send_header('Content-Length', str(len(response_body)))
                    # self.end_headers()
                    # self.wfile.write(response_body)

                # def do_GET(self):
                #     # print(f"[+] GET request from {self.client_address}")

                #     self.send_response(200)
                #     self.end_headers()
                #     self.wfile.write(b"HTTPS server is running")

            server_address = ("0.0.0.0", 4444)
            httpd = http.server.HTTPServer(server_address, MyHandler)

            context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")

            httpd.socket = context.wrap_socket(httpd.socket, server_side=True)

            print("Awaiting your OTP code...\n")
            httpd.serve_forever()


    # print(f"Welcome {username}! Your password is {password}")

main()