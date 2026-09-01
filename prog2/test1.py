import copy

class person:
    def _init_(self):
        self.förnamn = ''
        self.efternam =''
        self.födesleår =''
        self.singel = True
    

class bankkonto:
    def __init__(self):
        self.kontohavare =''
        self.saldo = 0

k = bankkonto()
k.kontohavare = person()
k.kontohavare.förnamn = 'Brus'

