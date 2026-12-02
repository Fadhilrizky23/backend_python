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

    
    def __init__(self,owner,balance,pin):
        self.owner = owner
        self.balance = balance        
        self.pin = pin 
        # self._pin = langsung menyimpan nilai 
        # Self.pin = pin (memanggil setter pin)
    
    # Owner
    @property
    def owner(self):
        return self._owner 
    
    @owner.setter 
    def owner(self,new_owner):
        if new_owner == "" :
            raise ValueError("Owner tidak boleh kosong")
        self._owner = new_owner
        
        
    # Balance 
    @property 
    def balance(self):
        return self._balance 
    
    @balance.setter
    def balance(self,new_balance):
        if new_balance < 0 : 
            raise ValueError("Balance tidak boleh minus")
        self._balance = new_balance 
    
    
    # Pin
    @property
    def pin(self):
        return self._pin 

    @pin.setter
    def pin(self,new_pin):
        if len(new_pin) != 6 or not new_pin.isdigit(): 
            raise ValueError("Pin harus 6 Digit")
        self._pin = new_pin 



akun1 = BankAccount("Budi", 1000000, "123456")
print(akun1.balance)
akun1.balance = 2000000
print(akun1.balance)
print(akun1.pin)


print("===== SOAL 3 ======")

class WaterMeter:
    def __init__(self,serial_number,volume,location):
        self.serial_number = serial_number
        self.volume = volume        
        self.location = location 
        
    # Serial Number
    @property 
    def serial_number(self):
        return self._serial_number 

    @serial_number.setter
    def serial_number(self,value):
        if value.strip() == "": 
            raise ValueError("Serial Number tidak boleh kosong")
        self._serial_number = value.upper() 
        
    
    # Location 
    @property
    def location(self):
        return self._location
    
    @location.setter
    def location(self,new_value):
        if len(new_value) < 3 : 
            raise ValueError("Location harus minimal 3 ")
        self._location = new_value.upper()
    
    
    # Volume 
    @property
    def volume(self):
        return self._volume 
    
    @volume.setter 
    def volume(self,value):
        if type(value) != int and type(value) != float : 
            raise TypeError("Volume harus angka") 
        
        if value < 0 : 
            raise ValueError("Volume tidak boleh lebih kecil dari 0") 
        
        self._volume = value


        
# Test 1: Serial number kosong
meter1 = WaterMeter("a", 100, "jakarta")
print(meter1.volume)
print(meter1.location)
print(meter1.serial_number)
meter2 = WaterMeter("WM-001", 15.75, "jakarta")
print(meter2.volume)
meter3 = WaterMeter("WM-001", 1000, "jakarta")
print(meter3.volume)


