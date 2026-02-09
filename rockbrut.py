
import file
import web 
import ssh
import sys
e=sys.argv[1].lower()
def website():
    f=input("File name:")
    b=file.find(f)
#print(b)
    if b==1:
        w=input("website name:")
        w2=w.rstrip("/")
        a=web.test(w2,f)
        for i in a:
            print(i)
    elif b==0:
        print("File not found")   
    elif b==5:
        print("File is not .txt formet ")    
    elif b==4:
        print("File is empty")  
def port():
      while True:
        Po = input("Enter port number or hit enter to default 22:").strip()
        if Po == "":
            Port = 22
            return Port
            break
        
        else:
            if Po.isdigit():
                return int(Po)
                break
            
            else:
                 print("Invalid port number! Please enter a valid integer.")


                 continue
            
 
   
      
                
            
                     
def sshforce():
   p=port()
   
   ip=input("Enter ip:-").strip()
   usear=input("Enter usear name:-")
   f=input("Enter filename:")
   b=file.find(f)
   if b==1:
       with open(f,'r') as o:
           read=o.read().splitlines()
       for i in read:
          d=ssh.brain(ip,usear,p,i)
          if d==1:
              print(f"Correct password,{usear}:{i}")
              break
          elif d==100:
              print(f"Wrong password,{usear}:{i}")
          elif d==0:
              print(f"ssh server is stop:{ip} ")  
              break  
   elif b==0:
        print("File not found")
   elif b==5:
        print("File is not .txt formet ")
   elif b==4:
        print("File is empty")


       
    

                   
           
       
           
           




if e=='w':
    website()
elif e=='ssh':
    sshforce()


    



