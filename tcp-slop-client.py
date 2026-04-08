import socket
import threading

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

name = input("Your username ➠ ")

try:
    s.connect(('127.0.0.1', 9999))
except ConnectionRefusedError:
    print("Server is unreachable.")
    exit()


def sender():
    while True:
        msg = name + ": " + input("➠ ")
        if msg != name + ": leave":
            s.send(msg.encode())
        else:
            print("leaving...")
            s.send(b"lftZ!;")
            exit()


def receiver():
    while True:
        data = s.recv(1024)
        if not data:
            break
        print(data.decode())


threading.Thread(target=sender).start()
threading.Thread(target=receiver).start()
