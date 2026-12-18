
# Create a simple online game character system comprising 3 classes, such as Player, Weapon,
# and Armor (the specific classes depend on the chosen game). One of the 3 classes must be a
# component of another, e.g., a weapon belonging to a player.
# 2. Define the attributes and behaviors of each class.
# 3. Write code for all 3 classes, including constructors. For behaviors, only write the names and use
# pass in the program.
# 4. Create 3 instances for each class.
# 5. Set the relationships between the classes.
# 6. Write a program to display the main object information, such as:

# === Player 1 ===
# Name: Hero_01
# Level: 1
# HP: 100
# Weapon: Iron Sword (Damage: 10)
# Armor: Leather Armor (Defense: 5)

# === Player 2 ===
# Name: Archer_02
# Level: 2
# HP: 120
# Weapon: Wooden Bow (Damage: 8)
# Armor: Chain Mail (Defense: 10)

# 7. Add information about a guild, allowing the program to indicate the guild each member belongs to
# and who the guild leader is.

class Player:
    def __init__(self, name, level, hp, weapon, armor, guild=None):
        self.name = name
        self.level = level
        self.hp = hp
        self.weapon = weapon
        self.armor = armor
        self.guild = guild

    def display_info(self):
        print(f"=== {self.name} ===")
        print(f"Level: {self.level}")
        print(f"HP: {self.hp}")
        print(f"Weapon: {self.weapon.name} (Damage: {self.weapon.damage})")
        print(f"Armor: {self.armor.name} (Defense: {self.armor.defense})")
        if self.guild:
            if self.guild.leader == self:
                print(f"Guild: {self.guild.name} (Leader)")
            else:
                print(f"Guild: {self.guild.name}")

class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage
        
    def atk(self):
        pass    
    
class Armor:
    def __init__(self, name, defense):
        self.name = name
        self.defense = defense
        
    def defn(self):
        pass
    
class Guild:
    def __init__(self, name, leader):
        self.name = name
        self.members = []
        self.leader = leader
        
    def add_member(self, player, leader=False):
        self.members.append(player)
        player.guild = self
        if leader:
            self.leader = player
        
    def guild_info(self):
        print(f"\nGuild: {self.name}")
        for i in self.members:
            if i == self.leader:
                print(f"{i.name} (Level: {i.level}, HP: {i.hp}) - Guild Leader")    
            else:
                print(f"{i.name} (Level: {i.level}, HP: {i.hp})")
            
            
banana_sword = Weapon("Banana Sword", 10)
Stick_bow = Weapon("Stick Bow", 8)
magic_wand = Weapon("Magic Wand", 12)

paper_armor = Armor("Paper Armor", 5)
tshirt_armor = Armor("T shirt", 10)
robe_armor = Armor("Robe", 3)

    
player1 = Player("Hero_01", 1, 100, banana_sword, paper_armor)
player2 = Player("Archer_02", 2, 120, Stick_bow, tshirt_armor)
player3 = Player("Mage_03", 3, 80, magic_wand, robe_armor)

guild = Guild("Monkey Tribe", player1)

guild.add_member(player1, leader=True)
guild.add_member(player2)
guild.add_member(player3)

player1.display_info()
player2.display_info()
player3.display_info()

guild.guild_info()