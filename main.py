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

# ⚠️ ADMIN ID (Numbers Only)
ADMIN_ID = 7926443195
UPI_ID = "the.luckyxrajakumar@fam"  

# Images
QR_IMAGE_URL = "https://files.catbox.moe/waawkz.jpg" 
START_IMAGE_URL = "https://files.catbox.moe/8ietvv.jpg"

# --- DATABASE CONNECTION ---
mongo_client = AsyncIOMotorClient(MONGO_URL)
db = mongo_client["SilentStoreDB"]
col_services = db["services_data"]
col_settings = db["settings_data"]
col_users = db["users_list"]

app = Client("SilentStore", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# --- MEMORY & STATES ---
USER_STATE = {}
SERVICES = {} 
SETTINGS = {}

# Steps Tracking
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

# --- 📂 FOLDERS ---
FOLDERS = {
    "grp_hotstar": {
        "name": "🎬 Hotstar Plans 📂",
        "items": ["hotstar_super", "hotstar_prem"]
    }
}

# --- 📂 SHORT DRAMA APPS ---
DRAMA_APPS = {
    "quicktv": {"name": "Quick TV", "price": 139},
    "kukutv": {"name": "Kuku TV", "price": 139},
    "dash": {"name": "Dash Reels", "price": 139}
}

# --- 🛒 FULL PRODUCT LIST (Complete) ---
DEFAULT_SERVICES = {
    # Hotstar
    "hotstar_super": { "name": "Hotstar Super", "type": "otp", "desc": DESC_OTP, "plans": [{"id": "sup_1m", "label": "1 Month", "price": 60}]},
    "hotstar_prem": { "name": "Hotstar Premium", "type": "admin_otp", "desc": DESC_HOTSTAR_PREM, "plans": [{"id": "prem_1m", "label": "1 Month", "price": 79}, {"id": "prem_3m", "label": "3 Months", "price": 199}]},
    
    # Row 1
    "sonyliv": { "name": "SonyLIV Premium", "type": "otp", "desc": DESC_OTP, "plans": [{"id": "1m", "label": "1 Month", "price": 60}]},
    "zee5": { "name": "Zee5 Premium", "type": "otp", "desc": DESC_OTP, "plans": [{"id": "1y", "label": "1 Year", "price": 199}]},
    
    # Row 2
    "appletv": { "name": "Apple Tv", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 399}]},
    "canva": { "name": "Canva Premium", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 25}, {"id": "3m", "label": "3 Month", "price": 50}, {"id": "6m", "label": "6 Month", "price": 75}, {"id": "12m", "label": "12 Month", "price": 100}]},
    
    # Row 3
    "gemini": { "name": "Gemini AI", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 35}]},
    "google_ultra": { "name": "Google AI Ultra", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 999}]},
    
    # Row 4
    "coursera": { "name": "Coursera Plus", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1y", "label": "1 Year", "price": 1299}]},
    "apple_music": { "name": "Apple Music", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "6m", "label": "6 Months", "price": 399}]},
    
    # Row 5
    "linkedin": { "name": "LinkedIn Career", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "6m", "label": "6 Months", "price": 299}]},
    "capcut": { "name": "CapCut Pro", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 299}]},
    
    # Row 6
    "proton": { "name": "Proton VPN", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 299}]},
    "prime": { "name": "Prime Video", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 49}]},
    
    # Row 7
    "yt_prem": { "name": "YouTube Premium", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 29}]},
    "adobe": { "name": "Adobe Creative Cloud", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 499}]},
    
    # Row 8
    "ms365": { "name": "Microsoft 365", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "life", "label": "Lifetime", "price": 499}]},
    "gemini_pro": { "name": "Gemini Pro Full", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 99}]},
    
    # Row 9
    "google_one": { "name": "Google One", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 49}]},
    "times_prime": { "name": "Times Prime", "type": "otp", "desc": DESC_OTP, "plans": [{"id": "1y", "label": "1 Year", "price": 199}]},
    
    # Row 10
    "chatgpt": { "name": "ChatGpt", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 149}]},
    "surfshark": { "name": "Surfshark VPN", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 69}]},
    
    # Row 11
    "octohide": { "name": "Octohide VPN", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 59}]},
    "crunchyroll": { "name": "Crunchyroll", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 49}, {"id": "3m", "label": "3 Month", "price": 99}, {"id": "6m", "label": "6 Month", "price": 149}, {"id": "12m", "label": "12 Month", "price": 199}]},
    
    # Row 12
    "duolingo": { "name": "Duolingo (Super)", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1y", "label": "1 Year", "price": 799}]}
}

