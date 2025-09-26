import random

from config import TOKEN
import telebot
from telebot.types import Message, ReplyKeyboardMarkup as RKM, ReplyKeyboardRemove as RKR

bot = telebot.TeleBot(TOKEN)
delReply = RKR()
resources = ["a bone", "a skull", "dirt", "a rock", "a big_skull", "a dino skeleton", "a shovel", "a stick",
             "a stick with a stone", "a big stick", "a big stone", "a T-rex skull", "a T-rex skeleton",
             "a triceratops skull", "a triceratops skeleton", "a neanderthal skeleton", "a neanderthal skull",
             "a velociraptor skull", "a velociraptor skeleton", "a triceratops bone", "a velociraptor bone",
             "a T-rex bone", "a neanderthal bone", "a skeleton" "a half skeleton", "a T-rex half skeleton",
             "a velociraptor half skeleton", "a triceratops half skeleton", "a neanderthal half skeleton"]


@bot.message_handler(commands=["start"])
def start(m: Message):
    kb = RKM()
    kb.row("Dig")
    bot.send_message(m.chat.id, "Welcome, you entered the archaeological promo-codes from Яблочко, Click dig to have"
                                "an opportunity to get the special promo-code", reply_markup=kb)

@bot.message_handler(content_types=["text"])
def dig(m: Message):
    promoChance = random.randint(1, 20)
    print(promoChance)
    if m.text == "Dig":
        rndResource = random.choice(resources)
        bot.send_message(m.chat.id, f"You got {rndResource}")
    if promoChance == 8 and m.text == "Dig":
        bot.send_message(m.chat.id, "You got the promo-code ""Super_Promo2025""", reply_markup=delReply)


bot.infinity_polling()
