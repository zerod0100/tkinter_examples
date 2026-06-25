#juego code combat

#creamos el personaje
class Hero:
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack

    def attack_enemy(self, enemy):
        enemy.health -= self.attack
        print(f"{self.name} ataca a {enemy.name} y le quita {self.attack} puntos de vida.") 
        if enemy.health <= 0:
            print(f"{enemy.name} ha sido derrotado.")
#creamos el enemigo
class Enemy:
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack

    def attack_hero(self, hero):
        hero.health -= self.attack
        print(f"{self.name} ataca a {hero.name} y le quita {self.attack} puntos de vida.") 
        if hero.health <= 0:
            print(f"{hero.name} ha sido derrotado.")
#creamos el juego
def game():
    hero = Hero("Valiente", 100, 20)
    enemy = Enemy("Monstruo", 80, 15)

    while hero.health > 0 and enemy.health > 0:
        hero.attack_enemy(enemy)
        if enemy.health > 0:
            enemy.attack_hero(hero)

    if hero.health > 0:
        print(f"{hero.name} ha ganado la batalla.")
    else:
        print(f"{enemy.name} ha ganado la batalla.")
#iniciamos el juego
game()