# --- DEFAULT SETTINGS ---
DEFAULT_SETTINGS = {
    "terms": "📜 **Terms of Service**\n\n1. No Refunds after delivery.\n2. Order processing takes 10-30 mins.",
    "help": "🆘 **Help & Support**\n\nContact Admin for support.",
    "contact": f"📞 **Contact Us**\n\n• Owner: @YourUsername",
    "maintenance": False,
    "banned_users": []
}

# --- DB HELPERS ---
async def save_services_to_db(data):
    await col_services.update_one({"_id": "main_store"}, {"$set": {"data": data}}, upsert=True)

async def save_settings_to_db(data):
    await col_settings.update_one({"_id": "site_settings"}, {"$set": {"data": data}}, upsert=True)

async def add_user_to_db(user_id):
    await col_users.update_one({"_id": user_id}, {"$set": {"active": True}}, upsert=True)

async def get_total_users():
    return await col_users.count_documents({})

# --- KEYBOARDS ---
def get_start_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🛒 Browse Store", callback_data="open_shop")],
        [InlineKeyboardButton("📋 Terms of Service", callback_data="terms")],
        [InlineKeyboardButton("📞 Contact", callback_data="contact"), InlineKeyboardButton("🆘 Help", callback_data="help")]
    ])

def get_main_shop_keyboard():
    buttons = [[InlineKeyboardButton("🎬 Short Drama Apps 📂", callback_data="open_drama")]]
    
    # Custom Order Logic (Similar to previous request)
    # We want to maintain a rough order similar to DEFAULT_SERVICES keys if possible
    # or just list them all.
    all_keys = list(SERVICES.keys())
    
    for i in range(0, len(all_keys), 2):
        row = []
        key1 = all_keys[i]
        name1 = SERVICES[key1]["name"]
        row.append(InlineKeyboardButton(name1, callback_data=f"srv|{key1}"))
        if i + 1 < len(all_keys):
            key2 = all_keys[i+1]
            row.append(InlineKeyboardButton(SERVICES[key2]["name"], callback_data=f"srv|{key2}"))
        buttons.append(row)
    
    buttons.append([InlineKeyboardButton("🔙 Back to Main Menu", callback_data="main_menu")])
    return InlineKeyboardMarkup(buttons)

def get_drama_keyboard():
    btns = []
    for key, data in DRAMA_APPS.items():
        btns.append([InlineKeyboardButton(f"{data['name']} - ₹{data['price']}", callback_data=f"payshort|{key}")])
    btns.append([InlineKeyboardButton("🔙 Back to Store", callback_data="open_shop")])
    return InlineKeyboardMarkup(btns)

