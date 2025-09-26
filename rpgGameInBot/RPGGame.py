import random

from congfig import TOKEN
import telebot
from dataBase import *
from telebot.types import Message, ReplyKeyboardMarkup as RKM, ReplyKeyboardRemove as RKR, InlineKeyboardMarkup as IKM, \
    InlineKeyboardButton as IKB, CallbackQuery as CQ
import threading
import time
import asyncio
from datetime import datetime as dt

print("\a")

bot = telebot.TeleBot(TOKEN)
temp = {}
delReply = RKR()
sleep_Thread = None
sleepingEvent = threading.Event()


class Boss:
    bosses = {
        "TREPEP": [250, 35, 250],
        "SkeleZombie": [300, 50, 300],
    }

    def __init__(self, heroLevel):
        self.name = random.choice(list(self.bosses))
        self.hp = self.bosses[self.name][1] * (1 + ((heroLevel - 1) / 10))
        self.dmg = self.bosses[self.name][2] * (1 + ((heroLevel - 1) / 10))
        self.xp = self.bosses[self.name][3] * (1 + ((heroLevel - 1) / 10))


class Enemy:
    enemies = {
        "Zombe": [100, 20, 50],
        "🍕": [1, 1, 250],
        "Alive Tree": [250, 10, 75],
        "Skeleton": [75, 25, 50],
        "Pepe": [50, 25, 25],
    }

    def __init__(self, heroLevel):
        self.name = random.choice(list(self.enemies))
        self.hp = self.enemies[self.name][1] * (1 + ((heroLevel - 1) / 10))
        self.dmg = self.enemies[self.name][2] * (1 + ((heroLevel - 1) / 10))
        self.xp = self.enemies[self.name][3] * (1 + ((heroLevel - 1) / 10))


def readPlayer(user_id):
    return users.read("user_id", user_id)


def writePlayer(playerList):
    users.write(playerList)


def delay(second: float):
    asyncio.run(asyncio.sleep(second))


@bot.message_handler(commands=["start"])
def start(m: Message):
    if isNewPlayer(m.chat.id):
        temp[m.chat.id] = {}
        reg1(m)
    else:
        menu(m)


@bot.message_handler(commands=["menu"])
def menu(m: Message):
    txt = ("HI. You are currently in the menu. Choose what you want to do.\n\n"
           "/home -  Here you can heal. You can heal instantly by eating your food or by sleeping\n"
           "/stats - Here you can see your stats(pay 100 dollars to level up 101 levels)\n"
           "/square - Here you can take a challenge or continue your battle")
    bot.send_message(m.chat.id, txt, reply_markup=delReply)


@bot.message_handler(commands=["home"])
def home(m: Message):
    kb = RKM(True, True)
    kb.row("Eat", "Sleep💤")
    kb.row("Return to menu")
    bot.send_message(m.chat.id, "You are now in your home. What do you want to do fellow adventurer", reply_markup=kb)
    bot.register_next_step_handler(m, homeHandler, kb)


@bot.message_handler(commands=["square"])
def square(m: Message):
    kb = RKM(True, True)
    kb.row("Minigame", "Fight")
    kb.row("Return to menu")
    bot.send_message(m.chat.id, "You are now at the town square. What do you want to do fellow adventurer",
                     reply_markup=kb)
    bot.register_next_step_handler(m, squareHandler, kb)


def squareHandler(m: Message, kb):
    if m.text == "Minigame":
        bot.send_message(m.chat.id, "Prepare. The minigame will soon start")
        minigame(m)
    elif m.text == "Fight":
        bot.send_message(m.chat.id, "You are going on an adventure")
        delay(3)
        new_enemy(m)
    elif m.text == "Return to menu":
        menu(m)
    else:
        bot.send_message(m.chat.id, "You left the town square.")
        bot.send_message(m.chat.id, "You are still in the town square. What do you want to do fellow adventurer.",
                         reply_markup=kb)
        bot.register_next_step_handler(m, squareHandler, kb)


