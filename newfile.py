import discord
from discord.ext import commands
import time
import random
import re
import os

TOKEN = os.getenv("TOKEN")
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=("Y"), intents=intents)

@bot.event
async def on_ready():
    print("Bot actived")

import json
@bot.command()
async def ping(ctx):
    await ctx.send("kêu cmm à")
def load_money():
    try:
        with open("money.json","r") as f:
            return json.load(f)
    except:
        return {}

def save_money(data):
    with open("money.json","w") as f:
        json.dump(data,f)

@bot.command()
async def crytal(ctx):
    data = load_money()
    user = str(ctx.author.id)

    if user not in data:
        data[user] = {
                "money": 0,
                "last_daily": 0
        }
        save_money(data)

    await ctx.send(f"Bạn có {data[user]['money']} <:crystal:1514853946655637615>")
    
@bot.command()
async def test(ctx):
    await ctx.send("ok")
    
@bot.command()
async def give(ctx, member: discord.Member, amount: int):
    data = load_money()

    user = str(ctx.author.id)
    target = str(member.id)

    if user not in data:
        data[user] = {
                "money": 0,
                "last_daily": 0
    }

    if target not in data:
        data[target] = {
                "money": 0,
                "last_daily": 0
    }

    if amount <= 0:
        await ctx.send("Số crytal không hợp lệ <:chiu_day:1514856878625132554>")
        return

    if data[user]["money"] < amount:
        await ctx.send("Bạn không đủ đá <:Natie_Kekw:1514855436652908584>")
        return

    data[user]["money"] -= amount
    data[target]["money"] += amount

    save_money(data)

    await ctx.send(
        f"{ctx.author.mention} đã chuyển {amount} <:crystal:1514853946655637615> cho {member.mention} "
    )

MY_ID = 1428000422307561492 

@bot.command()
async def addmoney(ctx, member: discord.Member, amount: int):

    # 🔒 quyền
    if ctx.author.id != MY_ID:
        await ctx.send(" ai cho m sài lệnh này")
        return

    # ❌ chặn số âm
    if amount <= 0:
        await ctx.send("số phải lớn hơn 0")
        return

    data = load_money()
    user = str(member.id)

    if user not in data:
        data[user] = {
            "money": 0,
            "last_daily": 0
        }

    data[user]["money"] += amount
    save_money(data)

    await ctx.send(
        f" # Đã thêm {amount} <:crystal:1514853946655637615> cho {member.mention}"
    )

@bot.command()
async def daily(ctx):
    user = str(ctx.author.id)
    data = load_money()

    now = time.time()

    if user not in data:
        data[user] = {"money": 0, "last_daily": 0}

    last = data[user]["last_daily"]

    if now - last < 86400:
        await ctx.send(" # m đã nhận daily rồi! Vác dái sài lệnh lại sau 24h nhé <a:stand:1477889271330377859>")
        return

    reward = random.randint(100,300)

    data[user]["money"] += reward
    data[user]["last_daily"] = now

    save_money(data)

    await ctx.send(f" # {ctx.author.mention} nhận {reward} <:crystal:1514853946655637615> từ daily!")

current_word = None
used_words = set()

# check hợp lệ (chỉ chữ + dấu cách)
def hop_le(word):
    return re.fullmatch(r"[a-zA-Zà-ỹÀ-Ỹ\s]+", word) is not None


@bot.command()
async def nt(ctx, *, word):
    global current_word, used_words

    word = word.lower().strip()
    word = re.sub(r"\s+", " ", word)  # gộp nhiều space

    # ít nhất 2 từ
    if len(word.split()) != 2:
        await ctx.send("cmm, 2 từ mới hợp lệ <:tuc_gian:1514882055698382918>")
        return

    # check ký tự rác
    if not hop_le(word):
        await ctx.send("Từ không đúng (chỉ được chữ cái)")
        return

    # chống lặp
    if word in used_words:
        await ctx.send("cút nha, từ này có thk tày nào đó sài rồi")
        return

    # start game
    if current_word is None:
        current_word = word
        used_words.add(word)
        await ctx.send(f' Bắt đầu với từ "{word}"')
        return

    last_word = current_word.split()[-1].lower()
    first_word = word.split()[0].lower()

    # check nối từ
    if first_word != last_word:
        await ctx.send(
            f'dm m nha <:tuc_gian:1514882055698382918>, Từ phải bắt đầu bằng "{last_word}"'
        )
        return

    current_word = word
    used_words.add(word)

    await ctx.send("ok đúng rồi <:like:1514882408036438088>")


@bot.command()
async def resetnt(ctx):
    global current_word, used_words

    current_word = None
    used_words.clear()

    await ctx.send(" <:urara:1514917449735077948> Đã reset trò chơi nối từ")

@bot.command()
async def cuatu(ctx):
    if current_word is None:
        await ctx.send("Chưa có từ nào cả")
    else:
        await ctx.send(f"📌 Từ hiện tại: **{current_word}**")
bot.run(TOKEN)