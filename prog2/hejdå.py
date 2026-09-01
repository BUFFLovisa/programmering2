class Player:
    def __init__(self, level):
        self.level = level

    def levelup(self, amount):
        self.level += amount

    def attack(self):
        print('player attacks!')

    def heal(self):
        print('player heals!')

    def walk(self):
        print('player walks')


Player1 = Player(1)
Player1.levelup(100)
print(Player1.level)