import asyncio
import sqlite3
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart, Command
from aiohttp import web
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

TOKEN = "9203825017:AAGVfBx5p_Hffp0LThIJKSP1xSWb5xpZvA4"
bot = Bot(token=TOKEN)
dp = Dispatcher()

conn = sqlite3.connect('activity.db')
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS users
                  (user_id INTEGER PRIMARY KEY, username TEXT, count INTEGER, xp INTEGER)''')
conn.commit()

@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    web_app = WebAppInfo(url="https://apatia666.github.io/my-map/")
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌐 Открыть RP WORLD", web_app=web_app)]
    ])
    await message.answer(f"Привет, {message.from_user.first_name}! Я бот проекта RP WORLD.\n\n"
                         f"📜 Правила: https://telegra.ph/Pravila-gruppy-RP-WORLD-08-18\n"
                         f"🏆 Узнать активность: /active\n"
                         f"🌐 Открыть сайт: /site", reply_markup=keyboard)

@dp.message(Command("site"))
async def show_site_link(message: types.Message):
    if message.chat.type in ['group', 'supergroup']:
        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🌐 Перейти на сайт", url="https://apatia666.github.io/my-map/")]
        ])
        await message.reply("Чтобы открыть сайт со своими очками, нажми на кнопку ниже 👇", reply_markup=keyboard)
    else:
        web_app = WebAppInfo(url="https://apatia666.github.io/my-map/")
        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🌐 Открыть RP WORLD", web_app=web_app)]
        ])
        await message.answer("Жми, чтобы открыть сайт 👇", reply_markup=keyboard)

@dp.message(Command("active"))
async def show_active(message: types.Message):
    cursor.execute("SELECT username, count, xp FROM users ORDER BY count DESC LIMIT 5")
    users = cursor.fetchall()
    if not users:
        await message.reply("Пока нет активности.")
        return
    text = "⚡ <b>Топ активности:</b>\n\n"
    for i, (username, count, xp) in enumerate(users, 1):
        text += f"{i}. @{username} — {count} сообщ. (Очков: {xp})\n"
    await message.reply(text, parse_mode="HTML")

@dp.message()
async def count_activity(message: types.Message):
    if message.text and message.text.startswith('/'): return
    user_id = message.from_user.id
    username = message.from_user.username or message.from_user.first_name
    cursor.execute("SELECT count, xp FROM users WHERE user_id = ?", (user_id,))
    result = cursor.fetchone()
    if result:
        current_count = result[0] + 1
        current_xp = result[1]
        if current_count % 10 == 0:
            current_xp += 5
            await message.reply(f"🎉 +5 очков за активность! (Всего: {current_count})")
        cursor.execute("UPDATE users SET count = ?, xp = ? WHERE user_id = ?", (current_count, current_xp, user_id))
    else:
        cursor.execute("INSERT INTO users (user_id, username, count, xp) VALUES (?, ?, ?, ?)", (user_id, username, 1, 0))
    conn.commit()

async def handle_get_user(request):
    user_id = request.query.get('id')
    if not user_id: return web.json_response({"error": "No ID"}, status=400)
    cursor.execute("SELECT username, xp, count FROM users WHERE user_id = ?", (user_id,))
    user = cursor.fetchone()
    if user:
        return web.json_response({"username": user[0], "xp": user[1], "count": user[2]})
    return web.json_response({"error": "User not found"}, status=404)

async def handle_find_user(request):
    nickname = request.query.get('nickname')
    if not nickname: return web.json_response({"error": "No nickname"}, status=400)
    cursor.execute("SELECT user_id, username, xp, count FROM users WHERE LOWER(username) = LOWER(?)", (nickname,))
    user = cursor.fetchone()
    if user:
        return web.json_response({"user_id": user[0], "username": user[1], "xp": user[2], "count": user[3]})
    return web.json_response({"error": "User not found"}, status=404)

async def handle_top(request):
    cursor.execute("SELECT username, xp, count FROM users ORDER BY xp DESC LIMIT 10")
    users = cursor.fetchall()
    return web.json_response([{"username": u[0], "xp": u[1], "count": u[2]} for u in users])

async def handle_give_bonus(request):
    user_id = request.query.get('id')
    if not user_id: return web.json_response({"error": "No ID"}, status=400)
    cursor.execute("SELECT xp FROM users WHERE user_id = ?", (user_id,))
    user = cursor.fetchone()
    if user:
        new_xp = user[0] + 10
        cursor.execute("UPDATE users SET xp = ? WHERE user_id = ?", (new_xp, user_id))
        conn.commit()
        return web.json_response({"status": "ok", "bonus": 10})
    return web.json_response({"error": "User not found"}, status=404)

# НОВОЕ: Выдача очков по промокоду
async def handle_restore(request):
    user_id = request.query.get('id')
    code = request.query.get('code')
    
    if not user_id or not code:
        return web.json_response({"error": "Missing data"}, status=400)
        
    # ТВОЙ СЕКРЕТНЫЙ КОД (можешь поменять на любой)
    if code == "BOOST666": 
        bonus_xp = 100 # Сколько очков дать
        bonus_msg = 50 # Сколько сообщений дать
        
        cursor.execute("SELECT count, xp FROM users WHERE user_id = ?", (user_id,))
        user = cursor.fetchone()
        
        if user:
            new_count = user[0] + bonus_msg
            new_xp = user[1] + bonus_xp
            cursor.execute("UPDATE users SET count = ?, xp = ? WHERE user_id = ?", (new_count, new_xp, user_id))
            conn.commit()
            return web.json_response({"status": "ok", "added_xp": bonus_xp, "added_msg": bonus_msg})
        else:
            return web.json_response({"error": "User not found"}, status=404)
    else:
        return web.json_response({"error": "Invalid code"}, status=403)

@web.middleware
async def cors_middleware(request, handler):
    if request.method == 'OPTIONS': response = web.Response()
    else: response = await handler(request)
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Methods'] = 'GET, OPTIONS'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
    return response

async def start_server():
    app = web.Application(middlewares=[cors_middleware])
    app.router.add_get('/api/get_user', handle_get_user)
    app.router.add_get('/api/find_user', handle_find_user)
    app.router.add_get('/api/top', handle_top)
    app.router.add_get('/api/give_bonus', handle_give_bonus)
    app.router.add_get('/api/restore', handle_restore) # Новый маршрут
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, '0.0.0.0', 8080)
    await site.start()
    print("Сервер для сайта запущен на порту 8080!")

async def main():
    print("Бот запущен! Считаю сообщения!")
    await asyncio.gather(dp.start_polling(bot), start_server())

if __name__ == "__main__":
    asyncio.run(main())
