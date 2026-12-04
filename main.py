import socket
import csv
from datetime import datetime
target=input ("input the ip adderss")


try:
   start_port=int(input("input the first num:"))
   end_port=int(input("input the last num:"))
except ValueError:
 
 print("port must be number**")
 raise SystemExit




if not (1 <= start_port <= end_port <= 65535):



    
    print("Invalid port range: use 1-65535 and start must be <= end.")
    raise SystemExit
scan_time= datetime.now().strftime("%Y%m%d_%H%M%S")
log_file= open(f"netprobe_{scan_time}.csv","w",newline="" ,encoding="utf_8")
writer=csv.writer(log_file)
writer.writerow(["Time","Target","Port","protocol","Status","Banner","Error]"])
for port in range(start_port,end_port +1):
    Banner=""
    connection=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    connection.settimeout(3)

    result=connection.connect_ex((target,port))
    

    if result==0:
       Status="open"
       connection.sendall(b"GET / HTTP/1.0\r\n\r\n")
       
         
       try:
        response = connection.recv(1024)
       except socket.timeout:
         response = b""




       response_text = response.decode()
       for line in response_text.splitlines():
          if line.startswith("Server:"):
             Banner=line
             print(line)
       
       print(f"conect is sucssufal{port}")
    else:
       status = "connection_failed"
       print(f"un sucssufal{port},and the num{result}")
    writer.writerow([scan_time, target, port, "TCP", Status, Banner, result])
    log_file.close()
    connection.close()