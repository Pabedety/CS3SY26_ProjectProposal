#classes for locations and enemies

#import statements
import random
from abc import ABC, abstractmethod

#classes for locations
class NonDungeonLocation():
        def __init__(self, name, description):
            self.name = name
            self.description = description

        def describe(self):
              pass

class DungeonLocation():
      def __init__(self, name, description, enemy_roster, environment, difficulty):
            self.name = name
            self.description = description
            self.enemy_roster = enemy_roster
            self.environment = environment
            self.difficulty = difficulty


#classes for enemies
class Enemy(ABC):
    def __init__(self, name, health, attack_power, defense, speed):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.defense = defense
        self.speed = speed

    @abstractmethod
    def attack(self):
        pass

    @abstractmethod
    def defend(self):
        pass

class NPC(ABC):
    def __init__(self, name, health, attack_power, defense, speed):
         self.name = name
         self.health = health
         self.attack_power = attack_power
         self.defense = defense
         self.speed = speed

    @abstractmethod
    def attack(self):
         pass

    @abstractmethod
    def defend(self):
         pass