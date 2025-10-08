import socket
import threading

HOST = "192.168.1.5"
PORT = 3000
clientes = {} 

def servidor():
    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server.bind((HOST, PORT))
    print(f"Servidor UDP escuchando en {HOST}:{PORT}")

    def recibir():
        while True:
            data, addr = server.recvfrom(1024)
            msg = data.decode().strip()

            if addr not in clientes:
                # Primer mensaje: nombre de usuario
                username = msg or f"Anonimo-{addr[1]}"
                clientes[addr] = username
                broadcast(f"🔔 {username} se ha unido al chat.", addr, server)
                server.sendto(b"Conectado! Usa /listar o /quitar\n", addr)
                continue

            username = clientes[addr]

            if msg == "/listar":
                usuarios = ", ".join(clientes.values())
                server.sendto(f"Usuarios conectados: {usuarios}\n".encode(), addr)
                continue

            if msg == "/quitar":
                broadcast(f"❌ {username} se ha desconectado.", addr, server)
                del clientes[addr]
                continue

            broadcast(f"{username}: {msg}", addr, server)

    threading.Thread(target=recibir, daemon=True).start()

    # Permitir mensajes desde consola del servidor
    while True:
        msg = input()
        broadcast(f"[Servidor]: {msg}", None, server)


def broadcast(message, exclude_addr, server):
    for addr in clientes.keys():
        if addr != exclude_addr:
            server.sendto((message + "\n").encode(), addr)
    print(message)


if __name__ == "__main__":
    servidor()
