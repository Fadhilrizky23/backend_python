# SOAL Antigravity 

print("======== SOAL 1 =========")

class Wallet : 
    
    def __init__(self,__owner,__balance):
        self.owner = __owner
        self.balance = __balance
        
    def top_up(self,amount):
        if amount > 0 : 
            self.balance += amount 
        else : 
            raise ValueError("Saldo yang di tambahkan tidak bisa 0 atau minus ")

    def withdraw(self,amount):
        if amount > 0 and amount <= self.balance : 
            self.balance -= amount 
        else : 
            raise ValueError("Saldo tidak mencukupi") 

# # TestParent 
dompet = Wallet("Fadhil",1_000_000)
# dompet.top_up(3_000_000)
# print(dompet.balance)
# dompet.withdraw(2_500_000)
# print(dompet.balance)

class SavingWallets(Wallet):
    def __init__(self, owner, balance, minimum_balance = 50000,):
        super().__init__(owner, balance)
        self.minimum_balance = minimum_balance

    
    def withdraw(self, amount):
        
        saldo_sisa = 0 
        
        
        if amount > self.balance : 
            raise ValueError("Saldo Tidak Cukup")
        
        if amount <= self.balance : 
            saldo_sisa = self.balance - amount
            
        if saldo_sisa < self.minimum_balance : 
            raise ValueError("Saldo kurang dari saldo minimum")
        else : 
            super().withdraw(amount)
            print(f"Sisa Saldo yang kamu miliki {saldo_sisa}")
            
        
    
# Test Child1 
test = SavingWallets("Sekar", 100_000)
# test.withdraw(40_000)   # sukses, saldo sekarang 60_000
# test.withdraw(999_999)  # Test A: lebih besar dari saldo! 
# test.withdraw(50_000)   # Test B: sisa pas 50_000
# test.withdraw(-10_000)  # Test C: amount minus
# test.withdraw(90_000) 
# test.withdraw(200_000) 


class MerchantWallet(Wallet) : 
    def __init__(self, owner, balance, fee_withdraw = 2500 ):
        super().__init__(owner, balance)
        self.fee_withdraw = fee_withdraw 
        
        
    def info(self):
        print(f"Akun dengan kepemilikan {self.owner} sisa saldo : {self.balance}")
        
    def withdraw(self, amount):
        
        saldo_terpotong = 0 
        
        if amount <= 0 : 
            raise ValueError("Amount tidak boleh minus atau 0 ")
        else : 
            saldo_terpotong = amount + self.fee_withdraw 
            super().withdraw(saldo_terpotong)
            return self.info()

test2 = MerchantWallet("Kar",10_000)
# test2.withdraw(7000) # 10.500 - Error 
# test2.withdraw(5500) # 10.000 - Berhasil 
# test2.withdraw(-1_000) # 0 - Error












            
        






    