def minigame(m: Message):
    try:
        print(temp[m.chat.id])
    except KeyError:
        temp[m.chat.id] = {}
    try:
        print(temp[m.chat.id]["win"])
    except KeyError:
        temp[m.chat.id]["win"] = 0
    bot.send_message(m.chat.id, "Get ready for the attack!", reply_markup=delReply)
    time.sleep(3)
    sides = ["The Left", "The Right", "Up", "Down"]
    random.shuffle(sides)

    kb = RKM(True, False)
    kb.row(sides[0], sides[3])
    kb.row(sides[1], sides[2])

    right = random.choice(sides)
    bot.send_message(m.chat.id, f"Protect! Attack From {right}", reply_markup=kb)
    temp[m.chat.id]["start"] = dt.now().timestamp()
    bot.register_next_step_handler(m, minigameHandler, right)


def minigameHandler(m: Message, right):
    maxTime = 3
    # maxTime-(0.1*temp[m.chat.id]["win"])
    temp[m.chat.id]["finish"] = dt.now().timestamp()
    if m.text != right or temp[m.chat.id]["finish"] - temp[m.chat.id]["start"] > maxTime:
        bot.send_message(m.chat.id, f"Skill issue noob. AHAHAHAH. You only won {temp[m.chat.id]["win"]} times")
        temp[m.chat.id]["win"] = 0
        delay(3)
        square(m)
        return
    else:
        temp[m.chat.id]["win"] += 1
        if temp[m.chat.id]["win"] < 5:
            bot.send_message(m.chat.id, "Continue playing.")
            minigame(m)
        else:
            bot.send_message(m.chat.id, "You Win!", reply_markup=delReply)
            temp[m.chat.id]["win"] = 0
            player = readPlayer(m.chat.id)
            player[8] += 0
            user_id, food = foodTable.read("user_id", m.chat.id)
            food["bread(made of minigame)"] = [1, 10]
            foodTable.write([user_id, food])
            bot.send_message(m.chat.id, "You got food.")
            delay(3)
            menu(m)


def new_enemy(m: Message):
    player = readPlayer(m.chat.id)
    enemy = Enemy(player[7])


def enemy_attack(m: Message, enemy: Enemy):
    player = readPlayer(m.chat.id)
    rndChance = random.randint(1, 100)
    critList = [55, 43, 86, 11, 45]
    missList = [47, 56, 32, 17, 75, 79, 72, 50, 28, 57]
    if rndChance in critList:
        bot.send_message(m.chat.id, "Enemy hit you with a crit!")
        player[4] -= enemy.dmg*2
    elif rndChance in missList:
        bot.send_message(m.chat.id, "Enemy missed!")
    else:
        bot.send_message(m.chat.id, "Enemy hit you")
        player[4] -= enemy.dmg
    writePlayer(player)
    if player[4] <= 0:
        bot.send_message(m.chat.id, "You lost")


def homeHandler(m: Message, kb):
    if m.text == "Eat":
        bot.send_message(m.chat.id, "You ate air")
        eat(m)
    elif m.text == "Sleep💤":
        bot.send_message(m.chat.id, "Pay 999.99$ to sleep one time.(Joking.(OR AM I???))")
        sleep(m)
    elif m.text == "Return to menu":
        menu(m)
    else:
        bot.send_message(m.chat.id, "The door is locked.")
        bot.send_message(m.chat.id, "You are still in your home. What do you want to do fellow adventurer.",
                         reply_markup=kb)
        bot.register_next_step_handler(m, homeHandler, kb)


@bot.message_handler(commands=["addFood"])
def addFood(m: Message):
    user_id, food = foodTable.read("user_id", m.chat.id)
    food["bread(made of air)"] = [5, 1]

    foodTable.write([user_id, food])
    bot.send_message(m.chat.id, "You got food.")


