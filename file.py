import os 
import re
def find(a):
    b=0
    if os.path.exists(a):
        c=re.compile(r".*\.txt$",re.IGNORECASE)
        if c.search(a):
           
            if os.path.getsize(a)==0:
                b=4  #empty
                return b
            else:
                b=1 #good
                return b


            
        
        else:
            b=5 #not txt
            return b

        
    else:
        b=0 #not exists
        return  b
    
