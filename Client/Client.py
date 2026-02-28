import socket
import os
import sys
#initialise client
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 13000))

#receives the request for name the asks user to input name then sends that data to the server to process
userMessage = client.recv(1024).decode()
print(userMessage, end="")
username = input()
client.sendall(username.encode())

#determines if the user inputed the wrong username (aborts the script if true)
abortMessage = client.recv(4096).decode()
if abortMessage == "Incorrect username. Connection Terminated.":
       print(abortMessage)
       client.close()
       sys.exit()

#while loop to continuously loop through the operations
connection = True
while connection:
       #operation menu to be received and printed
       userMenu = client.recv(1024).decode()
       print(userMenu, end="")
       acceptedResponse = ["1","2","3"]
       menuResponse = input()
       #error checking to make sure the user inputed 1 2 or 3
       while menuResponse not in acceptedResponse:
              menuResponse = input("Please enter a valid input:")
       client.sendall(menuResponse.encode())
       
       #converted the string type response to int to perform a switch case to determine what action to do
       match int(menuResponse):
              #receives action to and decodes the database.json file and prints it to the user
              case 1:
                     data = client.recv(1024).decode()
                     print(data)
                     
              case 2:
                     uploadMessage = client.recv(1024).decode()
                     while True:
                            filename = input(uploadMessage)
                            
                            if not os.path.exists(filename):
                                   print("Error: file does not exist.")
                                   continue
                            try:
                                   size = os.path.getsize(filename)
                                   break
                            except:
                                   continue
                     nameSize = f"{filename}\n{size}"
                     client.sendall(nameSize.encode())
                     sizeConfirmation = client.recv(1024).decode()
                     print(sizeConfirmation)
                     #reads all the data in the file and then sends it to the server
                     with open(filename, "rb") as file:
                            while True:
                                   data = file.read(1024)
                                   if not data:
                                          break
                                   client.sendall(data)
                     #confirmation message
                     print("Upload process completed")
              #terminates client
              case 3:
                     print("Connection terminated.")
                     client.close()
                     connection = False