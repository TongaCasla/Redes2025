import socket
import threading

HOST = "127.0.0.1" #IP del host   192.168.1.5---127.0.0.1
PORT = 3000
clientes = []

def manejar_cliente(conn, addr):
    print(f"[+] Nueva conexión desde {addr}")
    conn.sendall(b"Bienvenido al chat!\nIngresa tu nombre de usuario: ")

    username = conn.recv(1024).decode().strip() or f"Anonimo-{addr[1]}"
    broadcast(f"🔔 {username} se ha unido al chat.", conn)

    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            msg = data.decode().strip()

            if msg == "/listar":
                usuarios = [c[1] for c in clientes]
                conn.sendall(f"Usuarios conectados: {', '.join(usuarios)}\n".encode())
                continue

            if msg == "/quitar":
                conn.sendall(b"Te has desconectado.\n")
                break

            broadcast(f"{username}: {msg}", conn)

    except Exception as e:
        print(f"[!] Error con {addr}: {e}")

    finally:
        conn.close()
        clientes.remove((conn, username))
        broadcast(f"❌ {username} se ha desconectado.", None)
        print(f"[-] {username} desconectado.")


def broadcast(message, sender_conn):
    for conn, _ in clientes:
        if conn != sender_conn:
            try:
                conn.sendall((message + "\n").encode())
            except:
                pass
    print(message)


def servidor():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"Servidor escuchando en {HOST}:{PORT}")

    # Mandar mensajes desde el servidor
    def admin_input():
        while True:
            msg = input()
            broadcast(f"[Servidor]: {msg}", None)

    threading.Thread(target=admin_input, daemon=True).start()

    while True:
        conn, addr = server.accept()
        username_placeholder = f"Anonimo-{addr[1]}"
        clientes.append((conn, username_placeholder))
        hilo = threading.Thread(target=manejar_cliente, args=(conn, addr))
        hilo.start()


if __name__ == "__main__":
    servidor()
