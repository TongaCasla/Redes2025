const net = require('net');
const readline = require('readline');

const HOST = '127.0.0.1'; // IP del host servidor
const PORT = 3000;

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

const socket = net.createConnection({ host: HOST, port: PORT }, () => {
  console.log(`Conectado al servidor ${HOST}:${PORT}`);
});

socket.setEncoding('utf8');

// Mostrar mensajes del servidor
socket.on('data', (data) => {
  process.stdout.write(`[CHAT] ${data}`);
});

// Mandar mensajes
rl.on('line', (line) => {
  socket.write(line);
});

socket.on('end', () => {
  console.log("Desconectado del servidor.");
  process.exit(0);
});

socket.on('error', (err) => {
  console.error("Error de conexión:", err.message);
  process.exit(1);
});