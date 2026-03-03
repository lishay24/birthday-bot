import discord
from discord.ext import commands
from discord import app_commands, ui
import difflib
import random

# ================= CONFIG =================
TOKEN = "YOUR_BOT_TOKEN_HERE"

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)
tree = bot.tree

# ================= QUESTIONS =================
QUESTIONS = [
    {
        "q": "Name five people who chat the most in Gray Ka Adda’s GENERAL channel",
        "a": {"Gray": 30, "Alishay": 25, "Nok": 20, "ST": 15, "Zahra": 10},
        "syn": {
            "grey": "Gray", "grayy": "Gray",
            "alishay": "Alishay", "lisha": "Alishay", "alisha": "Alishay", "alishayy": "Alishay", "lishayy": "Alishay",
            "prabhat": "Nok", "nok": "Nok",
            "st.": "ST",
            "zehra": "Zahra"
        }
    },
    {
        "q": "Name five most loved people on DC",
        "a": {"Gray": 25, "Flutterwings": 25, "Lishay": 20, "Sumo": 20, "aadi": 10},
        "syn": {
            "grey": "Gray", "grayy": "Gray",
            "flutter": "Flutterwings", "flutty": "Flutterwings", "flutty di": "Flutterwings", "flutteredwings": "Flutterwings",
            "alishay": "Lishay", "lisha": "Lishay", "alisha": "Lishay", "alishayy": "Lishay", "lishayy": "Lishay",
            "sumaiya": "Sumo", "mother": "Sumo", "unicorn": "Sumo",
            "stew": "aadi", "aadi": "aadi"
        }
    },
    {
        "q": "Name five people who are most likely to leak screenshots",
        "a": {"aadi": 30, "vagg": 25, "ST": 20, "Nok": 20, "Fate": 10},
        "syn": {
            "st.": "ST",
            "vag": "vagg", "mr.vag": "vagg", "mr.vagg": "vagg", "vaggnesh": "vagg",
            "aadi": "aadi", "stew": "aadi",
            "prabhat": "Nok", "nok": "Nok",
            "fateh": "Fate"
        }
    },
    {
        "q": "Name five people whom most of the people here can trust with their secrets",
        "a": {"Gray": 30, "Flutter": 25, "Lishay": 19, "Sumo": 13, "Butterfly": 13},
        "syn": {
            "grey": "Gray", "grayy": "Gray",
            "flutter": "Flutter", "flutty": "Flutter", "flutty di": "Flutter", "flutteredwings": "Flutter",
            "alishay": "Lishay", "lisha": "Lishay", "alisha": "Lishay", "alishayy": "Lishay", "lishayy": "Lishay",
            "sumaiya": "Sumo", "mother": "Sumo", "unicorn": "Sumo",
            "butter": "Butterfly", "fly": "Butterfly",
            "stew": "aadi"
        }
    },
    {
        "q": "Name five things Gray is best at",
        "a": {"Singing": 25, "Keeping everyone together": 25, "Managing": 20, "Comforting others": 15, "Editing": 15},
        "syn": {
            "sing": "Singing", "voice": "Singing",
            "bringing everyone together": "Keeping everyone together", "bringing eveyone together": "Keeping everyone together",
            "hosting": "Managing", "planning birthdays": "Managing", "manage": "Managing",
            "comforting": "Comforting others",
            "editing": "Editing", "video creating": "Editing"
        }
    }
]

servers = {}

def init_server_state(guild_id):
    servers[guild_id] = {
        "host_id": None,
        "game_active": False,
        "teams": {"A": [], "B": []},
        "scores": {"A": 0, "B": 0},
        "round_no": -1,
        "question_order": random.sample(range(len(QUESTIONS)), len(QUESTIONS)),
        "control_team": None,
        "playing_team": None,
        "player_index": 0,
        "current_player": None,
        "strikes": 0,
        "steal_mode": False,
        "faceoff_answers": {},
        "used_faceoff_players": {"A": set(), "B": set()},
        "current_question": None,
        "revealed": {}
    }

def normalize(t): return t.lower().strip()

def fuzzy_match(ans, answers, syn):
    ans = normalize(ans)
    if ans in syn: return syn[ans]
    for key in answers:
        if ans in key.lower() or key.lower() in ans: return key
    close = difflib.get_close_matches(ans, answers, cutoff=0.55)
    return close[0] if close else None

def team_of(server, uid):
    if uid in server["teams"]["A"]: return "A"
    if uid in server["teams"]["B"]: return "B"
    return None

@bot.event
async def on_ready():
    await tree.sync()
    print("Server Feud online!")

bot.run(TOKEN)
