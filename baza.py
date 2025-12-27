import telebot
import json
token = '7447177052:AAGD1A2tEHp_eTBLwOPIWk8oGFv25n3-Mao'

bot = telebot.TeleBot(token)
menu_items = [
        {"name": "Грибной суп", "price": "450 руб.", "photo": "mushroom_soup.png"},
        {"name": "Салат Цезарь", "price": "550 руб.", "photo": "caesar.png"},
        {"name": "Утка с апельсинами", "price": "700 руб.", "photo": "duck_orange.png"},
        {"name": "Бефстроганов", "price": "650 руб.", "photo": "stroganoff.png"},
        {"name": "Ризотто", "price": "500 руб.", "photo": "risotto.png"},
        {"name": "Тирамису", "price": "400 руб.", "photo": "tiramisu.png"},
        {"name": "Блины", "price": "300 руб.", "photo": "pancakes.png"},
        {"name": "Паста Карбонара", "price": "550 руб.", "photo": "carbonara.png"},
        {"name": "Гаспачо", "price": "350 руб.", "photo": "gazpacho.png"},
        {"name": "Фалафель", "price": "400 руб.", "photo": "falafel.png"}
]

@bot.message_handler(['start'])
def abrab_start(zapros):
    nabor_knopk = knopki()
    bot.send_message(zapros.chat.id, 'privet ', reply_markup=nabor_knopk)

def knopki():
    nabor_knopok = telebot.types.ReplyKeyboardMarkup()
    knopka_meny = telebot.types.KeyboardButton('meny')
    knopka_korzina = telebot.types.KeyboardButton('korzina')
    nabor_knopok.add(knopka_meny, knopka_korzina)
    return nabor_knopok

def true(zapros):
    return True
@bot.message_handler(func=true)
def abrab_choto (zapros):
    if zapros.text == 'meny':
        bot.send_message(zapros.chat.id, 'i cbel meny',reply_markup=knopki_blud(0))

def odin(zapros):
   return True 
@bot.callback_query_handler(func=odin)
def klik_knopki (klik):
    razdelenbie = klik.data.split('_')

    if razdelenbie[0] == 'vpravo':
        ctranica = int(razdelenbie[1])
        bot.edit_message_text('i cbel meny',klik.message.chat.id,klik.message.message_id,reply_markup=knopki_blud(ctranica+1))

    if razdelenbie[0] == 'vlevo':
        ctranica = int(razdelenbie[1])
        bot.edit_message_text('i cbel meny',klik.message.chat.id,klik.message.message_id,reply_markup=knopki_blud(ctranica-1))

    if razdelenbie[0] == 'meny':
        nazvanie = razdelenbie[1]
        chena = chenu_naiti(nazvanie)
        dobovlat_v_karziny(str(klik.message.chat.id),nazvanie,chena,1)

def chenu_naiti (ima):
    for menu_item in menu_items:
        name = menu_item['name']
        if name == ima:
            price = menu_item['price']
    return price

def dobovlat_v_karziny (id, name, chena, ckolko):
    file = open('oooo.json', 'r', encoding='UTF-8')
    jclovar = json.load(file)
    if id in jclovar:
        clovar = jclovar[id]
        karzina = clovar['karzina']
        if name in karzina:
            cpicok_kol_chena = karzina[name]
            cpicok_kol_chena[0] = cpicok_kol_chena[0]+ckolko
        else:
            karzina[name]=[ckolko, chena]
    else:
        jclovar[id]={"ima":'',"telephon":'',"adres":'',"karzina":{name:[ckolko,chena]}}

    file.close()
    fail = open('oooo.json', 'w', encoding='UTF-8')
    json.dump(jclovar, fail, ensure_ascii=False, indent=4)
    file.close()


def knopki_blud (stranica):
    nabor_knopk = telebot.types.InlineKeyboardMarkup()
    nachalo = 3*stranica
    konec = nachalo + 3
    for menu_item in menu_items[nachalo:konec]:
        name = menu_item['name']
        knopka_meny = telebot.types.InlineKeyboardButton(name, callback_data='meny_'+name)
        nabor_knopk.add(knopka_meny)
    knopka_vpravo = telebot.types.InlineKeyboardButton('vpravo', callback_data='vpravo_'+str(stranica))
    knopka_vlevo = telebot.types.InlineKeyboardButton('vlevo', callback_data='vlevo_'+str(stranica))
    if stranica != 0 and stranica != len(menu_items) // 3:
        nabor_knopk.add(knopka_vlevo, knopka_vpravo)
    elif stranica == 0:
        nabor_knopk.add(knopka_vpravo)
    else:
        nabor_knopk.add(knopka_vlevo)
    return nabor_knopk
bot.polling()