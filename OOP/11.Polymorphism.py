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
    Mobil(),
    Motor(),
    Perahu()
] 

print(list_kendaraan)

for a in list_kendaraan : 
    operasikan_kendaraan(a)