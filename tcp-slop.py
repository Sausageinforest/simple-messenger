import socket
import os
import threading
os.system("cls")
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.bind(('0.0.0.0', 9999))
s.listen(5)
conn, addr = s.accept()

name = input("Your username ➠ ")

def reciever():
    while True:
        data = conn.recv(1024)
        if not data:
            break
        if data.decode() != 'lftZ!;':
            print(data.decode())
        else:
            print("session is done.")
            break

def sender():
    while True:
        msg = name + ": " + input("➠ ")
        if msg != name + ": leave":
            conn.send(msg.encode())
        else:
            print("leaving...")
            s.send(b"lftZ!;")
            exit()


threading.Thread(target=sender).start()
threading.Thread(target=reciever).start()