def eat(m: Message):
    player = readPlayer(m.chat.id)
    user_id, food = foodTable.read("user_id", m.chat.id)
    if player[4] >= player[5] and food == {}:
        bot.send_message(m.chat.id, "You don't have food and you are full. WHAT ARE YOU DOING HERE???")
        menu(m)
    elif player[4] >= player[5]:
        bot.send_message(m.chat.id, "You are full")
        menu(m)
    elif food == {}:
        bot.send_message(m.chat.id, "You don't have any food.")
        menu(m)
    else:
        kb = IKM()
        for key, value in food.items():
            kb.row(IKB(f"{key}, Amount: {value[0]}, heals {value[1]} hp", callback_data=f"food_{key}_{value[1]}"))
        kb.row(IKB("Back", callback_data="back"))
        bot.send_message(m.chat.id, "Here is your food. Choose what you want to eat.", reply_markup=kb)


def eating(m: Message, foodType, hp):
    player = readPlayer(m.chat.id)
    user_id, food = foodTable.read("user_id", m.chat.id)
    if food[foodType][0] == 1:
        del food[foodType]
    else:
        food[foodType][0] -= 1
    foodTable.write([user_id, food])
    player[4] += int(hp)
    if player[4] > player[5]:
        player[4] = player[5]
    writePlayer(player)
    print("A player ate.")


def sleep(m: Message):
    player = readPlayer(m.chat.id)
    if player[4] >= player[5]:
        bot.send_message(m.chat.id, "You are maybe tired but you can't sleep because yo are at full hp now")
        menu(m)
    else:
        kb = IKM()
        kb.row(IKB(text=f"Sleep.", callback_data="sleep"))
        kb.row(IKB(text="Wake Up", callback_data="wake_up"))
        kb.row(IKB(text="Back", callback_data="back"))
        bot.send_message(m.chat.id, "You are now in the sleep menu. What do you want to do?", reply_markup=kb)


@bot.message_handler(commands=["stats"])
def stats(m: Message):
    player = readPlayer(m.chat.id)
    bot.send_message(m.chat.id, f"Your stats are:\nRace: {player[2]}\nProfession: {player[3]}\nHp: {player[4]}\n"
                                f"MaxHp: {player[5]}\nDamage: {player[6]}\nLevel: {player[7]}\nxp: {player[8]}")
    delay(3)
    menu(m)


@bot.callback_query_handler(func=lambda call: True)
def callback(call: CQ):
    print(call.data)
    global sleep_Thread
    if call.data.startswith("food_"):
        splitted = call.data.split("_")
        eating(call.message, splitted[1], splitted[2])
        player = readPlayer(call.message.chat.id)
        user_id, food = foodTable.read("user_id", call.message.chat.id)
        bot.answer_callback_query(call.id, f"You ate food. You ate {splitted[1]} to be exact. Now your Health"
                                           f" is {player[4]}", True)
        if player[4] >= player[5]:
            player[4] = player[5]
            writePlayer(player)
            bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id)
            bot.delete_message(call.message.chat.id, call.message.message_id)
            bot.send_message(call.message.chat.id, "You are at full hp now.", reply_markup=delReply)
            menu(call.message)
        elif food == {}:
            bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id)
            bot.delete_message(call.message.chat.id, call.message.message_id)
            bot.send_message(call.message.chat.id, "You are left without food(EATER)", reply_markup=delReply)
            menu(call.message)
        else:
            kb = IKM()
            for key, value in food.items():
                kb.row(IKB(f"{key}, Amount: {value[0]}, heals {value[1]} hp", callback_data=f"food_{key}_{value[1]}"))
            kb.row(IKB("Back", callback_data="back"))
            bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=kb)

    if call.data == "sleep":
        player = readPlayer(call.message.chat.id)
        if not sleep_Thread or not sleep_Thread.is_alive():
            sleepingEvent.clear()
            writePlayer(player)
            bot.answer_callback_query(call.id, "You went to sleep", True)
            sleep_Thread = threading.Thread(target=sleep_restore, args=(call.message,))
            sleep_Thread.start()
        else:
            bot.answer_callback_query(call.id, "Sorry but you cant sleep inside your sleep.", True)
    elif call.data == "wake_up":
        player = readPlayer(call.message.chat.id)
        if sleep_Thread.is_alive():
            sleepingEvent.set()
            writePlayer(player)
            bot.answer_callback_query(call.id, "You went to wake up", True)
        else:
            bot.answer_callback_query(call.id, "You woke up but you were already wake up. What a paradox.", True)
    elif call.data == "back":
        player = readPlayer(call.message.chat.id)
        if sleep_Thread or sleep_Thread.is_alive():
            bot.answer_callback_query(call.id,
                                      "You were sleeping and you tried to leave, In this game you are not a lunatik",
                                      True)
            sleepingEvent.set()
            writePlayer(player)
        bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=None)
        bot.delete_message(call.message.chat.id, call.message.message_id)
        home(call.message)


