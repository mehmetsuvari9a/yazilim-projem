# kullanici.py 
class Kullanici: 
 def __init__(self, ad, parola): 
   self.ad = ad 
   self.__parola = parola
def giris_yap(self, parola): 
 return parola == self.__parola