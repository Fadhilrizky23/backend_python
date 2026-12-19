# Inheritance 
# kemampuan membuaat class baru berdasarkan class yg sudah ada 

# Class baru (Child / subclass ) mewarisi properties dan method dari class lama ( parent / super class ) dan bisa menambahkan atau mengubah functionality 

# Analogi Dunia nyata 
# Kendaraan ( parent ) -> Mobil, Motor, Pesawat ( Child ) 
# Karyawan ( parent) -> Manager, Developer, Designer ( Child ) 


# Class Parent 
print("===== CLASS PARENT =====")
class Kendaraan: 
    def __init__(self,merk,tahun):
        self.merk = merk 
        self.tahun = tahun
        
    def info(self):
        return f"Merek : {self.merk}, Tahun : {self.tahun}" 
    
    def starter(self):
        print(f"{self.info()} Dinyalakan ") 
        
        

# Class CHILD 
print("===== CLASS CHILD =====")


class Mobil(Kendaraan) : 
    def klakson(self):
        print(f"Mobil {self.info()} memiliki Klakson ")
        
        
civic = Mobil("Honda",2026)
civic.starter()
civic.klakson()  

print("------------------------")
class Motor(Kendaraan):
    def klakson(self):
        print(f"Motor {self.info()} Tidak Memiliki Klakson")
    
supra = Motor("Honda",1999) 
supra.starter()
supra.klakson()


# Super()
# Super digunakan untuk akses method dan Attribte dari parent class 
# biasanya sering di pake buat manggil __init__ di parent nya  
# Selama gak tabrakan sama yg di parent, gak perlu pake super() 

print("--------SUPER--------")
class MobilBaru(Kendaraan):
    def __init__(self, merk, tahun, jumlahRoda):
        super().__init__(merk, tahun)
        self.jumlahRoda = jumlahRoda 
        
    
    def klakson(self):
        print(f"Mobil Baru {self.info()} Punya Klakson dan ada {self.jumlahRoda} Roda")
    
    
nissangtr = MobilBaru("Nissan",1998,4)
nissangtr.klakson()

print("--------OVERIDING--------")

class MotorBaru(Kendaraan):
    def klakson(self):
        print(f"motor {self.info()} Tidak memiliki klakson") 
        
    def starter(self):
        # kalo mau pake method dr parent 
        # super().starter()
        print(f"motor {self.merk} dinyalakan secara otomatis")

cbr = MotorBaru("CBR",2017)
cbr.klakson()
cbr.starter() #dia ambil Starter yang di class motorBaru, bkn yg di Paretnt


# Multi level Inheritance
# Tidak ada batasn berapa kali turunann 
print("--------MULTI LEVEL INHERITANCE--------")

class Karyawan : 
    def __init__(self,nama,gaji):
        self.nama = nama
        self.gaji = gaji 
        
class KaryawanTetap(Karyawan):
    pass 

class Manager(KaryawanTetap):
    pass 

class VicePresident(Manager):
    pass 


# Multiple Inheritance 
# Di beberapa bahasa pemograman, class tidak bisa melakukan pewarisan lebih dr 1 class
# Di Python bisa 
# Pewarisan lebih dr 1 class bisa berbahaya. bisa kena Diamond problem 
# kalo gak perlu perlu bgt, jangan bikin pewarisan dari 2 class 

class BisaBerenang :
    def berenang(self):
        print("Bisa Berenang")
        
class BisaBerlari :
    def berlari(self):
        print("Bisa Berlari") 

class Altet(BisaBerenang,BisaBerlari) : 
    def __init__(self,nama):
        self.nama = nama 
        

fadil = Altet("Fadhil")
fadil.berenang()
fadil.berlari()


# DIAMOND PROBLEM 
# Class A punya Method - Parent 
# Class B Child dari A,  Overide Method A
# Class C Child dari A, Overide Method A
# Class D Child dari B dan C 

print("--------DIAMOND PROBLEM--------")

class A : 
    def method(self):
        return "Method From A" 
    
class B(A) : 
    def method(self):
        return "Method From B" 

class C(A) : 
    def method(self):
        return "Method From C" 
    
class D(C,B) : 
    pass 


d = D()
print(d.method()) #Dia akan Return yang Duluan jadi Parent nya, Misal D ( C, B ) Dia return Nya C. ini namanya MRO Method Riding Overide 


# TYPE CHECKING 
# isinstance(value,type) - cek type object 
# Akan true kalo Class nya adalah type tsb atau sub class nya 
# kalo enggak, False 

print("--------TYPE CHECKING--------")
eko = Karyawan("EKO",1000000)
tono = KaryawanTetap("TONO",1000000)
budi = Manager("BUDI",1000000)
joko = VicePresident("JOKO",1000000) 

print(isinstance(eko,Karyawan))
print(isinstance(tono,Karyawan))
print(isinstance(budi,Karyawan))
print(isinstance(joko,Karyawan))

# BEST PRACTICE INHERITANCE 
# 1. Selalu Panggil super().__init__() dalam child Constructer 
# 2. Hanya Overide Method yg butuh Behavior yg berbeda, kalo enggak gak usah 
# 3. Gunakan isintance untuk type checking 
# 4. Level Inheritance jangan terlalu dalam ( max 3 - 4 turunan )
# 5. Jangan overide tanpa alasan yang jelas 
# 6. Jangan buat Hirarki yang Terlalu Kompleks 
# 7. Jangan Multiple Inheritance kalo gak perlu bgt, kcuali itu 1 1 nya solusii 
