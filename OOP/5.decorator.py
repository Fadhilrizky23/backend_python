# Decorator 

# Decorator cara untuk "membungkus" atau memodifikasi behavior dari function atau method  
# kalo method yang ada self atau other nya itu instance method. 
# gak perlu bikin object dr class nya dulu kalo pake statik method  


# STATICMETHOD 
print("===== STATIC METHOD =====") 
class Calculator : 
    
    @staticmethod 
    def tambah(a,b):
        return a+b 
    
    
result = Calculator.tambah(10,30)
print(result) 





# CLASSMETHOD 
# Method yang berkerja pada class itu sendiri 
# Self itu mengacu ke object, kalau cls mengacu ke class nya   

class Employee : 
    
    company = "Pt. Iot Kreasi Indonesia" 
    
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary 
        
    def show_employee(self):
        print(self.name)
        print(self.salary)
        
    @classmethod
    def show_company(cls):
        print(cls.company) 

    @staticmethod
    def calculate_bonus(salary):
        return (salary * 0.30) + salary 


employee1 = Employee("Fadhil",5000000)
employee1.show_employee()
Employee.show_company()
print(employee1.calculate_bonus(5000000)) 


class BankAccount : 
    
    status = True 
    
    def __init__(self,noAcc, amount):
        self.noAcc = noAcc
        self.amount = amount 
    
    @classmethod 
    def set_status(cls,noAcc,amount):
        result = cls(noAcc,amount) 
        result.status = False
        return result  


akun1 = BankAccount(1,1_000_000_000)
akun2 = BankAccount.set_status(2,4_000_000_000)

print(f"Bank Account {akun1.noAcc} has balance {akun1.amount} and status of rekening {akun1.status}")
print(f"Bank Account {akun2.noAcc} has balance {akun2.amount} and status of rekening {akun2.status}")

        
# kapan di pake masing masing ? 
# Instance method = ketika butuh akses ke instance ( object) data 
# Class method = Untuk factory method ( case dia atas dia bikin instance dr class BankAccount)
# Static Method = untuk utilty function yang gak berhubungan sama class itu sendiri  


# Property Method untuk kontrol Akses 
# GETTER dan SETTER 
# Biasa attributenya di tandain dengan _ buat ngasih tau kalo ini gak boleh di akses langsung 
print("======= GETER SETER =======") 

class Category : 
    _name = "" 
    
    def set_name(self, name) : 
        if name == "" :  
            raise ValueError("Nama Tidak boleh kosong !!!")
        self._name = name  

    def get_name(self):
        return self._name 
    
kategori1 = Category()
kategori1.set_name("Laptop")
hasil = kategori1.get_name() 
print(hasil) 


class AccountBank : 
    def __init__(self,owner,balance):
        self.owner = owner 
        self.balance = balance 
        
    def set_saldo(self,new_balance):
        if new_balance < 0 : 
            raise ValueError ( "Saldo tidak boleh minus !! ")
        else : 
            self.balance = new_balance  
            
    def get_saldo(self):
        return self.balance 
        
akunUtama = AccountBank("Zephy",4_000_000_000)
# akunUtama.set_saldo(-1111)
print(akunUtama.get_saldo()) 



print("======== Propert GETTER SETTER =========")
# @property buat kita nandain kalo function itu bisa di pake kayak Attribute  
class KategoriBarang : 
    _nama = "" 
    
    # se olah olah ini jadi get 
    @property
    def name(self): 
        return self._nama

    @name.setter
    def name (self,jenis):
        if jenis == "" : 
            raise ValueError("Jenis tidak bisa Kosong")
        self._nama = jenis 
    
barang1 = KategoriBarang()

# Karen udah pake Get set dia jadinya bkn kayak akses Attribute 
barang1.name = "laptop" 
print(barang1.name)


# MINTA SOAL GETTER SETTER ke CHAT GPT 
    
    



