class Pokemon:
  def __init__(self, name, level):
    self.name = name
    self.level = level
    self.hp = level * 5

  def lose_health(self, amount):
    self.hp -= amount
    print(f"{self.name} lost {amount} HP! Remaining HP: {self.hp}")

  def gain_health(self, amount):
    self.hp += amount
    print(f"{self.name} healed for {amount} HP! Current HP: {self.hp}")
  
  def attack(self, other_pokemon):
    damage = self.level * 2
    print(f"{self.name} attacks {other_pokemon.name}!")
    other_pokemon.lose_health(damage)
  
  def __repr__(self):
    return f"Level {self.level} {self.name} (HP: {self.hp}/{self.level * 5})"



class Trainer:
  def __init__(self, name):
    self.name = name
    self.pokemons = []
    self.potions = 3
  
  def catch_pokemon(self, pokemon):
    self.pokemons.append(pokemon)
    print(f"{self.name} caught {pokemon.name}!")
  
  def use_potion(self, pokemon):
    if self.potions > 0 and pokemon in self.pokemons:
      self.potions -= 1
      print(f"{self.name} used a potion on {pokemon.name}!")
      pokemon.gain_health(20)
    elif self.potions <= 0:
      print("No potions left!")
    else:
      print(f"{pokemon.name} isn't on {self.name}'s team!")
  
  def __repr__(self):
    return f"Trainer {self.name} with {len(self.pokemons)} Pokemon on their team."

#instances for checkpoint 4
pikachu = Pokemon("Pikachu", 5)
print(pikachu)
  

gengar = Pokemon("Gengar", 60)
print(gengar)

kristian = Trainer("Kristian")
print(kristian)

adam = Trainer("Adam")
print(adam)

# testing all methods for checkpoint 4
kristian.catch_pokemon(pikachu)
adam.catch_pokemon(gengar)

print(kristian)
print(adam)

pikachu.attack(gengar)

adam.use_potion(gengar)