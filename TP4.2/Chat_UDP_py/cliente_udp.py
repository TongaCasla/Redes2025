import socket
import threading

def cliente():
    host = input("Ingresa la IP del servidor: ").strip()
    puerto = input("Ingresa el puerto: ").strip()
    puerto = int(puerto)

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    username = input("Ingresa tu nombre de usuario: ").strip() or "Anonimo"
    sock.sendto(username.encode(), (host, puerto))

    def recibir():
        while True:
            try:
                data, _ = sock.recvfrom(1024)
                print(data.decode(), end="")
            except:
                break

    threading.Thread(target=recibir, daemon=True).start()

    try:
        while True:
            msg = input()
            sock.sendto(msg.encode(), (host, puerto))
            if msg == "/quitar":
                break
    except KeyboardInterrupt:
        sock.sendto(b"/quitar", (host, puerto))
    finally:
        sock.close()

if __name__ == "__main__":
    cliente()
