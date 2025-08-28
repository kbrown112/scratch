class Character:
    def __init__(self, health, damage, speed):
        self.health = health
        self.damage = damage
        self.speed = speed

    def set_name(self, name):
        self.name = name

    def get_name(self):
        return self.name
    
    def get_health(self):
        return self.health
    
    def get_speed(self):
        return self.speed
    
    def set_speed(self, speed):
        self.speed = speed

# class World:
#     def __init__(self, environment, viable):
#         self.environment = environment
#         self.viable = viable

#     def set_viable(self, viable):
#         self.viable = viable

#     def get_characters(self):
#         return self.characters
    
#     def add_character(self, character):
#         if not hasattr(self, 'characters'):
#             self.characters = []
#         self.characters.append(character)

liz = Character(100, 50, 50)
liz.set_name("liz")