def get_admin_dashboard():
    m_text = "🟢 Maint: OFF" if not SETTINGS.get("maintenance") else "🔴 Maint: ON"
    btns = [
        [InlineKeyboardButton("➕ Add New Service", callback_data="add_service")],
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

# --- BOT COMMANDS ---
@app.on_message(filters.command("start"))
async def start(client, message):
    uid = message.from_user.id
    
    if uid in SETTINGS.get("banned_users", []):
        return 
        
    await add_user_to_db(uid) 
    
    if SETTINGS.get("maintenance") and uid != ADMIN_ID:
        await message.reply("🚧 **Store Closed for Maintenance.**")
        return

    await message.reply_photo(
        START_IMAGE_URL, 
        caption=f"Hey, **{message.from_user.first_name}**\n\n🌟 **Welcome to Silent Official Store!**\n💳 Securely make payments using UPI!\n\n👇 **Click below to explore:**", 
        reply_markup=get_start_keyboard()
    )

@app.on_message(filters.command("admin") & filters.user(ADMIN_ID))
async def admin_panel(client, message):
    users = await get_total_users()
    await message.reply_text(f"🛠 **Admin Dashboard**\n👥 Total Users: `{users}`", reply_markup=get_admin_dashboard())

@app.on_message(filters.command("ban") & filters.user(ADMIN_ID))
async def ban_user(client, message):
    try:
        target_id = int(message.command[1])
        if target_id == ADMIN_ID: return
        banned = SETTINGS.get("banned_users", [])
        if target_id not in banned:
            banned.append(target_id)
            SETTINGS["banned_users"] = banned
            await save_settings_to_db(SETTINGS)
            await message.reply(f"🚫 Banned `{target_id}`")
    except: pass

@app.on_message(filters.command("unban") & filters.user(ADMIN_ID))
async def unban_user(client, message):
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
    
    if uid != ADMIN_ID:
        if uid in SETTINGS.get("banned_users", []):
            await callback.answer("🚫 Banned.", show_alert=True)
            return
        if SETTINGS.get("maintenance"):
            await callback.answer("🚧 Store Closed.", show_alert=True)
            return

    # --- GENERAL ---
    if data == "main_menu":
        await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption="🌟 **Welcome Back!**"), reply_markup=get_start_keyboard())
    elif data == "open_shop":
        await callback.message.edit_caption("🛒 **Silent Store**\nSelect a service below:", reply_markup=get_main_shop_keyboard())
    elif data == "open_drama":
        await callback.message.edit_caption("📂 **Short Drama Apps**\n\nSelect an app to purchase:", reply_markup=get_drama_keyboard())
    
    elif data in ["terms", "help", "contact"]:
        text = SETTINGS.get(data, "Not Set")
        await callback.answer(text, show_alert=True)

    # --- ADMIN FEATURES ---
    elif data == "toggle_maint":
        curr = SETTINGS.get("maintenance", False)
        SETTINGS["maintenance"] = not curr
        await save_settings_to_db(SETTINGS)
        await callback.message.edit_reply_markup(get_admin_dashboard())

    elif data == "broadcast_msg":
        USER_STATE[ADMIN_ID] = {"step": ST_BROADCAST}
        await callback.message.edit_text("📢 **Send Message to Broadcast:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))

    elif data == "edit_settings":
        btns = [
            [InlineKeyboardButton("Terms", callback_data="ed_set|terms"), InlineKeyboardButton("Help", callback_data="ed_set|help")],
            [InlineKeyboardButton("Contact", callback_data="ed_set|contact"), InlineKeyboardButton("🔙 Back", callback_data="adm_back")]
        ]
        await callback.message.edit_text("⚙️ **Settings**", reply_markup=InlineKeyboardMarkup(btns))

    elif data.startswith("ed_set|"):
        key = data.split("|")[1]
        USER_STATE[ADMIN_ID] = {"step": ST_EDIT_SETTING_TEXT, "key": key}
        await callback.message.edit_text(f"✍️ **Send New Text for {key}:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))

    elif data == "add_service":
        USER_STATE[ADMIN_ID] = {"step": ST_ADD_SRV_NAME}
        await callback.message.edit_text("✍️ **Enter Service Name:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))

    elif data.startswith("sel_type|"):
        srv_type = data.split("|")[1]
        USER_STATE[ADMIN_ID]["type"] = srv_type
        USER_STATE[ADMIN_ID]["step"] = ST_ADD_SRV_DESC
        await callback.message.edit_text("✍️ **Enter Description:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))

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

    elif data == "adm_back":
        await callback.message.edit_text("🛠 **Admin Dashboard**", reply_markup=get_admin_dashboard())

    elif data.startswith("ed_field|"):
        _, key, field = data.split("|")
        USER_STATE[ADMIN_ID] = {"step": ST_EDIT_INPUT, "key": key, "field": field}
        await callback.message.edit_text(f"✍️ **Enter New {field}:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))

    elif data.startswith("del_srv|"):
        key = data.split("|")[1]
        if key in SERVICES:
            del SERVICES[key]
            await save_services_to_db(SERVICES)
            await callback.answer("Deleted", show_alert=True)
            await callback.message.edit_text("🗑 **Service Deleted.**", reply_markup=get_admin_dashboard())

    elif data.startswith("add_plan|"):
        key = data.split("|")[1]
        USER_STATE[ADMIN_ID] = {"step": ST_ADD_PLAN_LABEL, "key": key}
        await callback.message.edit_text("✍️ **Enter Plan Name:**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))

    elif data.startswith("del_plan|"):
        _, key, plan_id = data.split("|")
        SERVICES[key]["plans"] = [p for p in SERVICES[key]["plans"] if p["id"] != plan_id]
        await save_services_to_db(SERVICES)
        await callback.answer("Deleted", show_alert=True)
        await callbacks(client, callback)

    elif data == "cancel_edit":
        if ADMIN_ID in USER_STATE: del USER_STATE[ADMIN_ID]
        await callback.message.edit_text("❌ Cancelled.", reply_markup=get_admin_dashboard())

    # --- USER SERVICE ---
    elif data.startswith("srv|"):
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

    elif data.startswith("pay|") or data.startswith("payshort|"):
        is_short = "payshort" in data
        key = data.split("|")[1]
        if is_short:
            name = DRAMA_APPS[key]["name"]
            price = DRAMA_APPS[key]["price"]
            label = "Lifetime"
            plan_id = "short"
        else:
            plan_id = data.split("|")[2]
            srv = SERVICES[key]
            try:
                plan = next(p for p in srv["plans"] if p["id"] == plan_id)
                name = srv["name"]
                price = plan["price"]
                label = plan["label"]
            except:
                await callback.answer("Plan Error", show_alert=True)
                return

        text = (f"💳 **Place Your Order**\n\nService: **{name}**\nPlan: **{label}**\nAmount: **₹{price}**\nOrder ID: `SILENT{uid}X{plan_id}`\n\n⏰ Pay within 10 mins.\n👇 **Pay via UPI:**\n`{UPI_ID}`")
        USER_STATE[uid] = {"step": ST_PHOTO, "key": key, "is_short": is_short, "plan_id": plan_id}
        btns = InlineKeyboardMarkup([[InlineKeyboardButton("✅ Submit Proof", callback_data="ask_proof")],[InlineKeyboardButton("🔙 Back", callback_data="open_drama" if is_short else f"srv|{key}")]])
        await callback.message.edit_media(InputMediaPhoto(QR_IMAGE_URL, caption=text), reply_markup=btns)

    elif data == "ask_proof":
        await callback.message.edit_caption("📸 **Upload Payment Screenshot**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel")]]))

    elif data == "cancel":
        if uid in USER_STATE: del USER_STATE[uid]
        await callback.message.delete()
        await client.send_message(uid, "❌ Cancelled.", reply_markup=get_start_keyboard())

    elif data.startswith("usr_req_otp"):
        await callback.answer("Requesting...", show_alert=False)
        await client.send_message(ADMIN_ID, f"🔔 **OTP REQ**\nUser: {callback.from_user.mention}", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Give OTP", callback_data=f"adm_give_otp|{uid}")]]))
        await callback.message.edit_text("⏳ **Waiting for OTP...**")

    # --- FULFILLMENT ---
    elif data.startswith("adm_"):
        if "|" not in data: return
        action = data.split("|")[0]
        try: target_uid = int(data.split("|")[1])
        except: return

        if action == "adm_inv":
            await client.send_message(target_uid, "✅ **Order Completed!**\nInvite Sent.")
            await callback.edit_message_caption("✅ **Invite Sent.**")
        elif action == "adm_std":
            USER_STATE[ADMIN_ID] = {"step": ST_ADMIN_TXT, "target": target_uid}
            await callback.edit_message_caption("✍️ **Enter ID/Pass:**")
        elif action == "adm_otp": 
            await client.send_message(target_uid, "✅ **Accepted!**\nSend Mobile Number.")
            USER_STATE[target_uid] = {"step": ST_WAIT_NUM}
            await callback.edit_message_caption("⏳ **Waiting for Num...**")
        elif action == "adm_give_num": 
            USER_STATE[ADMIN_ID] = {"step": ST_ADMIN_GIVE_NUM, "target": target_uid}
            await callback.edit_message_caption("✍️ **Enter Mobile Num:**")
        elif action == "adm_give_otp": 
            USER_STATE[ADMIN_ID] = {"step": ST_ADMIN_GIVE_OTP, "target": target_uid}
            await client.send_message(ADMIN_ID, "✍️ **Enter OTP:**")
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

    if uid == ADMIN_ID and uid in USER_STATE:
        state = USER_STATE[uid]
        step = state.get("step")
        
        if step == ST_BROADCAST:
            await message.reply("📢 **Broadcasting...**")
            count = 0
            async for user in col_users.find():
                try:
                    await message.copy(user["_id"])
                    count += 1
                    await asyncio.sleep(0.1)
                except: pass
            del USER_STATE[ADMIN_ID]
            await message.reply(f"✅ **Sent to {count} users.**", reply_markup=get_admin_dashboard())
            return

        if step == ST_ADD_SRV_NAME:
            USER_STATE[ADMIN_ID]["name"] = message.text
            USER_STATE[ADMIN_ID]["step"] = ST_ADD_SRV_TYPE
            btns = [[InlineKeyboardButton("Standard OTP", callback_data="sel_type|otp")], [InlineKeyboardButton("Admin OTP", callback_data="sel_type|admin_otp")], [InlineKeyboardButton("Invite", callback_data="sel_type|invite")], [InlineKeyboardButton("ID/Pass", callback_data="sel_type|std")]]
            await message.reply("⚙️ **Select Type**", reply_markup=InlineKeyboardMarkup(btns))
            return

        if step == ST_ADD_SRV_DESC:
            new_key = f"srv_{uuid.uuid4().hex[:6]}"
            SERVICES[new_key] = {"name": state["name"], "type": state["type"], "desc": message.text, "plans": []}
            await save_services_to_db(SERVICES)
            del USER_STATE[ADMIN_ID]
            await message.reply("✅ **Service Added!**", reply_markup=get_admin_dashboard())
            return

        if step == ST_EDIT_INPUT:
            key = state["key"]
            if state["field"] == "name": SERVICES[key]["name"] = message.text
            elif state["field"] == "desc": SERVICES[key]["desc"] = message.text
            await save_services_to_db(SERVICES)
            del USER_STATE[ADMIN_ID]
            await message.reply("✅ Updated!", reply_markup=get_admin_dashboard())
            return

        if step == ST_EDIT_SETTING_TEXT:
            SETTINGS[state["key"]] = message.text
            await save_settings_to_db(SETTINGS)
            del USER_STATE[ADMIN_ID]
            await message.reply("✅ Setting Updated!", reply_markup=get_admin_dashboard())
            return

        if step == ST_ADD_PLAN_LABEL:
            USER_STATE[ADMIN_ID]["label"] = message.text
            USER_STATE[ADMIN_ID]["step"] = ST_ADD_PLAN_PRICE
            await message.reply("✍️ **Enter Price:**")
            return

        if step == ST_ADD_PLAN_PRICE:
            if not message.text.isdigit():
                await message.reply("⚠️ Valid number required.")
                return
            new_plan = {"id": uuid.uuid4().hex[:6], "label": state["label"], "price": int(message.text)}
            SERVICES[state["key"]]["plans"].append(new_plan)
            await save_services_to_db(SERVICES)
            del USER_STATE[ADMIN_ID]
            await message.reply("✅ Plan Added!", reply_markup=get_admin_dashboard())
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
            del USER_STATE[ADMIN_ID]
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
        if state.get("is_short"):
            srv_type = "std"
        else:
            srv_type = SERVICES[state["key"]]["type"]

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
        await client.send_message(ADMIN_ID, f"📱 **User Num:** `{message.text}`\nUser: {uid}", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Request OTP", callback_data=f"adm_reqotp|{uid}")]]))
        await message.reply("✅ Sent.")
        return

    if step == ST_WAIT_OTP:
        await client.send_message(ADMIN_ID, f"🔑 **OTP:** `{message.text}`\nUser: {uid}", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Confirm", callback_data=f"adm_suc|{uid}")]]))
        await message.reply("✅ Sent.")
        del USER_STATE[uid]
        return

async def send_proof_to_admin(client, uid, state):
    if state.get("is_short"):
        name = DRAMA_APPS[state["key"]]["name"]
        price = DRAMA_APPS[state["key"]]["price"]
        label = "Lifetime"
        srv_type = "std"
    else:
        srv = SERVICES[state["key"]]
        try:
            plan = next(p for p in srv["plans"] if p["id"] == state["plan_id"])
            name = srv["name"]
            price = plan["price"]
            label = plan["label"]
            srv_type = srv["type"]
        except: return

    user_link = state.get("mention", f"User {uid}")
    caption = (f"🚨 **NEW ORDER** 🚨\n👤 {user_link}\n🛒 {name}\n📅 {label}\n💰 ₹{price}\n🧾 `{state['utr']}`")
    btns = []
    if srv_type == "invite": btns.append([InlineKeyboardButton("✅ Invite", callback_data=f"adm_inv|{uid}")])
    elif srv_type == "otp": btns.append([InlineKeyboardButton("✅ Approve", callback_data=f"adm_otp|{uid}")])
    elif srv_type == "admin_otp": btns.append([InlineKeyboardButton("✅ Approve", callback_data=f"adm_give_num|{uid}")])
    else: btns.append([InlineKeyboardButton("✅ Approve", callback_data=f"adm_std|{uid}")])
    btns.append([InlineKeyboardButton("❌ Reject", callback_data=f"adm_rej|{uid}")])
    
    msg = await client.send_photo(ADMIN_ID, state["pid_proof"], caption=caption, reply_markup=InlineKeyboardMarkup(btns))
    try: await msg.pin()
    except: pass

# --- STARTUP ---
async def main():
    global SERVICES, SETTINGS
    await app.start()
    print("🔄 MongoDB Connecting...")
    
    doc = await col_services.find_one({"_id": "main_store"})
    if doc: SERVICES = doc["data"]
    else:
        SERVICES = DEFAULT_SERVICES
        await col_services.insert_one({"_id": "main_store", "data": SERVICES})
    
    doc_set = await col_settings.find_one({"_id": "site_settings"})
    if doc_set: SETTINGS = doc_set["data"]
    else:
        SETTINGS = DEFAULT_SETTINGS
        await col_settings.insert_one({"_id": "site_settings", "data": SETTINGS})

    print("✅ Ready!")
    await idle()
    await app.stop()

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())