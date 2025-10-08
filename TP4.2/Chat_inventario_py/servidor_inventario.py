import socket
import threading
import platform
import psutil   
import os

HOST = "192.168.1.5" #IP del host 
PORT = 4000

def obtener_info(comando):
    """Devuelve información del sistema según el comando solicitado"""
    try:
        if comando == "cpu":
            return f"Procesador: {platform.processor()}\n"
        elif comando == "ram":
            mem = psutil.virtual_memory()
            return f"RAM total: {mem.total/1e9:.2f} GB, Usada: {mem.used/1e9:.2f} GB\n"
        elif comando == "disk":
            uso = psutil.disk_usage("/")
            return f"Disco /: {uso.total/1e9:.2f} GB total, {uso.used/1e9:.2f} GB usado\n"
        elif comando == "filesystem":
            fs = [f"{p.device} {p.mountpoint} {p.fstype}" for p in psutil.disk_partitions()]
            return "\n".join(fs) + "\n"
        elif comando == "loadavg":
            return "Load Average: " + ", ".join(map(str, os.getloadavg())) + "\n"
        elif comando == "particiones":
            parts = psutil.disk_partitions()
            return "\n".join([str(p) for p in parts]) + "\n"
        elif comando == "so":
            return f"Sistema operativo: {platform.system()} {platform.release()} ({platform.version()})\n"
        elif comando == "red":
            ifaces = psutil.net_if_addrs()
            salida = []
            for iface, addrs in ifaces.items():
                for addr in addrs:
                    salida.append(f"{iface}: {addr.address}")
            return "\n".join(salida) + "\n"
        elif comando == "procesos":
            procs = [p.info for p in psutil.process_iter(['pid', 'name'])]
            return "\n".join([f"{p['pid']} - {p['name']}" for p in procs[:20]]) + "\n" 
        else:
            return "Comando no reconocido\n"
    except Exception as e:
        return f"Error obteniendo info: {e}\n"


def manejar_cliente(conn, addr):
    print(f"[+] Cliente conectado desde {addr}")
    conn.sendall(b"Servidor de inventario listo.\n")
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            comando = data.decode().strip().lower()
            if comando == "/salir":
                conn.sendall(b"Desconectado\n")
                break
            respuesta = obtener_info(comando)
            conn.sendall(respuesta.encode())
    finally:
        conn.close()
        print(f"[-] Cliente {addr} desconectado.")


def servidor():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((HOST, PORT))
    s.listen()
    print(f"Servidor escuchando en {HOST}:{PORT}")
    while True:
        conn, addr = s.accept()
        threading.Thread(target=manejar_cliente, args=(conn, addr)).start()


if __name__ == "__main__":
    servidor()
