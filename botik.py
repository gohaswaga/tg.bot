import asyncio
import csv
import os
import cryptocurrency
import holiday_country_bank
import currenciesbnrb
from datetime import datetime
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command
from seckret import tok

BOT_TOKEN = tok

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Сryptocurrency"), KeyboardButton(text="Public holidays in UK banks")],
        [KeyboardButton(text="Сurrencies")]
    ],
    resize_keyboard=True
)

keyboard_nbrb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="EUR"), KeyboardButton(text="RUB")],
        [KeyboardButton(text="USD"), KeyboardButton(text="BACK")]
    ],
    resize_keyboard=True
)

keyboard_holidays = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Scotland"), KeyboardButton(text="England-and-wales")],
        [KeyboardButton(text="Northern-ireland"), KeyboardButton(text="BACK")]
    ],
    resize_keyboard=True
)

keyboard_cryptocurrency = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="BTC"), KeyboardButton(text="ETH")],
        [KeyboardButton(text="BACK")]
    ],
    resize_keyboard=True
)

def log_action(username, action, api, api_answer):
    file_exists = os.path.isfile('user_actions.csv')
    
    with open('user_actions.csv', 'a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        
        if not file_exists:
            writer.writerow(['Unick_ID', 'TG_nick', 'Date', 'Time', 'Motion', 'API', 'API_answer'])
        
        now = datetime.now()
        date = now.strftime("%Y-%m-%d")
        time = now.strftime("%H:%M:%S")
        
        if file_exists:
            with open('user_actions.csv', 'r', encoding='utf-8') as f:
                row_count = sum(1 for row in f) - 1
        else:
            row_count = 0
        
        writer.writerow([row_count + 1, username, date, time, action, api, api_answer])

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    username = message.from_user.username or "Без username"
    
    log_action(username, "Start command", "None", "None")
    
    await message.answer(
        "Welcome! Choose topics of interest:",
        reply_markup=keyboard
    )

#/-------------------------------------------------------------------/# крипта

@dp.message(lambda message: message.text == "Сryptocurrency")
async def button1_handler(message: types.Message):
    username = message.from_user.username or "Без username"
    
    log_action(username, "Сryptocurrency", "None", "None")
    
    await message.answer(
        "Select the cryptocurrency you are interested:", 
        reply_markup=keyboard_cryptocurrency
        )

@dp.message(lambda message: message.text == "BTC")
async def button1_handler(message: types.Message):
    username = message.from_user.username or "Без username"
    url = "https://api.coinlore.net/api/ticker/?id=90"
    log_action(username, "BTC", "api.coinlore.net", cryptocurrency.curse(url))
    
    await message.answer(cryptocurrency.curse(url))

@dp.message(lambda message: message.text == "ETH")
async def button1_handler(message: types.Message):
    username = message.from_user.username or "Без username"
    url = "https://api.coinlore.net/api/ticker/?id=80"
    log_action(username, "ETH", "api.coinlore.net", cryptocurrency.curse(url))
    
    await message.answer(cryptocurrency.curse(url))

#/------------------------------------------------------------------/# holidays

@dp.message(lambda message: message.text == "Public holidays in UK banks")
async def button1_handler(message: types.Message):
    username = message.from_user.username or "Без username"
    
    log_action(username, "Public holidays in UK banks", "None", "None")
    
    await message.answer(
        "Select the cryptocurrency you are interested:", 
        reply_markup=keyboard_holidays
        )
    
@dp.message(lambda message: message.text == "Scotland")
async def usd_handler(message: types.Message):
    username = message.from_user.username or "Без username"
    url = "https://www.gov.uk/bank-holidays.json"
    region = "scotland"
    log_action(username, "Scotland", "https://www.gov.uk/bank-holidays.json", holiday_country_bank.curse(url, region))
    
    await message.answer(holiday_country_bank.curse(url, "scotland"))

@dp.message(lambda message: message.text == "Northern-ireland")
async def usd_handler(message: types.Message):
    username = message.from_user.username or "Без username"
    url = "https://www.gov.uk/bank-holidays.json"
    region = "northern-ireland"
    log_action(username, "Northern-ireland", "https://www.gov.uk/bank-holidays.json", holiday_country_bank.curse(url, region))
    
    await message.answer(holiday_country_bank.curse(url, "northern-ireland"))

@dp.message(lambda message: message.text == "England-and-wales")
async def usd_handler(message: types.Message):
    username = message.from_user.username or "Без username"
    url = "https://www.gov.uk/bank-holidays.json"
    region = "england-and-wales"
    log_action(username, "England-and-wales", "https://www.gov.uk/bank-holidays.json", holiday_country_bank.curse(url, region))
    
    await message.answer(holiday_country_bank.curse(url, "england-and-wales"))

#/------------------------------------------------------------------/# валюты

@dp.message(lambda message: message.text == "Сurrencies")
async def button3_handler(message: types.Message):
    username = message.from_user.username or "Без username"
    log_action(username, "Сurrencies", "None", "None")

    await message.answer(
        "Select the currency you are interested:",
        reply_markup=keyboard_nbrb
    )

@dp.message(lambda message: message.text == "USD")
async def usd_handler(message: types.Message):
    username = message.from_user.username or "Без username"
    url = "https://api.nbrb.by/exrates/rates/431"
    log_action(username, "USD", "api.nbrb.by", currenciesbnrb.curse(url))
    
    await message.answer(currenciesbnrb.curse(url))

@dp.message(lambda message: message.text == "RUB")
async def rub_handler(message: types.Message):
    username = message.from_user.username or "Без username"
    url = "https://api.nbrb.by/exrates/rates/456"
    log_action(username, "RUB", "api.nbrb.by", currenciesbnrb.curse(url))
    
    await message.answer(currenciesbnrb.curse(url))

@dp.message(lambda message: message.text == "EUR")
async def eur_handler(message: types.Message):
    username = message.from_user.username or "Без username"
    url = "https://api.nbrb.by/exrates/rates/451"
    log_action(username, "EUR", "api.nbrb.by", currenciesbnrb.curse(url)) 

    await message.answer(currenciesbnrb.curse(url))

#/------------------------------------------------------------------/#

@dp.message(lambda message: message.text == "BACK")
async def button1_handler(message: types.Message):
    username = message.from_user.username or "Без username"
    
    log_action(username, "BACK", "None", "None")
    
    await message.answer(
        "Choose topics of interest:",
        reply_markup=keyboard
    )   

#/------------------------------------------------------------------/#

@dp.message()
async def text_message_handler(message: types.Message):
    username = message.from_user.username or "Без username"
    user_text = message.text
    
    log_action(username, "keyboard typing", "None", "None")
    
    await message.answer(f"Нou wrote: {user_text}. This command is not processed. Please use the buttons from the menu.")

#/-----------------------------------------------------------------/# запуск бота
async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())