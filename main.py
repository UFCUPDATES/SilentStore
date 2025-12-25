import asyncio
import os
import uuid
from pyrogram import Client, filters, idle
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery, InputMediaPhoto
from motor.motor_asyncio import AsyncIOMotorClient

# --- CONFIGURATION ---
API_ID = 25609334
API_HASH = "ad0ff353206ea1ebce1ab8bfca9f3f7b"
BOT_TOKEN = "8210115470:AAFTcOnNUFj--fz2XVoYiLpJMd0ttgOlnO4"

# ⚠️ Apni MongoDB URL yahan dalein
MONGO_URL = "mongodb+srv://bsdk:betichod@cluster0.fgj1r9z.mongodb.net/?retryWrites=true&w=majority" 

# ⚠️ OWNER ID
OWNER_ID = 8217013403

# Default Fallback Values
DEFAULT_UPI = "the.luckyxrajakumar@fam"
DEFAULT_QR = "https://files.catbox.moe/waawkz.jpg" 
DEFAULT_START_IMG = "https://files.catbox.moe/8ietvv.jpg"
DEFAULT_BTN_TEXT = "🛒 Browse Store"

# Text Templates
DEFAULT_START_TEXT = (
    "Hey, **{name}**\n\n"
    "🌟 **Welcome to Silent Official Store!**\n"
    "💳 Securely make payments using UPI!\n\n"
    "👇 **Click below to explore:**"
)

DEFAULT_CHANNEL_TEMPLATE = (
    "✅ **Verified Purchase!**\n\n"
    "🛒 Item: {item}\n"
    "📅 Plan: {plan}\n"
    "💰 Price: {price}\n\n"
    "🤖 **Buy via:** @{bot_username}"
)

# --- DATABASE CONNECTION ---
mongo_client = AsyncIOMotorClient(MONGO_URL)
db = mongo_client["SilentStoreDB"]
col_services = db["services_data"]
col_drama = db["drama_data"]
col_settings = db["settings_data"]
col_users = db["users_list"]

app = Client("SilentStore", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# --- MEMORY & STATES ---
USER_STATE = {}
SERVICES = {} 
DRAMA_APPS = {}
SETTINGS = {}
ADMIN_LIST = [OWNER_ID]

# Steps
ST_PHOTO = 1       
ST_UTR = 2         
ST_WAIT_EMAIL = 3  
ST_WAIT_NUM = 4    
ST_WAIT_OTP = 5    
ST_ADMIN_TXT = 6   

# Admin Edit States
ST_EDIT_INPUT = 10
ST_ADD_PLAN_LABEL = 11
ST_ADD_PLAN_PRICE = 12
ST_EDIT_SETTING_TEXT = 13 
ST_ADD_SRV_NAME = 20
ST_ADD_SRV_TYPE = 21
ST_ADD_SRV_DESC = 22
ST_BROADCAST = 30 
ST_SET_IMAGE = 40 
ST_EDIT_CHANNEL_TEMPLATE = 50 

# Drama Edit States
ST_ADD_DRAMA_NAME = 60
ST_ADD_DRAMA_PLAN_LABEL = 61
ST_ADD_DRAMA_PLAN_PRICE = 62
ST_EDIT_DRAMA_INPUT = 63

# Admin Hosted OTP States
ST_ADMIN_GIVE_NUM = 7  
ST_ADMIN_GIVE_OTP = 8  

# --- DEFAULT TEXT ---
DESC_OTP = "• Activation via Mobile Number & OTP.\n• 100% Secure & Trusted."
DESC_INVITE = "• Subscription activated on your Email.\n• We will send an invite link."
DESC_IDPASS = "• We will provide Email & Password.\n• Login and enjoy."
DESC_HOTSTAR_PREM = (
    "• **We Provide the Number:** Admin will send you a registered Mobile Number.\n"
    "• **Easy Login:** Just enter that number in your App & request OTP here.\n"
    "• **Instant Access:** We give you the code, and you start watching! 🍿"
)

# --- FULL SERVICE LIST (Kuch bhi delete nahi kiya) ---
DEFAULT_SERVICES_LIST = {
    # Hotstar
    "hotstar_super": { "name": "Hotstar Super", "type": "otp", "desc": DESC_OTP, "plans": [{"id": "sup_1m", "label": "1 Month", "price": 60}]},
    "hotstar_prem": { "name": "Hotstar Premium", "type": "admin_otp", "desc": DESC_HOTSTAR_PREM, "plans": [{"id": "prem_1m", "label": "1 Month", "price": 79}, {"id": "prem_3m", "label": "3 Months", "price": 199}]},
    
    # Entertainment
    "sonyliv": { "name": "SonyLIV Premium", "type": "otp", "desc": DESC_OTP, "plans": [{"id": "1m", "label": "1 Month", "price": 60}]},
    "zee5": { "name": "Zee5 Premium", "type": "otp", "desc": DESC_OTP, "plans": [{"id": "1y", "label": "1 Year", "price": 199}]},
    "appletv": { "name": "Apple Tv", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 399}]},
    "prime": { "name": "Prime Video", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 49}]},
    "yt_prem": { "name": "YouTube Premium", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 29}]},
    "crunchyroll": { "name": "Crunchyroll", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 49}, {"id": "3m", "label": "3 Month", "price": 99}, {"id": "6m", "label": "6 Month", "price": 149}, {"id": "12m", "label": "12 Month", "price": 199}]},
    "times_prime": { "name": "Times Prime", "type": "otp", "desc": DESC_OTP, "plans": [{"id": "1y", "label": "1 Year", "price": 199}]},

    # Productivity / AI
    "canva": { "name": "Canva Premium", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 25}, {"id": "3m", "label": "3 Month", "price": 50}, {"id": "6m", "label": "6 Month", "price": 75}, {"id": "12m", "label": "12 Month", "price": 100}]},
    "gemini": { "name": "Gemini AI", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 35}]},
    "google_ultra": { "name": "Google AI Ultra", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 999}]},
    "gemini_pro": { "name": "Gemini Pro Full", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 99}]},
    "chatgpt": { "name": "ChatGpt", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 149}]},
    "google_one": { "name": "Google One", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 49}]},
    "ms365": { "name": "Microsoft 365", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "life", "label": "Lifetime", "price": 499}]},
    "adobe": { "name": "Adobe Creative Cloud", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 499}]},

    # Tools / VPN / Music
    "coursera": { "name": "Coursera Plus", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1y", "label": "1 Year", "price": 1299}]},
    "apple_music": { "name": "Apple Music", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "6m", "label": "6 Months", "price": 399}]},
    "linkedin": { "name": "LinkedIn Career", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "6m", "label": "6 Months", "price": 299}]},
    "capcut": { "name": "CapCut Pro", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 299}]},
    "proton": { "name": "Proton VPN", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 299}]},
    "surfshark": { "name": "Surfshark VPN", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 69}]},
    "octohide": { "name": "Octohide VPN", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 59}]},
    "duolingo": { "name": "Duolingo (Super)", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1y", "label": "1 Year", "price": 799}]}
}

