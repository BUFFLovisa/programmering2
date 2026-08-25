class Bil:
    def __init__(self):
        self.registeringsnr = ''
        self.fabrikat = ''
        self.årsmodell = ''
        self.tjänstevikt = ''
        self.motoreffekt = ''
        self.ägare = ''

bil1 = Bil()
bil1.registreringnr = 'sol 123'
bil1.fabrikat = 'Chrysler'
bil1.årsmodell = '1964'
bil1.tjänstevikt = '1970 kg'
bil1.motoreffekt = '300Hk'


bil2 = Bil()
bil2.registeringsnr ='din mamma 123'
bil2.fabrikat = 'Cadillac'
bil2.årsmodell = '1960'
bil2.tjänstevikt = '2 560kg'
bil2.motoreffekt = '349 Hk'

print(bil2.fabrikat)