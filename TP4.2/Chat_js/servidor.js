const net = require('net');
const readline = require('readline');

const PORT = 3000;
const clients = new Map();


const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

// Mensajes del servidor a los clientes
rl.on('line', (line) => {
  const msg = `[Servidor]: ${line}`;
  console.log(msg);
  broadcast(msg);
});

const server = net.createServer((socket) => {
  socket.setEncoding('utf8');
  socket.write("Bienvenido al chat!\nIngresa tu nombre de usuario: ");

  let username = null;

  socket.on('data', (data) => {
    const msg = data.trim();

    // Primer mensaje: nombre de usuario
    if (!username) {
      username = msg || "Anonimo-" + Math.floor(Math.random() * 1000);
      clients.set(socket, username);
      broadcast(`🔔 ${username} se ha unido al chat.`, socket);
      socket.write(`¡Hola ${username}! Escribí /listar para ver usuarios, /quitar para salir.\n`);
      return;
    }

    // Comandos
    if (msg === '/listar') {
      const lista = Array.from(clients.values()).join(', ');
      socket.write(`Usuarios conectados: ${lista}\n`);
      return;
    }
    if (msg === '/quitar') {
      socket.end("Te has desconectado.\n");
      return;
    }

    // Mensaje normal
    broadcast(`${username}: ${msg}`, socket);
  });

  socket.on('end', () => {
    if (username) {
      broadcast(`❌ ${username} se ha desconectado.`, socket);
      clients.delete(socket);
    }
  });

  socket.on('error', (err) => {
    console.error("Error en cliente:", err.message);
  });
});

function broadcast(message, exclude = null) {
  for (let [client, name] of clients.entries()) {
    if (client !== exclude) {
      client.write(message + '\n');
    }
  }
  // Se muestra en la consola
  if (exclude !== null) {
    console.log(message);
  }
}

server.listen(PORT, () => {
  console.log(`Servidor de chat escuchando en puerto ${PORT}`);
});