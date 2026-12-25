# Banyak Bentuk 
# Kemampuan Object Berbeda untuk merespon Method yang sama 

# Remote Control Universal ( tombol Play)
# TV = mulai tv
# DVD Player = Mutar disk 
# PS5 = Mulai Game nya 

# Methodnya sama, behavior berbeda tergantung Object nya 

print("========== POLYMORPHSIM =========")


class Hewan : 
    def __init__(self, nama):
        self.nama = nama 
    
    def suara(self):
        return f"{self.nama} Hewan Bersuara" 
    

class Anjing(Hewan):
    def suara(self): #override Method 
        return f"{self.nama} Guk Guk"

class Kucing(Hewan):
    def suara(self):
        return f"{self.nama} Meong"

class Sapi(Hewan):
    def suara(self):
        return f"{self.nama} Mooo" 
    
# Polymorphism in action 
list_hewan = [Anjing("Buddy"),Kucing("Whisker"),Sapi("Bessie")]

for x in list_hewan : 
    print(x.suara())
    
    
# DUCK TYPING
print("========== DUCK TYPING =========")

class Mobil:
    
    def __repr__(self):
        return "ini Mobil"
    
    def start(self):
        print("Mobil Berjalan")

class Motor:
    
    def __repr__(self):
            return "ini Motor"
    
    def start(self):
        print("Motor Berjalan")

class Perahu:
    
    def __repr__(self):
            return "ini Perahu"
    
    def start(self):
        print("Perahu Berjalan") 
        
        
# Python gak perduli dia apa, asal ada method start nya dia kendaraan 

def operasikan_kendaraan(kendaraan):
    kendaraan.start()

list_kendaraan = [
    Mobil(), #Objek dibuat disini 
    Motor(), #Objek dibuat disini 
    Perahu() #Objek dibuat disini 
] 

print(list_kendaraan)

for a in list_kendaraan : 
    operasikan_kendaraan(a) 
    
    
# Operator Overloading 
# Menggunakan Magic Method 

print("======== MAGIC METHOD ========")

class Apple : 
    def __init__(self,jumlah):
        self.jumlah = jumlah    
    
    def __add__(self, other):
        return Apple(self.jumlah + other.jumlah) 
    
    def __str__(self):
        return f"Jumlah Apple :{self.jumlah}" 
    

Apple1 = Apple(10)
Apple2 = Apple(5)
Apple3 = Apple1 + Apple2 
print(Apple3) 


# Abstract Base Class ( ABC ) 
# Subclass di paksa implementasi Method yang ada di parent nya, jadi di parent nya gak ada implementasinya 
# untuk nandai kita pake @abstractmethod di decorator nya 
from abc import ABC,abstractmethod 
import math

print("======== ABSTRACT BASE CLASS  ========")


class Shape(ABC) : 
    
    @abstractmethod #tidak ada implementasi dari method area 
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self,length,width):
        self.length = length
        self.width = width 

    def area(self):
        return self.width * self.length 


class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius 
    
    def area(self):
        return math.pi * self.radius ** 2 
        

shape = [
    Rectangle(5,2), #Objek dibuat disini 
    Circle(2) #Objek dibuat disini 
        ] 

for i in shape : 
    print(f"Area is {i.area()}") 
    

# Kapan di pake nya  ? 
# Multiple class dengan interface yang sama tapi behavior berbeda 

# Sistem pembayaran ( CC, Transfer, Ewallet )
# Format File ( PDF, WORD, EXCEL )
# Jembatan ke sistem basis data 
# Notifikasi ( Email, sms, wa , push notif )
