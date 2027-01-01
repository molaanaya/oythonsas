def epremiers (n):
    if n<=1:
        return False
    
    for i in range (2,n):
        if n%i ==0 :
            return False
    
    return True




    
   
# h = int (input("h"))
# print(epremiers (h))
def compter_premiers(limite):
    c = 0                     
    for n in range(2, limite + 1):    
        if epremiers(n):           
            c  += 1   
    return c 
# t = int (input("t"))
# print(compter_premiers(t))                 