# --- DRAMA APPS (With Plans) ---
DEFAULT_DRAMA_APPS = {
    "quicktv": {
        "name": "Quick TV", 
        "plans": [{"id": "life", "label": "Lifetime", "price": 139}]
    },
    "kukutv": {
        "name": "Kuku TV", 
        "plans": [{"id": "life", "label": "Lifetime", "price": 139}]
    },
    "dash": {
        "name": "Dash Reels", 
        "plans": [{"id": "life", "label": "Lifetime", "price": 139}]
    }
}

DEFAULT_SETTINGS = {
    "terms": "📜 **Terms of Service**\n\n1. No Refunds after delivery.\n2. Order processing takes 10-30 mins.",
    "help": "🆘 **Help & Support**\n\nContact Admin for support.",
    "contact": f"📞 **Contact Us**\n\n• Owner: @YourUsername",
    "maintenance": False,
    "banned_users": [],
    "admins": [OWNER_ID],
    "start_image": DEFAULT_START_IMG,
    "qr_image": DEFAULT_QR,
    "upi_id": DEFAULT_UPI,
    "start_btn_text": DEFAULT_BTN_TEXT,
    "proof_channel": None,
    "channel_template": DEFAULT_CHANNEL_TEMPLATE,
    "start_text": DEFAULT_START_TEXT,
    "btn1_text": "📢 Join Channel",
    "btn1_url": "https://t.me/",
    "btn2_text": "💬 Support Group",
    "btn2_url": "https://t.me/"
}

# --- DB HELPERS ---
async def save_services_to_db(data):
    await col_services.update_one({"_id": "main_store"}, {"$set": {"data": data}}, upsert=True)

async def save_drama_to_db(data):
    await col_drama.update_one({"_id": "drama_store"}, {"$set": {"data": data}}, upsert=True)

async def save_settings_to_db(data):
    global ADMIN_LIST
    await col_settings.update_one({"_id": "site_settings"}, {"$set": {"data": data}}, upsert=True)
    ADMIN_LIST = data.get("admins", [OWNER_ID])

async def add_user_to_db(user_id):
    await col_users.update_one({"_id": user_id}, {"$set": {"active": True}}, upsert=True)

async def get_total_users():
    return await col_users.count_documents({})

# --- KEYBOARDS ---
def get_start_keyboard():
    btn_txt = SETTINGS.get("start_btn_text", DEFAULT_BTN_TEXT)
    b1_txt = SETTINGS.get("btn1_text", "📢 Channel")
    b1_url = SETTINGS.get("btn1_url", "https://t.me/")
    b2_txt = SETTINGS.get("btn2_text", "💬 Group")
    b2_url = SETTINGS.get("btn2_url", "https://t.me/")

    return InlineKeyboardMarkup([
        [InlineKeyboardButton(btn_txt, callback_data="open_shop")],
        [InlineKeyboardButton("📋 Terms of Service", callback_data="terms")],
        [InlineKeyboardButton("📞 Contact", callback_data="contact"), InlineKeyboardButton("🆘 Help", callback_data="help")],
        [InlineKeyboardButton(b1_txt, url=b1_url), InlineKeyboardButton(b2_txt, url=b2_url)]
    ])

def get_main_shop_keyboard():
    buttons = [[InlineKeyboardButton("🎬 Short Drama Apps 📂", callback_data="open_drama")]]
    all_keys = list(SERVICES.keys())
    for i in range(0, len(all_keys), 2):
        row = []
        k1 = all_keys[i]
        name1 = SERVICES[k1]["name"]
        row.append(InlineKeyboardButton(name1, callback_data=f"srv|{k1}"))
        if i + 1 < len(all_keys):
            key2 = all_keys[i+1]
            row.append(InlineKeyboardButton(SERVICES[key2]["name"], callback_data=f"srv|{key2}"))
        buttons.append(row)
    buttons.append([InlineKeyboardButton("🔙 Back to Main Menu", callback_data="main_menu")])
    return InlineKeyboardMarkup(buttons)

def get_drama_keyboard():
    btns = []
    # Dynamic Drama Apps
    all_keys = list(DRAMA_APPS.keys())
    for i in range(0, len(all_keys), 2):
        row = []
        k1 = all_keys[i]
        name1 = DRAMA_APPS[k1]["name"]
        row.append(InlineKeyboardButton(name1, callback_data=f"drm_srv|{k1}"))
        if i + 1 < len(all_keys):
            k2 = all_keys[i+1]
            name2 = DRAMA_APPS[k2]["name"]
            row.append(InlineKeyboardButton(name2, callback_data=f"drm_srv|{k2}"))
        btns.append(row)
        
    btns.append([InlineKeyboardButton("🔙 Back to Store", callback_data="open_shop")])
    return InlineKeyboardMarkup(btns)

