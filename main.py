import telebot
from telebot.types import Message, ReplyKeyboardMarkup as RKM, ReplyKeyboardRemove as RKR, InlineKeyboardMarkup as IKM, \
    InlineKeyboardButton as IKB, CallbackQuery
from config import TOKEN

bot = telebot.TeleBot(TOKEN)
del_reply = RKR()


@bot.message_handler(commands=["start"])
def start(m: Message):
    print(f"connected {m.from_user.username} id: {m.chat.id}")
    # bot.send_message(m.chat.id, text=f"privet {m.from_user.first_name}")
    bot.send_message(92719861, text=f"privet from {m.from_user.first_name}", reply_markup=del_reply)
    print(f"https://t.me/{m.from_user.username}")


@bot.message_handler(commands=["help"])
def help(m: Message):
    kb = RKM(True, True)
    kb.row("alphabet")
    kb.row("alphabet backwards")
    kb.row("/inline")
    kb.row("consonants")
    kb.row("vowels")
    bot.send_message(m.chat.id, "How can I help you", reply_markup=kb)
    bot.send_message(92719861, f"How can I help you (from{m.chat.id})")


@bot.message_handler(commands=["inline"])
def inline(m: Message):
    kb = IKM()
    kb.row(IKB("Google", url="https://www.google.com"), IKB("igare4eg", url="https://t.me/igare4eg"))
    kb.row(IKB(":)", url="https://www.youtube.com/watch?v=fC7oUOUEEi4"))
    kb.row(IKB("Cursed Text", url="https://lingojam.com/CursedText"))
    kb.row(IKB("help", callback_data="1!"))
    bot.send_message(m.chat.id,
                     text="Choose y̸̢̨͈̱͓̠̭̦̯̹̥̙͊o̵̯̠̦͇̺̗̓͊͗̚ͅư̸̧̭̪̦͔͔̻̜̞͓͓̩̽͗̑̂͌͆̇̅͜r̷̡͍̤̭̝͎̼̗̫͓̳͚̳̯̘̳̮͓̈́̌̀͒̐̎̓̓ ̴̨̢̨̛̙͎̤̺̺͓̬͔̱̞̱̟̠͔͌̒̾͋́̆̅̈́̽͊̆͋͘͘f̶̧̡͈͍͙͉̺̱̣̙͎̭͍̹̝̼̃̋͗̄̒͊͑́̔̄͂̎͘̚͘ͅǎ̶̘͚̗̃͂̌́̔̎̾͘͜͠i̵̡̺̣̞̓̾̍͘͜͠ͅt̸̛"
                          "̈͛̒̎́̽̏́͌̋͛̋͘͠ ͒ ̡̢̗͕̹̪̣̙̭̻ḩ̴̧̞̼͉̮͍͙̣̭̫̃̀̑̓̅̕͝ a button",
                     reply_markup=kb)


@bot.callback_query_handler(func=lambda call: True)
def callback(call: CallbackQuery):
    print(call.data)
    if call.data == "1!":
        help(call.message)
        bot.send_message(92719861, f"How can I help you (from{call.message.chat.id})")


@bot.message_handler(commands=["register"])
def register(m: Message):
    bot.send_message(m.chat.id, "HI. What is your NAME?")
    bot.register_next_step_handler(m, reg1)


def reg1(m: Message):
    name = m.text
    bot.send_message(m.chat.id, f"Hi NoobMaster{name}. How old are you?")
    bot.register_next_step_handler(m, reg2, name)


def reg2(m: Message, name):
    age = m.text
    bot.send_message(m.chat.id, f"Hi NoobMaster{name} who is {age} years old. WHERE ARE YOU NOW???")
    bot.register_next_step_handler(m, reg3, name, age)


def reg3(m: Message, name, age):
    place = m.text
    bot.send_message(m.chat.id, f"Hi NoobMaster{name} who is {age} years old and is in {place}. What day is it today?")
    bot.register_next_step_handler(m, reg4, name, age, place)


def reg4(m: Message, name, age, place):
    day = m.text
    bot.send_message(m.chat.id,
                     f"Hi NoobMaster{name} who is {age} years old, is in {place} and today is {day}."
                     f" What time is it now?")
    bot.register_next_step_handler(m, reg5, name, age, place, day)


def reg5(m: Message, name, age, place, day):
    time = m.text
    bot.send_message(m.chat.id,
                     f"Hi NoobMaster{name} who is {age} years old, is in {place}, today is {day} and now it's"
                     f" {time}. RIGHT?")
    bot.register_next_step_handler(m, reg6)


def reg6(m: Message):
    if m.text == "yes" or m.text == "right":
        bot.send_message(m.chat.id, "OK")
    else:
        register(m)


@bot.message_handler(commands=["spam"])
def spam(m: Message):
    for x in range(100):
        bot.send_message(m.chat.id, text=f"spam from {m.from_user.first_name} hahahahah poluchilos")


# 92719861


@bot.message_handler(content_types=["text"])
def textHandler(m: Message):
    if m.text == "a":
        bot.reply_to(m, text="aaaa")
    if "delete" in m.text.lower():
        bot.delete_message(m.chat.id, m.message_id)
    if m.text == "alphabet":
        bot.reply_to(m, text="A B C D E F G H I J K L M N O P Q R S T U V W X Y Z", reply_markup=del_reply)
    if m.text == "alphabet backwards":
        bot.reply_to(m, text="Z Y X W V U T S R Q P O N M L K J I H G F E D C B A", reply_markup=del_reply)
    if m.text == "consonants":
        bot.reply_to(m, text="B C D F G H J K L M N P Q R S T V W X Y Z", reply_markup=del_reply)
    if m.text == "vowels":
        bot.reply_to(m, text="A E I O U", reply_markup=del_reply)


@bot.message_handler(content_types=["photo"])
def photoHandler(m: Message):
    img = m.photo[-1]
    print(img)
    file_id = img.file_id
    file_info = bot.get_file(file_id)
    download_file = bot.download_file(file_info.file_path)
    with open(f"{img.file_unique_id}.jpg", "wb") as file:
        file.write(download_file)
        bot.send_message(m.chat.id, "OoKk")


@bot.message_handler(content_types=["audio"])
def audioHandler(m: Message):
    sound = m.audio
    txt = (f"{sound.performer}-{sound.title}\n{sound.duration // 60}:{sound.duration % 60}\n"
           f"{round(sound.file_size / (1024 * 1024), 2)}")
    print(txt)
    file_id = sound.file_id
    file_info = bot.get_file(file_id)
    download_file = bot.download_file(file_info.file_path)
    with open(f"sounds/{sound.file_unique_id}.mp3", "wb") as file:
        file.write(download_file)
        bot.send_message(m.chat.id, "AUDIO?")


bot.infinity_polling()
