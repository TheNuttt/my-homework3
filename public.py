class GameChar:
    def __init__(self, name, level):
        self.name = name
        self.level = level
traveler = GameChar("Lumine", 56)

print(traveler.name)
print(traveler.level)

traveler.level = 60
print(traveler.level)