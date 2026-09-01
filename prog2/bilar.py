class Bil:
    def __init__(self, registreringsnr ='', fabrikat = '', årsmodell = '', tjänstevikt = '', motoreffekt = '', ägare = ''):
        self.registeringsnr = registreringsnr
        self.fabrikat = fabrikat
        self.årsmodell = årsmodell
        self.tjänstevikt = tjänstevikt
        self.motoreffekt = motoreffekt
        self.ägare = ägare

bil1 = Bil('sol 123', 'Chrysler', 1964, 300)
bil2 = Bil('din mamma 123', 'Cadillac', 1960, 2560 , 349)


print(bil2.fabrikat)