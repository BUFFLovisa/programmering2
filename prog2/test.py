class person:
    def _init_(self):
        self.förnamn = ''
        self.efternam =''
        self.födesleår =''
        self.singel =''
    

person1 = person()
person1.förnamn= 'Lovisa'
person1.efternamn = 'Brus'
person1.födelseår = '2008'
person1.singel = 'ja tyvärr'

print(person1.förnamn)
