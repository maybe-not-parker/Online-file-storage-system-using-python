import socket
import json
import os
import datetime
#initialise server
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("0.0.0.0", 13000))
server.listen(1)

#sets up the connection to allow the sever and client ot talk to each other
conn, addr = server.accept()

#sends the welcome message to the client
userMessage = "Welcome to our system.\nEnter your username: "
conn.sendall(userMessage.encode())

#obtains the username the user inputed in the client
username = conn.recv(1024).decode()
#terminates script if the username is incorrect
if username != "user1":
       conn.sendall("Incorrect username. Connection Terminated.".encode())
       conn.close()
       server.close()
       quit()
#sends the all clear if you entered the correct username
else:
       conn.sendall("All clear!".encode())
       
#while loop to continuously loop through the operations
connection = True
while connection:
       #sends the menu message to the client
       menuMessage = "\n\nPlease select the operation:\n1) View uploaded files' information\n2) Upload a file \n3) Terminate the connection\nChoice: "
       conn.sendall(menuMessage.encode())
       
       #receives the menu option the user selected and the switch case performs the choice the user made
       menuResponse = int(conn.recv(1024).decode())
       match menuResponse:
              case 1:
                     #reads the database.json file and prints out the formatted contents
                     with open('Database.json', 'r') as file:
                            data = json.load(file)
                            lines = [f"\n{'Name':<20}{'Size (Bytes)':<12}{'Upload Date and time'}"]
                            #formattedText = "Name\t\t\tSize (Bytes)\t\t\tUpload Date and time\n"
                            for filename, metadata in data.items():
                                   size = metadata["size"]
                                   time = metadata["time"]
                                   #formattedText += f"{filename.lower()}\t\t\t{size}\t\t\t\t{time}\n"                     
                                   lines.append(f"{filename.lower():<20}{size:<12}{time}")
                            formattedText = "\n".join(lines)
                     conn.sendall(formattedText.encode())
                            
                            
              case 2:
                     
                     uploadMessage = "Please provide the file name: "
                     conn.sendall(uploadMessage.encode())
                     fileSize = conn.recv(1024).decode()
                     splitFileSize = fileSize.splitlines()
                     sizeConfirmation = f"OK {splitFileSize[1]}"
                     conn.sendall(sizeConfirmation.encode())
                     #obtaining all the that was sent from the client and write it into a new file in the server
                     with open(splitFileSize[0], "wb") as file:
                            bytesReceived = 0
                            while bytesReceived < int(splitFileSize[1]):
                                   data = conn.recv(1024)
                                   if not data:
                                          break
                                   file.write(data)
                                   bytesReceived += len(data)
                     
                     #reads the data from the database.json file then attaches the new file you added then writes the updated version in the database
                     with open('Database.json', 'r') as file:
                            data = json.load(file)              
                     data[splitFileSize[0]] = {"size" : splitFileSize[1], "time" : datetime.datetime.now().isoformat(sep=' ')}
                     with open('Database.json', 'w') as file:
                            json.dump(data, file, indent = 4)
              case 3:
                     #terminates connection
                     conn.close()
                     server.close()
                     connection = False
