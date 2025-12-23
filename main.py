import asyncio
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery, InputMediaPhoto

# --- CONFIGURATION (Apna Data Dalein) ---
API_ID = 25609334
API_HASH = "ad0ff353206ea1ebce1ab8bfca9f3f7b"
BOT_TOKEN = "8038919105:AAHvf-boHewHQlS9JJDNpztvWNSmkW2qRCk"

# ⚠️ ADMIN ID (Numbers Only)
ADMIN_ID = 8217013403
UPI_ID = "the.luckyxrajakumar@fam"     

# Images
QR_IMAGE_URL = "https://files.catbox.moe/waawkz.jpg" 
START_IMAGE_URL = "https://files.catbox.moe/8ietvv.jpg"

app = Client("SilentStore", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# --- MEMORY & STATES ---
USER_STATE = {}

# Steps Tracking
ST_PHOTO = 1       # Screenshot bhejo
ST_UTR = 2         # UTR bhejo
ST_WAIT_EMAIL = 3  # Email bhejo (Invite products)
ST_WAIT_NUM = 4    # Number bhejo (OTP products)
ST_WAIT_OTP = 5    # OTP bhejo
ST_ADMIN_TXT = 6   # Admin ID/Pass likh raha hai

# --- TEXT DESCRIPTIONS ---
DESC_OTP = "• Activation via Mobile Number & OTP.\n• 100% Secure & Trusted."
DESC_INVITE = "• Subscription activated on your Email.\n• We will send an invite link."
DESC_IDPASS = "• We will provide Email & Password.\n• Login and enjoy."

# --- 📂 SHORT DRAMA APPS DATA (Folder Content) ---
DRAMA_APPS = {
    "quicktv": {"name": "Quick TV", "price": 29},
    "kukutv": {"name": "Kuku TV", "price": 29},
    "dash": {"name": "Dash Reels", "price": 29}
}

# --- 🛒 MAIN SERVICES LIST (Exact from Screenshot) ---
SERVICES = {
    # Row 1
    "spotify": {"name": "Spotify Premium", "type": "invite", "desc": DESC_INVITE, "price": 49},
    "hotstar_sup": {"name": "Hotstar Super", "type": "otp", "desc": DESC_OTP, "price": 60},

    # Row 2
    "hotstar_prem": {"name": "Hotstar Premium Plan", "type": "otp", "desc": DESC_OTP, "price": 99},
    "sonyliv": {"name": "SonyLIV (4K Plan)", "type": "otp", "desc": DESC_OTP, "price": 60},

    # Row 3
    "zee5": {"name": "Zee5 Premium (1080p)", "type": "otp", "desc": DESC_OTP, "price": 49},
    "hoichoi": {"name": "Hoichoi Premium", "type": "otp", "desc": DESC_OTP, "price": 49},

    # Row 4
    "canva": {"name": "Canva Premium (EDU)", "type": "invite", "desc": DESC_INVITE, "price": 25},
    "crunchy": {"name": "Crunchyroll Mega Fan", "type": "std", "desc": DESC_IDPASS, "price": 49},

    # Row 5
    "gemini_ai": {"name": "Gemini AI", "type": "invite", "desc": DESC_INVITE, "price": 35},
    "coursera": {"name": "Coursera Premium", "type": "std", "desc": DESC_IDPASS, "price": 1299},

    # Row 6
    "apple_music": {"name": "Apple Music", "type": "std", "desc": DESC_IDPASS, "price": 399},
    "linkedin": {"name": "LinkedIn Career", "type": "std", "desc": "Redeem Link / Login", "price": 299},

    # Row 7
    "capcut": {"name": "CapCut Pro", "type": "std", "desc": DESC_IDPASS, "price": 299},
    "proton": {"name": "Proton VPN", "type": "std", "desc": DESC_IDPASS, "price": 299},

    # Row 8
    "prime": {"name": "Prime Video", "type": "std", "desc": DESC_IDPASS, "price": 49},
    "yt_prem": {"name": "YouTube Premium", "type": "invite", "desc": DESC_INVITE, "price": 29},

    # Row 9
    "adobe": {"name": "Adobe Creative Cloud", "type": "invite", "desc": DESC_INVITE, "price": 499},
    "ms365": {"name": "Microsoft 365", "type": "std", "desc": DESC_IDPASS, "price": 499},

    # Row 10
    "gemini_pro": {"name": "Gemini Pro — Full Account", "type": "std", "desc": DESC_IDPASS, "price": 99},
    "google_one": {"name": "Google One (Family Invite)", "type": "invite", "desc": DESC_INVITE, "price": 49},

    # Row 11
    "times_prime": {"name": "Times Prime Code", "type": "std", "desc": "Activation Code", "price": 199},
    "loveable": {"name": "Loveable On Mail", "type": "invite", "desc": DESC_INVITE, "price": 599},

    # Row 12
    "surfshark": {"name": "Surfshark VPN", "type": "std", "desc": DESC_IDPASS, "price": 69},
    "octohide": {"name": "Octohide VPN (On Mail)", "type": "invite", "desc": DESC_INVITE, "price": 99},
}

# --- KEYBOARDS ---
def get_start_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🛒 Select a Service", callback_data="open_shop")],
        [InlineKeyboardButton("🔗 Referral Link", callback_data="ref"), InlineKeyboardButton("🌑 Jarvis Coins", callback_data="coins")],
        [InlineKeyboardButton("📋 Terms of Service", callback_data="terms")],
        [InlineKeyboardButton("📞 Contact", url=f"tg://user?id={ADMIN_ID}"), InlineKeyboardButton("🆘 Help", callback_data="help")]
    ])

