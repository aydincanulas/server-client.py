conn, addr = server.accept()

data = conn.recv(1024)
request = json.loads(data.decode())

if request["func"] == "carp":
    result = carp(request["a"], request["b"])

response = json.dumps({"result": result})
conn.send(response.encode())

conn.close()

----------------------------------------------------------------------------------


  GNU nano 7.2                                                                         client.py                                                                                   
import socket
import json
ip="10.17.31.27"
port=6000
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((ip,port))

request = {
    "func": "add",
    "a": 5,
    "b": 3
}

client.send(json.dumps(request).encode())

data = client.recv(1024)
response = json.loads(data.decode())

print("Sonuç:", response["result"])
client.close()
