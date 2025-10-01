class tamagoshi :
    def __init__(self, name) :
        self.name = name
        self.hunger = 10
        self.health = 3
        self.happiness = 10
        self.cleanliness = 10

    def feed(self) :
        self.hunger += 1
        self.happiness += 1

    def play(self) :
        self.happiness += 2

    def clean(self) :
        self.hunger -= 1
        self.happiness -= 1
        self.cleanliness += 1

    def check(self) :
        if self.hunger == 0 :
            self.health -= 1
        if self.happiness == 0 :
            self.health -= 1
        if self.cleanliness == 0 :
            self.health -= 1
        if self.health == 0 :
            print("game over")




