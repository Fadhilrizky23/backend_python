# SOAL 1 
print("===== SOAL 1 =====")
class KategoriBarang : 
    _nama = "" 
    
    @property
    def nama(self):
        return self._nama 
    
    @nama.setter
    def nama(self,jenis_barang):
        if jenis_barang == "" :
            raise ValueError("Jenis tidak boleh kosong") 
        self._nama = jenis_barang
        
    
barang1 = KategoriBarang()
barang1.nama = "laptop"
print(barang1.nama) 


# SOAL2 
print("===== SOAL 2 ======")

class BankAccount : 
    _owner = ""
    _balance = 0
    _pin = ""
    
    def __init__(self,owner,balance,pin):
        self._owner = owner
        self._balance = balance        
        self._pin = pin 
    
    # Owner
    @property
    def owner(self):
        return self.set_owner
    
    @owner.setter 
    def owner(self,new_owner):
        if new_owner == "" :
            raise ValueError("Owner tidak boleh kosong")
        self.owner = new_owner
        
        
    # Balance 
    