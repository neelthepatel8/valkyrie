const socket = new WebSocket("ws://localhost:8080");

socket.addEventListener("open", (event) => {
  socket.send(JSON.stringify({ message: "Hello server!", event }));
});
