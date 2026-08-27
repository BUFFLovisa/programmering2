class Person:
    def __init__(self):
        self.förnman = ''
        self.efternamn = ''

class Hus:
    def __init__(self):
        self.hustyp = ''
        self.ägare = None

hus = Hus()
hus.hustyp = 'villa'
hus.ägare = Person()

hus.ägare.förnamn = 'Lovisa'

class Bok:
    def __init__(self):
        self.boknamn = ''
        self.publiceringsår = ''
        self.författare = None

class författare:
    def __init__(self):
        self.namn = ''
        self.bok = ''

bok = Bok()
bok.boknamn = 'Dr Stone'
bok.publiceringsår ='2014'

Boichi = författare()
Boichi.namn = 'Boichi'
Boichi.bok = 'Dr Stone'

bok.författare = Boichi 