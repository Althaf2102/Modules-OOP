from __future__ import annotations

from abc import ABC, abstractmethod


class GameUnit(ABC):
    """Abstract base: every unit must implement serang() and info()."""

    @abstractmethod
    def serang(self, target: "GameUnit") -> None:
        raise NotImplementedError

    @abstractmethod
    def info(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def diserang(self, damage: int) -> None:
        raise NotImplementedError


class Hero(GameUnit):
    def __init__(self, nama: str, hp: int, attack_power: int):
        self.nama = nama
        self.hp = hp
        self.attack_power = attack_power

    def info(self) -> None:
        print(f"Hero: {self.nama} | HP: {self.hp} | Power: {self.attack_power}")

    def serang(self, target: GameUnit) -> None:
        print(f"{self.nama} menyerang {getattr(target, 'nama', 'target')}!")
        target.diserang(self.attack_power)

    def diserang(self, damage: int) -> None:
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0
        print(f"{self.nama} terkena damage {damage}. Sisa HP: {self.hp}")


class Mage(Hero):
    def __init__(self, nama: str, hp: int, attack_power: int, mana: int):
        super().__init__(nama, hp, attack_power)
        self.mana = mana

    def info(self) -> None:
        print(f"{self.nama} [Mage] | HP: {self.hp} | Mana: {self.mana}")

    def skill_fireball(self, target: GameUnit) -> None:
        if self.mana >= 20:
            print(f"{self.nama} menggunakan Fireball ke {getattr(target, 'nama', 'target')}!")
            self.mana -= 20
            target.diserang(self.attack_power * 2)
        else:
            print(f"{self.nama} gagal skill! Mana tidak cukup.")


class Monster(GameUnit):
    def __init__(self, jenis: str, hp: int, attack_power: int):
        self.jenis = jenis
        self.hp = hp
        self.attack_power = attack_power

    @property
    def nama(self) -> str:
        # print bisa menggunakan ulang target.nama
        return self.jenis

    def info(self) -> None:
        print(f"Monster: {self.jenis} | HP: {self.hp} | Power: {self.attack_power}")

    def serang(self, target: GameUnit) -> None:
        print(f"Monster {self.jenis} menggigit {getattr(target, 'nama', 'target')}!")
        target.diserang(self.attack_power)

    def diserang(self, damage: int) -> None:
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0
        print(f"{self.jenis} terkena damage {damage}. Sisa HP: {self.hp}")


class PenembakPanah(Hero):
    def serang(self, target: GameUnit) -> None:
        print(f"{self.nama} (Archer) memanah dari jauh ke {getattr(target, 'nama', 'target')}!")
        target.diserang(self.attack_power)


class Fighter(Hero):
    def serang(self, target: GameUnit) -> None:
        print(f"{self.nama} (Fighter) memukul dengan pedang ke {getattr(target, 'nama', 'target')}! Slash!")
        target.diserang(self.attack_power)


#Tugas 6 menambhakan class healer
class Healer(Hero):
    def serang(self, target: GameUnit) -> None:
        # disin, healer bisa heal hero(bukan monster)
        if isinstance(target, Hero):
            heal_amount = 25
            target.hp += heal_amount
            print(f"{self.nama} tidak menyerang. Dia menyembuhkan {target.nama} +{heal_amount} HP!")
        else:
            print(f"{self.nama} tidak menyerang (target bukan Hero).")

   


def main() -> None:
    # Demo 1: Basic battle
    hero1 = Hero("Layla", hp=100, attack_power=15)
    hero2 = Hero("Zilong", hp=120, attack_power=20)

    hero1.info()
    hero2.info()

    print("\n--- Pertarungan Dimulai ---")
    hero1.serang(hero2)
    hero2.serang(hero1)

    # Demo 2: Mage skill
    print("\n--- Demo Mage ---")
    eudora = Mage("Eudora", hp=80, attack_power=30, mana=100)
    balmond = Hero("Balmond", hp=200, attack_power=10)

    eudora.info()
    balmond.info()

    eudora.serang(balmond)
    eudora.skill_fireball(balmond)

    # Demo 3: Polymorphism with mixed units
    print("\n--- PERANG DIMULAI (Polymorphism) ---")
    pasukan: list[GameUnit] = [
        Mage("Eudora", hp=80, attack_power=30, mana=100),
        #perubahan nama archer ke penembak panah pada soal 6
        PenembakPanah("Miya", hp=90, attack_power=18),
        Fighter("Zilong", hp=120, attack_power=22),
        Mage("Gord", hp=75, attack_power=28, mana=60),
    ]

    target: GameUnit = Monster("Serigala", hp=160, attack_power=15)
    target.info()

    for pahlawan in pasukan:
        pahlawan.serang(target)

    print("\n--- Demo Healer ---")
    healer = Healer("Alina", hp=70, attack_power=5)
    healer.info()
    healer.serang(hero1)
    hero1.info()


if __name__ == "__main__":
    main()

