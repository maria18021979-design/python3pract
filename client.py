import socket
import threading

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('127.0.0.1', 5002))

work = True

def receive_messages():
    global work
    try:
        while work:
            data = client_socket.recv(1024)
            if not data:
                print("Сервер отключился.")
                break
            print(data.decode("utf-16"))
    except:
        print("Соединение с сервером потеряно.")
    finally:
        work = False
        client_socket.close()

def send_messages():
    global work
    try:
        while work:
            message = input()
            if message.lower() == "exit":
                work = False
                client_socket.close()
                break
            client_socket.send(message.encode("utf-16"))
    except:
        work = False

thr1 = threading.Thread(target=receive_messages, daemon=True)
thr2 = threading.Thread(target=send_messages, daemon=True)

thr1.start()
thr2.start()

thr1.join()
thr2.join()