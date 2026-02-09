import requests
import urllib3
def test(w,fi):
   res=[]
   urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)#dis able ssl varify warings
   with open(fi, 'r') as f:   
    b=f.read().splitlines()
    for i in b:
      c=f"{w}/{i}"
      g=requests.get(c,allow_redirects=False,verify=False)  #some web site redricted for prevent attack  so this allow_redirects=False use for bypass
     


      if g.status_code!=404 and g.status_code !=500:
        res.append(i)
     

  
      #else:
        #print("AB")
      
    return res    



