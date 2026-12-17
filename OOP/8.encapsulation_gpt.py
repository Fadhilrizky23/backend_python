# SOAL 1 

class BankAccount : 
    
    def __init__(self,no,owner,balance = 0 ,isActive = True ):
        self.__no = no 
        self.__owner = owner
        self.__balance = balance
        self.__is_active = isActive
    
    
    @property 
    def no(self):
        return self.__no  
    
    @property
    def owner(self):
        return self.__owner 
    
    @property
    def balance(self):
        return self.__balance 
    
    @property
    def isActive(self):
        return self.__is_active 
    
    def __check_active(self):
        if self.__is_active == True : 
            pass 
        else :
            raise ValueError("Akun tidak Aktif")
    

    def top_up(self,tpAmount):
        
        self.__check_active()
        
        if tpAmount > 0 : 
            self.__balance += tpAmount 
        else : 
            raise ValueError("Akun Tidak Aktif / Balance kurang dari 0")

    def cashout(self,amount):
        
        self.__check_active()
        
        if self.__balance >= amount and amount > 0 : 
            self.__balance -= amount 
        else : 
            raise ValueError("Akun Tidak Aktif / Balance kurang dari 0") 
        
    def deactivate(self) : 
        self.__is_active = False 
    
    def show_detail(self): 
        print(f"Account Number : {self.__no} \n Owner : {self.__owner} \n Balance : {self.__balance} \n Status : {self.__is_active}") 
        
        
    

account = BankAccount("001", "Fadhil", 1000000) 
account.top_up(500000)
account.cashout(200000) 
account.show_detail()
