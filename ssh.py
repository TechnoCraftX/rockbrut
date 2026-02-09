import paramiko

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

def brain(c,u,Port,p):
    a =c

    b = u
    
  
  
    try:
        client.connect(
            hostname=a,
            port=Port,
            username=b,
            password=p,
            look_for_keys=False,
            allow_agent=False,
        )
        return 1
    except paramiko.ssh_exception.AuthenticationException:
        return 100 #password wrong
    except paramiko.ssh_exception.NoValidConnectionsError:
        return 0   #server stop
    finally:
        client.close()

