# ENCAPSLATION 

# Access Modifier 
# 1. Public = bisa di akses langsung 
# 2. Protected = _name = untuk penggunaan internal / turunan 
# 3. Private = __name = menggunakan name magling untuk membatasi akses langsung 


class BankAccount : 
    __no = ""
    __balance = 0
    
    def __init__(self,no):
        self.__no = no  
    
    @property
    def balance(self):
        return self.__balance
    
    @property #kalo pake ini, kita pas manggil kayak attribute biasa tapi dengan control method
    def no(self):
        return self.__no
    
    def top_up(self,amount):
        self.__balance += amount 
    
    def cashout(self,amount):
        if amount > self.__balance : 
            raise ValueError("insufficient Balance")
        self.__balance -= amount
            
            
bankBCA = BankAccount("BANK-001")
bankBCA.top_up(1_000_000)
print(bankBCA.balance) #kalo make property dia kayak manggil variabel. kalo enggak pake ()
bankBCA.cashout(500_000)
print(bankBCA.balance)
print(bankBCA.no)
# print(bankBCA.__balance) #gak bisa di akses dia Error 