def get_services_keyboard():
    # 1. Sabse upar Drama Apps ka folder button
    buttons = [[InlineKeyboardButton("🎬 Short Drama Apps 📂", callback_data="open_drama")]]
    
    # 2. Baaki Services Grid mein (screenshot ke hisab se)
    temp_row = []
    for key, data in SERVICES.items():
        temp_row.append(InlineKeyboardButton(data["name"], callback_data=f"srv|{key}"))
        if len(temp_row) == 2:
            buttons.append(temp_row)
            temp_row = []
            
    if temp_row:
        buttons.append(temp_row)

    buttons.append([InlineKeyboardButton("🔙 Back to Main Menu", callback_data="main_menu")])
    return InlineKeyboardMarkup(buttons)

def get_drama_keyboard():
    btns = []
    for key, data in DRAMA_APPS.items():
        btns.append([InlineKeyboardButton(f"{data['name']} - ₹{data['price']}", callback_data=f"payshort|{key}")])
    btns.append([InlineKeyboardButton("🔙 Back", callback_data="open_shop")])
    return InlineKeyboardMarkup(btns)

# --- BOT COMMANDS ---
@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_photo(
        START_IMAGE_URL, 
        caption=f"Hey, **{message.from_user.first_name}**\n\n🌟 **Welcome to Jarvis Bazar!**\n\n👇 **Choose an option below:**", 
        reply_markup=get_start_keyboard()
    )