def get_admin_dashboard():
    m_text = "🟢 Maint: OFF" if not SETTINGS.get("maintenance") else "🔴 Maint: ON"
    btns = [
        [InlineKeyboardButton("➕ Add Service", callback_data="add_service"), InlineKeyboardButton("🎬 Manage Drama", callback_data="manage_drama")],
        [InlineKeyboardButton("⚙️ Website Settings", callback_data="edit_settings")],
        [InlineKeyboardButton("📢 Broadcast", callback_data="broadcast_msg"), InlineKeyboardButton(m_text, callback_data="toggle_maint")]
    ]
    service_rows = []
    keys = list(SERVICES.keys())
    for i in range(0, len(keys), 2):
        row = []
        k1 = keys[i]
        row.append(InlineKeyboardButton(f"✏️ {SERVICES[k1]['name']}", callback_data=f"edit|{k1}"))
        if i+1 < len(keys):
            k2 = keys[i+1]
            row.append(InlineKeyboardButton(f"✏️ {SERVICES[k2]['name']}", callback_data=f"edit|{k2}"))
        service_rows.append(row)
    return InlineKeyboardMarkup(btns + service_rows)

# --- ADMIN COMMANDS ---
@app.on_message(filters.command("id"))
async def show_id(client, message):
    await message.reply(f"🆔 **Your User ID:** `{message.from_user.id}`")

@app.on_message(filters.command("addadmin") & filters.user(OWNER_ID))
async def add_admin_cmd(client, message):
    try:
        if len(message.command) < 2: return await message.reply("Usage: `/addadmin 123`")
        new_id = int(message.command[1])
        current_admins = SETTINGS.get("admins", [OWNER_ID])
        if new_id not in current_admins:
            current_admins.append(new_id)
            SETTINGS["admins"] = current_admins
            await save_settings_to_db(SETTINGS)
            await message.reply(f"✅ User `{new_id}` is now Admin.")
    except: pass

@app.on_message(filters.command("deladmin") & filters.user(OWNER_ID))
async def del_admin_cmd(client, message):
    try:
        target_id = int(message.command[1])
        if target_id == OWNER_ID: return await message.reply("❌ Cannot remove Owner.")
        current_admins = SETTINGS.get("admins", [OWNER_ID])
        if target_id in current_admins:
            current_admins.remove(target_id)
            SETTINGS["admins"] = current_admins
            await save_settings_to_db(SETTINGS)
            await message.reply(f"✅ User `{target_id}` removed from Admin.")
    except: pass

@app.on_message(filters.command("admins") & filters.user(OWNER_ID))
async def list_admins(client, message):
    txt = "👮‍♂️ **Admins:**\n" + "\n".join([f"`{a}`" for a in SETTINGS.get("admins", [])])
    await message.reply(txt)

# --- GENERAL COMMANDS ---
@app.on_message(filters.command("start"))
async def start(client, message):
    uid = message.from_user.id
    if uid in SETTINGS.get("banned_users", []): return 
    await add_user_to_db(uid) 
    if SETTINGS.get("maintenance") and uid not in ADMIN_LIST:
        await message.reply("🚧 **Store Closed for Maintenance.**")
        return
    
    start_img = SETTINGS.get("start_image", DEFAULT_START_IMG)
    raw_text = SETTINGS.get("start_text", DEFAULT_START_TEXT)
    final_text = raw_text.replace("{name}", message.from_user.first_name).replace("{mention}", message.from_user.mention)

    try:
        await message.reply_photo(start_img, caption=final_text, reply_markup=get_start_keyboard())
    except:
        await message.reply_photo(DEFAULT_START_IMG, caption=final_text, reply_markup=get_start_keyboard())

@app.on_message(filters.command("admin"))
async def admin_panel_cmd(client, message):
    if message.from_user.id not in ADMIN_LIST: return
    users = await get_total_users()
    await message.reply_text(f"🛠 **Admin Dashboard**\n👥 Total Users: `{users}`", reply_markup=get_admin_dashboard())

@app.on_message(filters.command("ban"))
async def ban_user(client, message):
    if message.from_user.id not in ADMIN_LIST: return
    try:
        target_id = int(message.command[1])
        if target_id in ADMIN_LIST: return
        banned = SETTINGS.get("banned_users", [])
        if target_id not in banned:
            banned.append(target_id)
            SETTINGS["banned_users"] = banned
            await save_settings_to_db(SETTINGS)
            await message.reply(f"🚫 Banned `{target_id}`")
    except: pass

@app.on_message(filters.command("unban"))
async def unban_user(client, message):
    if message.from_user.id not in ADMIN_LIST: return
    try:
        target_id = int(message.command[1])
        banned = SETTINGS.get("banned_users", [])
        if target_id in banned:
            banned.remove(target_id)
            SETTINGS["banned_users"] = banned
            await save_settings_to_db(SETTINGS)
            await message.reply(f"✅ Unbanned `{target_id}`")
    except: pass

