# kullanici.py 
class Kullanici: 
 def __init__(self, ad, parola): 
   self.ad = ad 
   self.__parola = parola
def giris_yap(self, parola): 
 return parola == self.__parola


def parola_degistir(self, eski, yeni): 
   if self.giris_yap(eski): 
     self.__parola = yeni 
     return True 
   return False  

def parola_guclu_mu(self): 
  return len(self.__parola) >= 8