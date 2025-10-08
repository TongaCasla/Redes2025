import socket

def cliente():
    host = input("IP del servidor: ").strip()
    puerto = input("Puerto: ").strip()
    puerto = int(puerto)

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((host, puerto))

    print(s.recv(1024).decode())

    try:
        while True:
            cmd = input("Comando (cpu, ram, disk, filesystem, loadavg, particiones, so, red, procesos, /salir): ")
            s.sendall(cmd.encode())
            if cmd == "/salir":
                break
            data = s.recv(8192)  
            print(data.decode())
    finally:
        s.close()

if __name__ == "__main__":
    cliente()
