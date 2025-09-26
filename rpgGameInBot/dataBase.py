from s_taper import Taper
from s_taper.consts import *

scheme = {
    "user_id": INT + KEY,
    "name": TEXT,
    "race": TEXT,
    "profession": TEXT,
    "hp": INT,
    "maxHp": INT,
    "damage": INT,
    "level": INT,
    "xp": INT,
    "sleeping":  BLN
}

foodScheme = {
    "user_id": INT + KEY,
    "food": TEXT
}

users = Taper("users", "data.db").create_table(scheme)
foodTable = Taper("Food", "data.db").create_table(foodScheme)


def isNewPlayer(user_id):
    all_users = users.read_all()
    for user in all_users:
        if user_id == user[0]:
            return False
    return True


races = {
    "human": [125, 20],
    "gnome": [100, 25],
    "elf": [75, 30],
    "orc": [175, 10],
    "goblin": [150, 15],
    "SLOW": [10000000000, 0.001],
    "worst": [1, 1],
    "GOD OF QWERTY": [50009,5673],
    "NORace": [1, 0]
}
# hp,dmg
professions = {
    "archer": [+0, +10],
    "mage": [-10, +25],
    "warrior": [+10, 0],
    "paladin": [+25, -5],
    "HELPER OF AZERTY GOD": [+16387, +6029],
    "NOProfession": [+0, +0]
    #dmg = +(-(dmg))
}