# --- CALLBACKS ---
@app.on_callback_query()
async def callbacks(client, callback: CallbackQuery):
    data = callback.data
    uid = callback.from_user.id
    
    if uid not in ADMIN_LIST:
        if uid in SETTINGS.get("banned_users", []):
            await callback.answer("🚫 Banned.", show_alert=True)
            return
        if SETTINGS.get("maintenance"):
            await callback.answer("🚧 Store Closed.", show_alert=True)
            return

    # --- GENERAL ---
    if data == "main_menu":
        start_img = SETTINGS.get("start_image", DEFAULT_START_IMG)
        raw_text = SETTINGS.get("start_text", DEFAULT_START_TEXT)
        final_text = raw_text.replace("{name}", callback.from_user.first_name).replace("{mention}", callback.from_user.mention)
        try: await callback.message.edit_media(InputMediaPhoto(start_img, caption=final_text), reply_markup=get_start_keyboard())
        except: 
            await callback.message.delete()
            await client.send_photo(uid, start_img, caption=final_text, reply_markup=get_start_keyboard())

    elif data == "open_shop":
        await callback.message.edit_caption("🛒 **Silent Store**\nSelect a service below:", reply_markup=get_main_shop_keyboard())
    elif data == "open_drama":
        await callback.message.edit_caption("📂 **Short Drama Apps**\n\nSelect an app to purchase:", reply_markup=get_drama_keyboard())
    elif data in ["terms", "help", "contact"]:
        text = SETTINGS.get(data, "Not Set")
        await callback.answer(text, show_alert=True)

    # --- ADMIN ---
    if uid in ADMIN_LIST:
        if data == "toggle_maint":
            curr = SETTINGS.get("maintenance", False)
            SETTINGS["maintenance"] = not curr
            await save_settings_to_db(SETTINGS)
            await callback.message.edit_reply_markup(get_admin_dashboard())
            return

        # --- DRAMA MANAGEMENT ---
        elif data == "manage_drama":
            btns = [[InlineKeyboardButton("➕ Add Drama App", callback_data="add_drama")]]
            for k, v in DRAMA_APPS.items():
                btns.append([
                    InlineKeyboardButton(f"✏️ {v['name']}", callback_data=f"ed_drama|{k}")
                ])
            btns.append([InlineKeyboardButton("🔙 Back", callback_data="adm_back")])
            await callback.message.edit_text("🎬 **Manage Drama Apps**", reply_markup=InlineKeyboardMarkup(btns))
            return

        elif data == "add_drama":
            USER_STATE[uid] = {"step": ST_ADD_DRAMA_NAME}
            await callback.message.edit_text("✍️ **Enter App Name:**\n(e.g. Pocket FM)", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))
            return

        elif data.startswith("ed_drama|"):
            key = data.split("|")[1]
            if key not in DRAMA_APPS: return
            
            btns = [
                [InlineKeyboardButton("✏️ Name", callback_data=f"ed_dfield|{key}|name")],
                [InlineKeyboardButton("➕ Add Plan", callback_data=f"add_dplan|{key}")]
            ]
            for plan in DRAMA_APPS[key]["plans"]:
                btns.append([InlineKeyboardButton(f"🗑 Del: {plan['label']} (₹{plan['price']})", callback_data=f"del_dplan|{key}|{plan['id']}")])
            
            btns.append([InlineKeyboardButton("🗑 DELETE APP", callback_data=f"del_drama|{key}")])
            btns.append([InlineKeyboardButton("🔙 Back", callback_data="manage_drama")])
            
            await callback.message.edit_text(f"🎬 **Editing:** {DRAMA_APPS[key]['name']}", reply_markup=InlineKeyboardMarkup(btns))
            return

        elif data.startswith("ed_dfield|"):
            _, key, field = data.split("|")
            USER_STATE[uid] = {"step": ST_EDIT_DRAMA_INPUT, "key": key, "field": field}
            await callback.message.edit_text(f"✍️ **Enter New {field}:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))
            return

        elif data.startswith("add_dplan|"):
            key = data.split("|")[1]
            USER_STATE[uid] = {"step": ST_ADD_DRAMA_PLAN_LABEL, "key": key}
            await callback.message.edit_text("✍️ **Enter Plan Name:**\n(e.g. 1 Month)", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))
            return

        elif data.startswith("del_dplan|"):
            _, key, plan_id = data.split("|")
            DRAMA_APPS[key]["plans"] = [p for p in DRAMA_APPS[key]["plans"] if p["id"] != plan_id]
            await save_drama_to_db(DRAMA_APPS)
            await callback.answer("Plan Deleted", show_alert=True)
            # Redirect back to edit
            new_data = f"ed_drama|{key}"
            callback.data = new_data 
            await callbacks(client, callback)
            return

        elif data.startswith("del_drama|"):
            key = data.split("|")[1]
            if key in DRAMA_APPS:
                del DRAMA_APPS[key]
                await save_drama_to_db(DRAMA_APPS)
                await callback.answer("Deleted", show_alert=True)
                await callback.message.edit_text("✅ Deleted.", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="manage_drama")]]))
            return

        # --- OTHER ADMIN FUNCS ---
        elif data == "broadcast_msg":
            USER_STATE[uid] = {"step": ST_BROADCAST}
            await callback.message.edit_text("📢 **Send Message to Broadcast:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))
            return

        elif data == "edit_settings":
            btns = [
                [InlineKeyboardButton("Terms", callback_data="ed_set|terms"), InlineKeyboardButton("Help", callback_data="ed_set|help")],
                [InlineKeyboardButton("Contact", callback_data="ed_set|contact"), InlineKeyboardButton("Set UPI", callback_data="ed_set|upi_id")],
                [InlineKeyboardButton("Btn Name", callback_data="ed_set|start_btn_text"), InlineKeyboardButton("Channel ID", callback_data="ed_set|proof_channel")],
                [InlineKeyboardButton("📝 Start Text", callback_data="ed_set|start_text"), InlineKeyboardButton("📝 Channel Template", callback_data="ed_set|channel_template")], 
                [InlineKeyboardButton("Btn 1 Name", callback_data="ed_set|btn1_text"), InlineKeyboardButton("Btn 1 URL", callback_data="ed_set|btn1_url")],
                [InlineKeyboardButton("Btn 2 Name", callback_data="ed_set|btn2_text"), InlineKeyboardButton("Btn 2 URL", callback_data="ed_set|btn2_url")],
                [InlineKeyboardButton("Start Image", callback_data="set_img|start_image"), InlineKeyboardButton("QR Image", callback_data="set_img|qr_image")],
                [InlineKeyboardButton("🔙 Back", callback_data="adm_back")]
            ]
            await callback.message.edit_text("⚙️ **Settings**", reply_markup=InlineKeyboardMarkup(btns))
            return

        elif data.startswith("set_img|"):
            key = data.split("|")[1]
            USER_STATE[uid] = {"step": ST_SET_IMAGE, "key": key}
            await callback.message.edit_text("📸 **Send New Photo Now:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))
            return

        elif data.startswith("ed_set|"):
            key = data.split("|")[1]
            if key == "channel_template":
                USER_STATE[uid] = {"step": ST_EDIT_CHANNEL_TEMPLATE}
                txt = "📝 **Edit Channel Template**\nVariables: `{item}`, `{plan}`, `{price}`, `{bot_username}`\n👇 Send new template:"
                await callback.message.edit_text(txt, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))
            elif key == "start_text":
                USER_STATE[uid] = {"step": ST_EDIT_SETTING_TEXT, "key": key}
                txt = "📝 **Edit Start Text**\nVariables: `{name}`, `{mention}`\n👇 Send new text:"
                await callback.message.edit_text(txt, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))
            else:
                USER_STATE[uid] = {"step": ST_EDIT_SETTING_TEXT, "key": key}
                curr = SETTINGS.get(key, "Not Set")
                await callback.message.edit_text(f"✍️ **Editing: {key}**\n\nCurrent: `{curr}`\n\n👇 **Send New Value:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))
            return

        elif data == "add_service":
            USER_STATE[uid] = {"step": ST_ADD_SRV_NAME}
            await callback.message.edit_text("✍️ **Enter Service Name:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))
            return

        elif data.startswith("sel_type|"):
            srv_type = data.split("|")[1]
            USER_STATE[uid]["type"] = srv_type
            USER_STATE[uid]["step"] = ST_ADD_SRV_DESC
            await callback.message.edit_text("✍️ **Enter Description:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))
            return

        elif data.startswith("edit|"):
            key = data.split("|")[1]
            if key not in SERVICES:
                await callback.answer("Not found", show_alert=True)
                return
            srv = SERVICES[key]
            btns = [
                [InlineKeyboardButton(f"✏️ Name", callback_data=f"ed_field|{key}|name"), InlineKeyboardButton(f"📝 Desc", callback_data=f"ed_field|{key}|desc")],
                [InlineKeyboardButton("➕ Add Plan", callback_data=f"add_plan|{key}")]
            ]
            for plan in srv["plans"]:
                btns.append([InlineKeyboardButton(f"🗑 Del: {plan['label']} (₹{plan['price']})", callback_data=f"del_plan|{key}|{plan['id']}")])
            btns.append([InlineKeyboardButton("🗑 DELETE SERVICE", callback_data=f"del_srv|{key}")])
            btns.append([InlineKeyboardButton("🔙 Back", callback_data="adm_back")])
            await callback.message.edit_text(f"🔧 **Editing:** {srv['name']}", reply_markup=InlineKeyboardMarkup(btns))
            return

        elif data == "adm_back":
            await callback.message.edit_text("🛠 **Admin Dashboard**", reply_markup=get_admin_dashboard())
            return

        elif data.startswith("ed_field|"):
            _, key, field = data.split("|")
            USER_STATE[uid] = {"step": ST_EDIT_INPUT, "key": key, "field": field}
            await callback.message.edit_text(f"✍️ **Enter New {field}:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))
            return

        elif data.startswith("del_srv|"):
            key = data.split("|")[1]
            if key in SERVICES:
                del SERVICES[key]
                await save_services_to_db(SERVICES)
                await callback.answer("Deleted", show_alert=True)
                await callback.message.edit_text("🗑 **Service Deleted.**", reply_markup=get_admin_dashboard())
            return

        elif data.startswith("add_plan|"):
            key = data.split("|")[1]
            USER_STATE[uid] = {"step": ST_ADD_PLAN_LABEL, "key": key}
            await callback.message.edit_text("✍️ **Enter Plan Name:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))
            return

        elif data.startswith("del_plan|"):
            _, key, plan_id = data.split("|")
            SERVICES[key]["plans"] = [p for p in SERVICES[key]["plans"] if p["id"] != plan_id]
            await save_services_to_db(SERVICES)
            # Refresh Menu Logic
            srv = SERVICES[key]
            btns = [[InlineKeyboardButton(f"✏️ Name", callback_data=f"ed_field|{key}|name"), InlineKeyboardButton(f"📝 Desc", callback_data=f"ed_field|{key}|desc")], [InlineKeyboardButton("➕ Add Plan", callback_data=f"add_plan|{key}")]]
            for plan in srv["plans"]: btns.append([InlineKeyboardButton(f"🗑 Del: {plan['label']} (₹{plan['price']})", callback_data=f"del_plan|{key}|{plan['id']}")])
            btns.append([InlineKeyboardButton("🗑 DELETE SERVICE", callback_data=f"del_srv|{key}")])
            btns.append([InlineKeyboardButton("🔙 Back", callback_data="adm_back")])
            await callback.message.edit_text(f"🔧 **Editing:** {srv['name']}", reply_markup=InlineKeyboardMarkup(btns))
            await callback.answer("Deleted", show_alert=True)
            return

        elif data == "cancel_edit":
            if uid in USER_STATE: del USER_STATE[uid]
            await callback.message.edit_text("❌ Cancelled.", reply_markup=get_admin_dashboard())
            return

    # --- USER SERVICE ---
    if data.startswith("srv|"):
        key = data.split("|")[1]
        if key not in SERVICES:
             await callback.answer("Unavailable", show_alert=True)
             return
        srv = SERVICES[key]
        if not srv["plans"]:
             await callback.answer("Coming Soon", show_alert=True)
             return
        btns = []
        for plan in srv["plans"]:
            btns.append([InlineKeyboardButton(f"⏱ {plan['label']} - ₹{plan['price']}", callback_data=f"pay|{key}|{plan['id']}")])
        btns.append([InlineKeyboardButton("🔙 Back", callback_data="open_shop")])
        await callback.message.edit_caption(f"**{srv['name']}**\n\n{srv['desc']}\n\n👇 **Select duration:**", reply_markup=InlineKeyboardMarkup(btns))

    # --- DRAMA SERVICE CLICK (User) ---
    elif data.startswith("drm_srv|"):
        key = data.split("|")[1]
        if key not in DRAMA_APPS:
             await callback.answer("App Removed", show_alert=True)
             return
        drm = DRAMA_APPS[key]
        if not drm.get("plans"):
             await callback.answer("No plans available", show_alert=True)
             return
        btns = []
        for plan in drm["plans"]:
            btns.append([InlineKeyboardButton(f"⏱ {plan['label']} - ₹{plan['price']}", callback_data=f"pay|{key}|{plan['id']}")])
        btns.append([InlineKeyboardButton("🔙 Back", callback_data="open_drama")])
        await callback.message.edit_caption(f"**{drm['name']}**\n\nEnjoy premium content!\n\n👇 **Select Plan:**", reply_markup=InlineKeyboardMarkup(btns))

    elif data.startswith("pay|"):
        key = data.split("|")[1]
        plan_id = data.split("|")[2]
        
        # Check Services
        if key in SERVICES:
            srv = SERVICES[key]
            try: plan = next(p for p in srv["plans"] if p["id"] == plan_id)
            except: return await callback.answer("Plan Not Found", show_alert=True)
            name = srv["name"]
            price = plan["price"]
            label = plan["label"]
            srv_type = srv["type"]
        # Check Drama
        elif key in DRAMA_APPS:
            drm = DRAMA_APPS[key]
            try: plan = next(p for p in drm["plans"] if p["id"] == plan_id)
            except: return await callback.answer("Plan Not Found", show_alert=True)
            name = drm["name"]
            price = plan["price"]
            label = plan["label"]
            srv_type = "std" # Drama is usually std login
        else:
            return await callback.answer("Item Unavailable", show_alert=True)

        upi_val = SETTINGS.get("upi_id", DEFAULT_UPI)
        qr_img = SETTINGS.get("qr_image", DEFAULT_QR)
        
        text = (f"💳 **Place Your Order**\n\nService: **{name}**\nPlan: **{label}**\nAmount: **₹{price}**\nOrder ID: `SILENT{uid}X{plan_id}`\n\n⏰ Pay within 10 mins.\n👇 **Pay via UPI:**\n`{upi_val}`")
        USER_STATE[uid] = {"step": ST_PHOTO, "key": key, "plan_id": plan_id}
        btns = InlineKeyboardMarkup([[InlineKeyboardButton("✅ Submit Proof", callback_data="ask_proof")],[InlineKeyboardButton("🔙 Back", callback_data="open_shop")]])
        try: await callback.message.edit_media(InputMediaPhoto(qr_img, caption=text), reply_markup=btns)
        except: await callback.message.edit_media(InputMediaPhoto(DEFAULT_QR, caption=text), reply_markup=btns)

    elif data == "ask_proof":
        await callback.message.edit_caption("📸 **Upload Payment Screenshot**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel")]]))

    elif data == "cancel":
        if uid in USER_STATE: del USER_STATE[uid]
        await callback.message.delete()
        await client.send_message(uid, "❌ Cancelled.", reply_markup=get_start_keyboard())

    elif data.startswith("usr_req_otp"):
        await callback.answer("Requesting...", show_alert=False)
        for admin in ADMIN_LIST:
            try: await client.send_message(admin, f"🔔 **OTP REQ**\nUser: {callback.from_user.mention}", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Give OTP", callback_data=f"adm_give_otp|{uid}")]]))
            except: pass
        await callback.message.edit_text("⏳ **Waiting for OTP...**")

    # --- FULFILLMENT ---
    if uid in ADMIN_LIST and data.startswith("adm_"):
        if "|" not in data: return
        action = data.split("|")[0]
        try: target_uid = int(data.split("|")[1])
        except: return

        # --- AUTO POST TO CHANNEL (Custom Template) ---
        if action in ["adm_inv", "adm_std", "adm_otp", "adm_give_num"]:
            proof_channel = SETTINGS.get("proof_channel")
            if proof_channel:
                try:
                    orig_caption = callback.message.caption or ""
                    item_val = "Unknown"; plan_val = "Unknown"; price_val = "Unknown"
                    for line in orig_caption.split("\n"):
                        if "🛒" in line: item_val = line.split(":", 1)[1].strip()
                        if "📅" in line: plan_val = line.split(":", 1)[1].strip()
                        if "💰" in line: price_val = line.split(":", 1)[1].strip()

                    template = SETTINGS.get("channel_template", DEFAULT_CHANNEL_TEMPLATE)
                    final_caption = template.format(item=item_val, plan=plan_val, price=price_val, bot_username=app.me.username)
                    await client.copy_message(chat_id=int(proof_channel), from_chat_id=uid, message_id=callback.message.id, caption=final_caption)
                except Exception as e: print(f"Channel Error: {e}")

        if action == "adm_inv":
            await client.send_message(target_uid, "✅ **Order Completed!**\nInvite Sent.")
            await callback.edit_message_caption("✅ **Invite Sent.**")
        elif action == "adm_std":
            USER_STATE[uid] = {"step": ST_ADMIN_TXT, "target": target_uid}
            await callback.edit_message_caption("✍️ **Enter ID/Pass:**")
        elif action == "adm_otp": 
            await client.send_message(target_uid, "✅ **Accepted!**\nSend Mobile Number.")
            USER_STATE[target_uid] = {"step": ST_WAIT_NUM}
            await callback.edit_message_caption("⏳ **Waiting for Num...**")
        elif action == "adm_give_num": 
            USER_STATE[uid] = {"step": ST_ADMIN_GIVE_NUM, "target": target_uid}
            await callback.edit_message_caption("✍️ **Enter Mobile Num:**")
        elif action == "adm_give_otp": 
            USER_STATE[uid] = {"step": ST_ADMIN_GIVE_OTP, "target": target_uid}
            await client.send_message(uid, "✍️ **Enter OTP:**")
            await callback.answer()
        elif action == "adm_reqotp": 
            await client.send_message(target_uid, "🔔 **Send OTP.**")
            USER_STATE[target_uid] = {"step": ST_WAIT_OTP}
            await callback.edit_message_caption("⏳ **Waiting for OTP...**")
        elif action == "adm_rej":
            await client.send_message(target_uid, "❌ **Payment Rejected.**")
            await callback.edit_message_caption("❌ **Rejected.**")

# --- MESSAGES ---
@app.on_message(filters.photo | filters.text)
async def handle_msg(client, message):
    uid = message.from_user.id

    if uid in ADMIN_LIST and uid in USER_STATE:
        state = USER_STATE[uid]
        step = state.get("step")
        
        if step == ST_SET_IMAGE:
            if not message.photo: return await message.reply("⚠️ Photo needed.")
            SETTINGS[state["key"]] = message.photo.file_id
            await save_settings_to_db(SETTINGS)
            del USER_STATE[uid]
            await message.reply("✅ Image Updated!", reply_markup=get_admin_dashboard())
            return

        if step == ST_BROADCAST:
            await message.reply("📢 **Broadcasting...**")
            count = 0
            async for user in col_users.find():
                try:
                    await message.copy(user["_id"])
                    count += 1
                    await asyncio.sleep(0.1)
                except: pass
            del USER_STATE[uid]
            await message.reply(f"✅ **Sent to {count} users.**", reply_markup=get_admin_dashboard())
            return

        if step == ST_ADD_SRV_NAME:
            USER_STATE[uid]["name"] = message.text
            USER_STATE[uid]["step"] = ST_ADD_SRV_TYPE
            btns = [[InlineKeyboardButton("Standard OTP", callback_data="sel_type|otp")], [InlineKeyboardButton("Admin OTP", callback_data="sel_type|admin_otp")], [InlineKeyboardButton("Invite", callback_data="sel_type|invite")], [InlineKeyboardButton("ID/Pass", callback_data="sel_type|std")]]
            await message.reply("⚙️ **Select Type**", reply_markup=InlineKeyboardMarkup(btns))
            return

        if step == ST_ADD_SRV_DESC:
            new_key = f"srv_{uuid.uuid4().hex[:6]}"
            SERVICES[new_key] = {"name": state["name"], "type": state["type"], "desc": message.text, "plans": []}
            await save_services_to_db(SERVICES)
            del USER_STATE[uid]
            await message.reply("✅ **Service Added!**", reply_markup=get_admin_dashboard())
            return

        if step == ST_EDIT_INPUT:
            key = state["key"]
            if state["field"] == "name": SERVICES[key]["name"] = message.text
            elif state["field"] == "desc": SERVICES[key]["desc"] = message.text
            await save_services_to_db(SERVICES)
            del USER_STATE[uid]
            await message.reply("✅ Updated!", reply_markup=get_admin_dashboard())
            return

        if step == ST_EDIT_CHANNEL_TEMPLATE:
            SETTINGS["channel_template"] = message.text
            await save_settings_to_db(SETTINGS)
            del USER_STATE[uid]
            await message.reply("✅ Saved!", reply_markup=get_admin_dashboard())
            return

        if step == ST_EDIT_SETTING_TEXT:
            key = state["key"]
            if key == "proof_channel":
                try: int(message.text)
                except: return await message.reply("⚠️ Invalid ID.")
            SETTINGS[key] = message.text
            await save_settings_to_db(SETTINGS)
            del USER_STATE[uid]
            await message.reply(f"✅ **{key} Updated!**", reply_markup=get_admin_dashboard())
            return

        if step == ST_ADD_PLAN_LABEL:
            USER_STATE[uid]["label"] = message.text
            USER_STATE[uid]["step"] = ST_ADD_PLAN_PRICE
            await message.reply("✍️ **Enter Price:**")
            return

        if step == ST_ADD_PLAN_PRICE:
            if not message.text.isdigit(): return await message.reply("⚠️ Valid number required.")
            new_plan = {"id": uuid.uuid4().hex[:6], "label": state["label"], "price": int(message.text)}
            SERVICES[state["key"]]["plans"].append(new_plan)
            await save_services_to_db(SERVICES)
            del USER_STATE[uid]
            await message.reply("✅ Plan Added!", reply_markup=get_admin_dashboard())
            return

        # --- DRAMA MANAGEMENT ---
        if step == ST_ADD_DRAMA_NAME:
            USER_STATE[uid]["name"] = message.text
            USER_STATE[uid]["step"] = ST_ADD_DRAMA_PLAN_LABEL
            await message.reply("✍️ **Enter Plan Name:** (e.g. Lifetime)")
            return

        if step == ST_ADD_DRAMA_PLAN_LABEL:
            USER_STATE[uid]["label"] = message.text
            USER_STATE[uid]["step"] = ST_ADD_DRAMA_PLAN_PRICE
            await message.reply("✍️ **Enter Price:**")
            return

        if step == ST_ADD_DRAMA_PLAN_PRICE:
            if not message.text.isdigit(): return await message.reply("⚠️ Number only.")
            new_key = f"drm_{uuid.uuid4().hex[:4]}"
            # If Adding New Drama App
            if "name" in state:
                DRAMA_APPS[new_key] = {
                    "name": state["name"], 
                    "plans": [{"id": uuid.uuid4().hex[:6], "label": state["label"], "price": int(message.text)}]
                }
            # If Adding Plan to existing Drama
            elif "key" in state:
                key = state["key"]
                DRAMA_APPS[key]["plans"].append({"id": uuid.uuid4().hex[:6], "label": state["label"], "price": int(message.text)})
            
            await save_drama_to_db(DRAMA_APPS)
            del USER_STATE[uid]
            await message.reply("✅ Drama Saved!", reply_markup=get_admin_dashboard())
            return

        if step == ST_EDIT_DRAMA_INPUT:
            key = state["key"]
            if state["field"] == "name": DRAMA_APPS[key]["name"] = message.text
            await save_drama_to_db(DRAMA_APPS)
            del USER_STATE[uid]
            await message.reply("✅ Updated!", reply_markup=get_admin_dashboard())
            return

        if "target" in state:
            target_uid = state["target"]
            if step == ST_ADMIN_TXT:
                await client.send_message(target_uid, f"✅ **Delivered!**\n\n`{message.text}`")
                await message.reply("✅ Sent.")
            elif step == ST_ADMIN_GIVE_NUM:
                btn = InlineKeyboardMarkup([[InlineKeyboardButton("🔓 Request OTP", callback_data="usr_req_otp")]])
                await client.send_message(target_uid, f"✅ **Login Num:** `{message.text}`", reply_markup=btn)
                await message.reply("✅ Sent.")
            elif step == ST_ADMIN_GIVE_OTP:
                await client.send_message(target_uid, f"🔑 **OTP:** `{message.text}`")
                await message.reply("✅ Sent.")
            del USER_STATE[uid]
            return

    if uid not in USER_STATE: return
    state = USER_STATE[uid]
    step = state.get("step")

    if step == ST_PHOTO and message.photo:
        state["pid_proof"] = message.photo.file_id
        state["mention"] = message.from_user.mention
        state["step"] = ST_UTR
        await message.reply("📝 **Received.** Type UTR:")
        return

    if step == ST_UTR and message.text:
        state["utr"] = message.text
        key = state["key"]
        
        # Determine Service Type
        if key in SERVICES: srv_type = SERVICES[key]["type"]
        elif key in DRAMA_APPS: srv_type = "std" # Drama usually ID/Pass or simple login
        else: srv_type = "std"

        if srv_type == "invite":
            state["step"] = ST_WAIT_EMAIL
            await message.reply("📧 **Enter Email:**")
        else:
            await send_proof_to_admin(client, uid, state)
            await message.reply("✅ **Submitted!**")
            if srv_type == "std": del USER_STATE[uid]
        return

    if step == ST_WAIT_EMAIL:
        state["email"] = message.text
        await send_proof_to_admin(client, uid, state)
        await message.reply("✅ **Submitted!**")
        del USER_STATE[uid]
        return

    if step == ST_WAIT_NUM:
        for admin in ADMIN_LIST:
            try: await client.send_message(admin, f"📱 **User Num:** `{message.text}`\nUser: {uid}", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Request OTP", callback_data=f"adm_reqotp|{uid}")]]))
            except: pass
        await message.reply("✅ Sent.")
        return

    if step == ST_WAIT_OTP:
        for admin in ADMIN_LIST:
            try: await client.send_message(admin, f"🔑 **OTP:** `{message.text}`\nUser: {uid}", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Confirm", callback_data=f"adm_suc|{uid}")]]))
            except: pass
        await message.reply("✅ Sent.")
        del USER_STATE[uid]
        return

async def send_proof_to_admin(client, uid, state):
    key = state["key"]
    if key in SERVICES:
        srv = SERVICES[key]
        try:
            plan = next(p for p in srv["plans"] if p["id"] == state["plan_id"])
            name = srv["name"]
            price = plan["price"]
            label = plan["label"]
            srv_type = srv["type"]
        except: return
    elif key in DRAMA_APPS:
        drm = DRAMA_APPS[key]
        try:
            plan = next(p for p in drm["plans"] if p["id"] == state["plan_id"])
            name = drm["name"]
            price = plan["price"]
            label = plan["label"]
            srv_type = "std"
        except: return
    else: return

    user_link = state.get("mention", f"User {uid}")
    caption = (f"🚨 **NEW ORDER** 🚨\n👤 {user_link}\n🛒 {name}\n📅 {label}\n💰 ₹{price}\n🧾 `{state['utr']}`")
    btns = []
    if srv_type == "invite": btns.append([InlineKeyboardButton("✅ Invite", callback_data=f"adm_inv|{uid}")])
    elif srv_type == "otp": btns.append([InlineKeyboardButton("✅ Approve", callback_data=f"adm_otp|{uid}")])
    elif srv_type == "admin_otp": btns.append([InlineKeyboardButton("✅ Approve", callback_data=f"adm_give_num|{uid}")])
    else: btns.append([InlineKeyboardButton("✅ Approve", callback_data=f"adm_std|{uid}")])
    btns.append([InlineKeyboardButton("❌ Reject", callback_data=f"adm_rej|{uid}")])
    
    for admin in ADMIN_LIST:
        try:
            msg = await client.send_photo(admin, state["pid_proof"], caption=caption, reply_markup=InlineKeyboardMarkup(btns))
            await msg.pin()
        except: pass

# --- STARTUP ---
async def main():
    global SERVICES, SETTINGS, ADMIN_LIST, DRAMA_APPS
    await app.start()
    print("🔄 MongoDB Connecting...")
    
    doc = await col_services.find_one({"_id": "main_store"})
    if doc: SERVICES = doc["data"]
    else:
        SERVICES = DEFAULT_SERVICES_LIST
        await col_services.insert_one({"_id": "main_store", "data": SERVICES})
    
    doc_drama = await col_drama.find_one({"_id": "drama_store"})
    if doc_drama: DRAMA_APPS = doc_drama["data"]
    else:
        DRAMA_APPS = DEFAULT_DRAMA_APPS
        await col_drama.insert_one({"_id": "drama_store", "data": DRAMA_APPS})

    doc_set = await col_settings.find_one({"_id": "site_settings"})
    if doc_set: 
        SETTINGS = doc_set["data"]
        ADMIN_LIST = SETTINGS.get("admins", [OWNER_ID])
    else:
        SETTINGS = DEFAULT_SETTINGS
        await col_settings.insert_one({"_id": "site_settings", "data": SETTINGS})

    print("✅ Ready!")
    await idle()
    await app.stop()

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())