# --- CALLBACKS ---
@app.on_callback_query()
async def callbacks(client, callback: CallbackQuery):
    data = callback.data
    uid = callback.from_user.id
    
    # Navigation
    if data == "main_menu":
        await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption="🌟 **Welcome Back!**"), reply_markup=get_start_keyboard())

    elif data == "open_shop":
        await callback.message.edit_caption("🛒 **Select a Category or Service below...**", reply_markup=get_services_keyboard())

    elif data == "open_drama":
        await callback.message.edit_caption("📂 **Short Drama Apps**\n\nSelect an app:", reply_markup=get_drama_keyboard())

    # --- MAIN SERVICES ---
    elif data.startswith("srv|"):
        key = data.split("|")[1]
        srv = SERVICES[key]
        
        text = f"**{srv['name']}**\n\n{srv['desc']}\n\n💰 Price: **₹{srv['price']}**"
        
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("💳 Buy Now", callback_data=f"pay|{key}")],
            [InlineKeyboardButton("🔙 Back", callback_data="open_shop")]
        ])
        await callback.message.edit_caption(text, reply_markup=btns)

    # --- PAYMENT LOGIC (Universal) ---
    elif data.startswith("pay|") or data.startswith("payshort|"):
        is_short = "payshort" in data
        key = data.split("|")[1]
        
        if is_short:
            name = DRAMA_APPS[key]["name"]
            price = DRAMA_APPS[key]["price"]
            type_ = "std" # Drama apps usually ID/Pass
        else:
            name = SERVICES[key]["name"]
            price = SERVICES[key]["price"]
            type_ = SERVICES[key]["type"]

        text = (
            f"💳 **Payment Request**\n\n"
            f"🛒 **{name}**\n"
            f"💰 **Amount:** ₹{price}\n"
            f"👇 **UPI ID:** `{UPI_ID}`\n\n"
            "Scan QR below. Pay via PhonePe/GPay."
        )
        
        # State save logic
        USER_STATE[uid] = {"step": ST_PHOTO, "key": key, "is_short": is_short, "price": price}
        
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ I have Paid (Submit Proof)", callback_data="ask_proof")],
            [InlineKeyboardButton("🔙 Back", callback_data="open_shop")]
        ])
        await callback.message.edit_media(InputMediaPhoto(QR_IMAGE_URL, caption=text), reply_markup=btns)

    elif data == "ask_proof":
        await callback.message.edit_caption("📸 **Upload Payment Screenshot**\n\nPlease send the screenshot now.", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Cancel", callback_data="cancel")]]))

    elif data == "cancel":
        if uid in USER_STATE: del USER_STATE[uid]
        await callback.message.delete()
        await client.send_message(uid, "❌ Cancelled.", reply_markup=get_start_keyboard())

    # --- ADMIN BUTTONS ---
    elif data.startswith("adm_"):
        action = data.split("|")[0]
        target_uid = int(data.split("|")[1])

        if action == "adm_inv": # Invite Sent
            await client.send_message(target_uid, "✅ **Invite Sent!** Check your Email.")
            await callback.edit_message_caption("✅ **Order Closed (Invite Sent).**")

        elif action == "adm_std": # Ask Admin to type ID/Pass
            USER_STATE[ADMIN_ID] = {"step": ST_ADMIN_TXT, "target": target_uid}
            await callback.edit_message_caption("✍️ **Enter ID/Pass to send:**")

        elif action == "adm_otp": # Ask User for Number
            await client.send_message(target_uid, "✅ **Payment Approved!**\n\nPlease send your **Mobile Number**.")
            USER_STATE[target_uid] = {"step": ST_WAIT_NUM}
            await callback.edit_message_caption("⏳ **Waiting for User Number...**")

        elif action == "adm_reqotp": # Ask User for OTP
            await client.send_message(target_uid, "🔔 **OTP Requested!**\n\nPlease send the **OTP**.")
            USER_STATE[target_uid] = {"step": ST_WAIT_OTP}
            await callback.edit_message_caption("⏳ **Waiting for OTP...**")

        elif action == "adm_suc": # Confirm Success
            await client.send_message(target_uid, "✅ **Login Successful!** Enjoy.")
            await callback.edit_message_caption("✅ **Order Closed.**")

        elif action == "adm_rej": # Reject
            await client.send_message(target_uid, "❌ **Payment Rejected.**")
            await callback.edit_message_caption("❌ **Rejected.**")

# --- MESSAGE HANDLER ---
@app.on_message(filters.photo | filters.text)
async def handle_msg(client, message):
    uid = message.from_user.id

    # ADMIN INPUT
    if uid == ADMIN_ID and uid in USER_STATE and USER_STATE[uid]["step"] == ST_ADMIN_TXT:
        target = USER_STATE[uid]["target"]
        await client.send_message(target, f"✅ **Order Details:**\n\n`{message.text}`")
        await message.reply("✅ Sent.")
        del USER_STATE[ADMIN_ID]
        return

    # USER INPUT
    if uid not in USER_STATE: return
    state = USER_STATE[uid]
    step = state["step"]

    # 1. Screenshot
    if step == ST_PHOTO:
        if not message.photo: return
        state["proof"] = message.photo.file_id
        state["step"] = ST_UTR
        await message.reply("📝 **Screenshot Received.**\nEnter **UTR / Transaction ID**:")

    # 2. UTR -> Process
    elif step == ST_UTR:
        if not message.text: return
        state["utr"] = message.text
        
        # Determine Service Type
        if state["is_short"]:
            srv_type = "std"
            name = DRAMA_APPS[state["key"]]["name"]
        else:
            srv_type = SERVICES[state["key"]]["type"]
            name = SERVICES[state["key"]]["name"]

        # If Invite -> Ask Email
        if srv_type == "invite":
            state["step"] = ST_WAIT_EMAIL
            await message.reply("📧 **Payment Verified!**\nEnter your **Email Address** for invite:")
        else:
            await send_to_admin(client, uid, state, name, srv_type)
            await message.reply("✅ **Sent to Admin!** Wait for approval.")
            if srv_type == "std": del USER_STATE[uid]

    # 3. Email
    elif step == ST_WAIT_EMAIL:
        state["email"] = message.text
        name = SERVICES[state["key"]]["name"]
        await send_to_admin(client, uid, state, name, "invite")
        await message.reply("✅ **Details Sent!** Admin will email you.")
        del USER_STATE[uid]

    # 4. Number (OTP)
    elif step == ST_WAIT_NUM:
        await client.send_message(ADMIN_ID, f"📱 **Num:** `{message.text}`\nUser: {uid}", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Request OTP", callback_data=f"adm_reqotp|{uid}")]]))
        await message.reply("✅ Sent to Admin.")

    # 5. OTP Code
    elif step == ST_WAIT_OTP:
        await client.send_message(ADMIN_ID, f"🔑 **OTP:** `{message.text}`\nUser: {uid}", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Confirm Success", callback_data=f"adm_suc|{uid}")]]))
        await message.reply("✅ Sent.")
        del USER_STATE[uid]

async def send_to_admin(client, uid, state, name, type_):
    caption = (
        f"🚨 **NEW ORDER**\n"
        f"🛒: {name}\n"
        f"💰: ₹{state['price']}\n"
        f"🧾 UTR: `{state['utr']}`\n"
        f"👤: `{uid}`"
    )
    
    btns = []
    if type_ == "invite":
        caption += f"\n📧 Email: `{state['email']}`"
        btns.append([InlineKeyboardButton("✅ Invite Sent", callback_data=f"adm_inv|{uid}")])
    elif type_ == "otp":
        btns.append([InlineKeyboardButton("✅ Approve (Ask Num)", callback_data=f"adm_otp|{uid}")])
    else:
        btns.append([InlineKeyboardButton("✅ Approve (Send Creds)", callback_data=f"adm_std|{uid}")])
        
    btns.append([InlineKeyboardButton("❌ Reject", callback_data=f"adm_rej|{uid}")])
    
    await client.send_photo(ADMIN_ID, state["proof"], caption=caption, reply_markup=InlineKeyboardMarkup(btns))

print("Bot deployed with EXACT Screenshot services...")
app.run()
