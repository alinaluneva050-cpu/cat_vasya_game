from abc import ABC, abstractmethod
import math


class Unit(ABC):
    def __init__(self, strength, dexterity, constitution, wisdom, intelligence, charisma):
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.wisdom = wisdom
        self.intelligence = intelligence
        self.charisma = charisma
        self.spells = []
        self.mana = 0

    @abstractmethod
    def calculate_max_health(self):
        pass

    @abstractmethod
    def calculate_damage(self):
        pass

    @abstractmethod
    def calculate_defense(self):
        pass

    def add_spell(self, spell):
        self.spells.append(spell)

    def cast_spell(self, index):
        if index < 0 or index >= len(self.spells):
            raise IndexError("Нет такого заклинания!")

        spell = self.spells[index]

        if self.mana >= spell.mana_cost:
            self.mana -= spell.mana_cost
            return spell.cast()
        else:
            raise Exception(f"Не хватает маны! Нужно {spell.mana_cost}, есть {self.mana}")


class Character(Unit):
    def __init__(self, strength, dexterity, constitution, wisdom, intelligence, charisma, character_class):
        super().__init__(strength, dexterity, constitution, wisdom, intelligence, charisma)

        allowed_classes = ['warrior', 'mage', 'hunter']
        if character_class not in allowed_classes:
            raise ValueError(f"Неизвестный класс персонажа. Допустимы: {allowed_classes}")

        self.character_class = character_class
        self.max_health = self.calculate_max_health()
        self.current_health = self.max_health
        self.damage = self.calculate_damage()
        self.defense = self.calculate_defense()
        self.max_mana = self.calculate_max_mana()
        self.mana = self.max_mana

    def calculate_max_health(self):
        return self.constitution * 10 + self.strength // 2

    def calculate_damage(self):
        if self.character_class == 'warrior':
            return math.floor(self.strength * 2.2 + self.constitution / 3)
        elif self.character_class == 'mage':
            return math.floor(self.intelligence * 2.5 + self.wisdom / 2)
        elif self.character_class == 'hunter':
            return math.floor(self.dexterity * 1.9 + self.strength / 3)
        else:
            return 0

    def calculate_defense(self):
        if self.character_class == 'warrior':
            return math.floor(self.constitution * 1.8 + self.strength / 4)
        elif self.character_class == 'mage':
            return math.floor(self.wisdom * 1.3 + self.intelligence / 6)
        elif self.character_class == 'hunter':
            return math.floor(self.dexterity * 1.6 + self.constitution / 5)
        else:
            return 0

    def calculate_max_mana(self):
        if self.character_class == 'warrior':
            return math.floor(self.intelligence + self.strength / 2)
        elif self.character_class == 'mage':
            return math.floor(self.intelligence * 3 + self.wisdom)
        elif self.character_class == 'hunter':
            return math.floor(self.dexterity * 1.5 + self.wisdom / 2)
        else:
            return 0


class Spell(ABC):
    def __init__(self, name, damage, mana_cost):
        self.name = name
        self.damage = damage
        self.mana_cost = mana_cost

    @abstractmethod
    def cast(self):
        pass


class Fireball(Spell):
    def __init__(self):
        super().__init__("Огненный шар", 35, 15)

    def cast(self):
        return self.damage


class IceLance(Spell):
    def __init__(self):
        super().__init__("Ледяное копьё", 25, 10)

    def cast(self):
        return self.damage


class LightningBolt(Spell):
    def __init__(self):
        super().__init__("Молния", 40, 20)

    def cast(self):
        return self.damage


if __name__ == "__main__":
    print(" Кот Василий приветствует тебя!\n")

    warrior = Character(15, 10, 14, 8, 9, 10, 'warrior')
    mage = Character(8, 12, 10, 18, 20, 15, 'mage')
    hunter = Character(12, 18, 12, 14, 10, 13, 'hunter')

    warrior.add_spell(Fireball())
    mage.add_spell(Fireball())
    mage.add_spell(IceLance())
    mage.add_spell(LightningBolt())
    hunter.add_spell(IceLance())

    print("=" * 50)
    print("Воин:")
    print(f"  Здоровье: {warrior.current_health}")
    print(f"  Урон: {warrior.damage}")
    print(f"  Защита: {warrior.defense}")
    print(f"  Мана: {warrior.mana}")
    print(f"  Заклинания: {[s.name for s in warrior.spells]}")

    print("\n" + "=" * 50)
    print("Маг:")
    print(f"  Здоровье: {mage.current_health}")
    print(f"  Урон: {mage.damage}")
    print(f"  Защита: {mage.defense}")
    print(f"  Мана: {mage.mana}")
    print(f"  Заклинания: {[s.name for s in mage.spells]}")

    print("\n" + "=" * 50)
    print("Охотник:")
    print(f"  Здоровье: {hunter.current_health}")
    print(f"  Урон: {hunter.damage}")
    print(f"  Защита: {hunter.defense}")
    print(f"  Мана: {hunter.mana}")
    print(f"  Заклинания: {[s.name for s in hunter.spells]}")

    print("\n" + "=" * 50)
    print("Маг использует заклинание 'Огненный шар':")
    try:
        damage = mage.cast_spell(0)
        print(f"  Нанесено урона: {damage}")
        print(f"  Осталось маны: {mage.mana}")
    except Exception as e:
        print(f"  Ошибка: {e}")

    print("\n" + "=" * 50)
    print("Маг пытается использовать все заклинания:")
    for i in range(len(mage.spells)):
        try:
            dmg = mage.cast_spell(i)
            print(f"  Заклинание {i}: урон {dmg}, маны осталось {mage.mana}")
        except Exception as e:
            print(f"  Ошибка при заклинании {i}: {e}")