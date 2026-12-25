# SOAL Claude 
# 1 

print("======= SOAL 1 ========")

class Sensor : 
    def info(self):
        return "Sensor Umum"
    def cetak(self):
        print(self.info())
        
class Suhu(Sensor):
    def info(self):
        return "sensor suhu"
    
class Arus(Sensor):
    pass 


for s in [Suhu(),Arus()] : 
    s.cetak()
    
# DUCK TYPING 
print("======= SOAL 2 ========")

class EmailAlert : 
    def kirim(self,pesan):
       print(f"Email : {pesan}")
    
class TelegramAlert : 
    def kirim(self,pesan):
        print(f"Telegram : {pesan}")
    
    

def broadcaster(daftar_alert,pesan):
    for a in daftar_alert : 
        a.kirim(pesan)

broadcaster([EmailAlert(), TelegramAlert()], "TEST123")


# 3 
print("======= SOAL 3 ========")
from abc import ABC, abstractmethod 

class Perangkat(ABC):
    def __init__(self,nama):
        self.nama = nama 
    
    @abstractmethod
    def baca_data(self):
        pass 
    
    def laporan(self,satuan):
        print(f"{self.nama}: {self.baca_data()} {satuan}")
    

class MeterTegangan(Perangkat):
    def baca_data(self):
        return 15
    
class MeterArus(Perangkat):
    def baca_data(self):
        return 12
    
class PowerMeter(Perangkat):
    def __init__(self, nama, meter_v, meter_i, cos_phi = 0.8):
        super().__init__(nama)
        self.meter_v = meter_v
        self.meter_i = meter_i
        self.cos_phi = cos_phi 
    
    def baca_data(self):
        return self.meter_v.baca_data() * self.meter_i.baca_data() * self.cos_phi
        

v = MeterTegangan("Volt")
i = MeterArus("Arus")

device = [v,i,PowerMeter("Daya",v,i)] 
satuan = ["V","A","W"]

for d,s in zip(device,satuan) : 
    d.laporan(s)



print("======= SOAL 4 ========")

class Energi : 
    def __init__(self,kwh):
        self.kwh = kwh  
        
    def __add__(self, other):
        return Energi(self.kwh +  other.kwh) 
    
    def __str__(self):
        return f"Total : {self.kwh} kWh"

energi1 = Energi(10)
energi2 = Energi(5)
energi3 = Energi(2)

total = energi1 + energi2 + energi3 
print(total)
    
