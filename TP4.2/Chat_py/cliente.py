import socket
import threading

def recibir(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                print("Desconectado del servidor.")
                break
            print(data.decode(), end="")
        except:
            print("Error de conexión.")
            break

def cliente():
    
    host = input("Ingresa la IP del servidor: ").strip()
    puerto = input("Ingresa el puerto: ").strip()
    puerto = int(puerto) 

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((host, puerto))
        print(f"Conectado al servidor {host}:{puerto}")
    except Exception as e:
        print(f"No se pudo conectar: {e}")
        return

    # Hilo para escuchar mensajes
    hilo = threading.Thread(target=recibir, args=(sock,), daemon=True)
    hilo.start()

    try:
        while True:
            msg = input()
            sock.sendall(msg.encode())
            if msg == "/quitar":
                break
    except KeyboardInterrupt:
        sock.sendall(b"/quitar")
    finally:
        sock.close()

if __name__ == "__main__":
    cliente()