def sleep_restore(m: Message):
    player = readPlayer(m.chat.id)
    while not sleepingEvent.is_set() and player[4] < player[5]:
        time.sleep(3)
        if sleepingEvent.is_set():
            break
        player[4] += 3
        if player[4] > player[5]:
            player[4] = player[5]
        bot.send_message(m.chat.id, f"Plus 3 hp. Your current hp is now {player[4]}")
        writePlayer(player)
    if player[4] >= player[5]:
        bot.send_message(m.chat.id, "Your hp is now full")


def reg1(m: Message):
    bot.send_message(m.chat.id, "Welcome. You are now stuck in a game. What is your name?")
    bot.register_next_step_handler(m, reg2)


def reg2(m: Message):
    temp[m.chat.id]["name"] = m.text
    kb = RKM(True, True)
    for race in races:
        if race == "GOD OF QWERTY":
            continue
        elif race == "NORace":
            continue
        kb.row(race)
    bot.send_message(m.chat.id, "Choose your race.", reply_markup=kb)
    bot.register_next_step_handler(m, reg3, kb)


def reg3(m: Message, kb):
    temp[m.chat.id]["race"] = m.text
    if temp[m.chat.id]["race"] not in races.keys():
        bot.send_message(m.chat.id, "CHOOSE WHAT I GIVE YOU.", reply_markup=kb)
        bot.register_next_step_handler(m, reg3, kb)
    else:
        kb = RKM(True, True)
        for profession in professions:
            if profession == "HELPER OF AZERTY GOD":
                continue
            elif profession == "NOProfession":
                continue
            kb.row(profession)
        bot.send_message(m.chat.id, "Choose your profession.", reply_markup=kb)
        bot.register_next_step_handler(m, reg4, kb)


def reg4(m: Message, kb):
    temp[m.chat.id]["profession"] = m.text
    if temp[m.chat.id]["profession"] not in professions.keys():
        bot.send_message(m.chat.id, "CHOOSE WHAT I GIVE YOU.", reply_markup=kb)
        bot.register_next_step_handler(m, reg4, kb)
    else:
        hp, dmg = races[temp[m.chat.id]["race"]]
        hp += professions[temp[m.chat.id]["profession"]][0]
        dmg += professions[temp[m.chat.id]["profession"]][1]
        if hp <= 0:
            hp = 1
        if dmg <= 0:
            dmg -= professions[temp[m.chat.id]["profession"]][1]
        users.write([m.chat.id, temp[m.chat.id]["name"], temp[m.chat.id]["race"], temp[m.chat.id]["profession"], hp,
                     hp, dmg, 1, 0, False])
        foodTable.write([m.chat.id, {}])
        bot.send_message(m.chat.id, "Adding you to the Database")
        menu(m)


bot.infinity_polling()
