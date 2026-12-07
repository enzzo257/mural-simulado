import socket 
recados = []

endereco = "192.168.49.47"
porta = "5050"
nome = "enzzo"

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((endereco, int(porta)))
client.sendall(nome.encode("utf-8"))

    