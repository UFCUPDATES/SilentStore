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
ST_WAIT_EMAIL = 3  # Email bhejo (Invite products ke liye)
ST_WAIT_NUM = 4    # Number bhejo (OTP products ke liye)
ST_WAIT_OTP = 5    # OTP bhejo
ST_ADMIN_TXT = 6   # Admin ID/Pass likh raha hai

# --- TEXT DESCRIPTIONS ---
DESC_OTP = "• Activation via Mobile Number & OTP.\n• 100% Secure & Trusted."
DESC_INVITE = "• Subscription activated on your Email.\n• We will send an invite link."
DESC_IDPASS = "• We will provide Email & Password.\n• Login and enjoy."

# --- 📂 SHORT DRAMA APPS (Folder Wala Data) ---
DRAMA_APPS = {
    "quicktv": {"name": "Quick TV", "price": 29},
    "kukutv": {"name": "Kuku TV", "price": 29},
    "dash": {"name": "Dash Reels", "price": 29}
}

# --- 🛒 FULL PRODUCT LIST (Added Missing Services) ---
SERVICES = {
    # --- ROW 1: OTP Services ---
    "hotstar": {
        "name": "Hotstar Super/Premium",
        "type": "otp",
        "desc": f"🎬 **Hotstar Plans**\n\n{DESC_OTP}",
        "plans": [{"id": "sup_1m", "label": "Super 1 Month", "price": 60}, {"id": "prem_1m", "label": "Premium 1 Month", "price": 99}]
    },
    "sonyliv": {
        "name": "SonyLIV Premium",
        "type": "otp",
        "desc": f"📺 **SonyLIV Premium**\n\n{DESC_OTP}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 60}]
    },
    
    # --- ROW 2: OTP Services ---
    "zee5": {
        "name": "Zee5 Premium",
        "type": "otp",
        "desc": f"📺 **Zee5 Premium**\n\n{DESC_OTP}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 49}]
    },
    "hoichoi": {
        "name": "Hoichoi Premium",
        "type": "otp",
        "desc": f"📽 **Hoichoi Premium**\n\n{DESC_OTP}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 49}]
    },

    # --- ROW 3: Music & Invites ---
    "spotify": {
        "name": "Spotify Premium",
        "type": "invite",
        "desc": f"🎵 **Spotify Premium**\n\n{DESC_INVITE}",
        "plans": [{"id": "1m", "label": "Individual 1 Month", "price": 49}]
    },
    "canva": {
        "name": "Canva Premium (Edu)",
        "type": "invite",
        "desc": f"🎨 **Canva Premium**\n\n{DESC_INVITE}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 25}, {"id": "12m", "label": "1 Year", "price": 100}]
    },

    # --- ROW 4: AI Tools ---
    "gemini": {
        "name": "Gemini AI",
        "type": "invite",
        "desc": f"🤖 **Gemini Advanced AI**\n\n{DESC_INVITE}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 35}]
    },
    "coursera": {
        "name": "Coursera Premium",
        "type": "std",
        "desc": f"🎓 **Coursera Plus**\n\n{DESC_IDPASS}",
        "plans": [{"id": "1y", "label": "1 Year", "price": 1299}]
    },

    # --- ROW 5: Professional ---
    "apple_music": {
        "name": "Apple Music",
        "type": "std",
        "desc": f"🎵 **Apple Music**\n\n{DESC_IDPASS}",
        "plans": [{"id": "6m", "label": "6 Months", "price": 399}]
    },
    "linkedin": {
        "name": "LinkedIn Career",
        "type": "std",
        "desc": f"💼 **LinkedIn Premium**\n\nRedeem Link or Login provided.",
        "plans": [{"id": "6m", "label": "6 Months", "price": 299}]
    },

    # --- ROW 6: Tools & VPN ---
    "capcut": {
        "name": "CapCut Pro",
        "type": "std",
        "desc": f"🎬 **CapCut Pro**\n\n{DESC_IDPASS}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 299}]
    },
    "proton": {
        "name": "Proton VPN",
        "type": "std",
        "desc": f"🛡 **Proton VPN**\n\n{DESC_IDPASS}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 299}]
    },

    # --- ROW 7: Video Streaming ---
    "prime": {
        "name": "Prime Video",
        "type": "std",
        "desc": f"📦 **Amazon Prime Video**\n\n{DESC_IDPASS}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 49}]
    },
    "yt_prem": {
        "name": "YouTube Premium",
        "type": "invite",
        "desc": f"▶️ **YouTube Premium**\n\n{DESC_INVITE}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 29}]
    },

    # --- ROW 8: Adobe & MS ---
    "adobe": {
        "name": "Adobe Creative Cloud",
        "type": "invite", 
        "desc": f"🎨 **Adobe All Apps**\n\n{DESC_INVITE}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 499}]
    },
    "ms365": {
        "name": "Microsoft 365",
        "type": "std",
        "desc": f"💻 **Microsoft 365**\n\n{DESC_IDPASS}",
        "plans": [{"id": "life", "label": "Lifetime", "price": 499}]
    },

    # --- ROW 9: Full Accounts ---
    "gemini_pro": {
        "name": "Gemini Pro Full",
        "type": "std",
        "desc": f"🤖 **Gemini Pro (Account)**\n\n{DESC_IDPASS}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 99}]
    },
    "google_one": {
        "name": "Google One",
        "type": "invite",
        "desc": f"☁️ **Google One Storage**\n\n{DESC_INVITE}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 49}]
    },

    # --- ROW 10: Misc ---
    "times_prime": {
        "name": "Times Prime",
        "type": "std",
        "desc": f"🎁 **Times Prime Code**\n\nActivation Code Provided.",
        "plans": [{"id": "1y", "label": "1 Year", "price": 199}]
    },
    "lovable": {
        "name": "Lovable AI",
        "type": "invite",
        "desc": f"❤️ **Lovable AI**\n\n{DESC_INVITE}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 599}]
    },

    # --- ROW 11: More VPNs ---
    "surfshark": {
        "name": "Surfshark VPN",
        "type": "std",
        "desc": f"🦈 **Surfshark VPN**\n\n{DESC_IDPASS}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 69}]
    },
    "octohide": {
        "name": "Octohide VPN",
        "type": "invite",
        "desc": f"🛡 **Octohide VPN**\n\n{DESC_INVITE}",
        "plans": [{"id": "3m", "label": "3 Months", "price": 99}]
    },
    
    # --- Other Services ---
    "crunchy": {
        "name": "Crunchyroll Mega Fan",
        "type": "std",
        "desc": f"🍿 **Crunchyroll**\n\n{DESC_IDPASS}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 49}]
    },
    "duolingo": {
        "name": "Super Duolingo",
        "type": "invite",
        "desc": f"🦉 **Super Duolingo**\n\n{DESC_INVITE}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 40}]
    }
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
    # 1. Drama Folder Button (Top)
    buttons = [[InlineKeyboardButton("🎬 Short Drama Apps 📂", callback_data="open_drama")]]
    
    # 2. Main Services Grid
    keys = list(SERVICES.keys())
    # Loop to create rows of 2
    for i in range(0, len(keys), 2):
        row = []
        # Button 1
        key1 = keys[i]
        row.append(InlineKeyboardButton(SERVICES[key1]["name"], callback_data=f"srv|{key1}"))
        # Button 2 (if exists)
        if i + 1 < len(keys):
            key2 = keys[i+1]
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

# --- BOT COMMANDS ---
@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_photo(
        START_IMAGE_URL, 
        caption=f"Hey, **{message.from_user.first_name}**\n\n🌟 **Welcome to Jarvis Bazar!**\n💳 Securely make payments using UPI!\n\n👇 **Choose an option below:**", 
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
        await callback.message.edit_caption("🛒 **Select a Service**\nChoose a category or service below:", reply_markup=get_services_keyboard())

    elif data == "open_drama":
        await callback.message.edit_caption("📂 **Short Drama Apps**\n\nSelect an app to purchase:", reply_markup=get_drama_keyboard())

    elif data == "terms":
        await callback.answer("Policy: No Refunds after delivery.", show_alert=True)

    # Product Details (Main List)
    elif data.startswith("srv|"):
        key = data.split("|")[1]
        srv = SERVICES[key]
        btns = []
        for plan in srv["plans"]:
            btns.append([InlineKeyboardButton(f"⏱ {plan['label']} - ₹{plan['price']}", callback_data=f"pay|{key}|{plan['id']}")])
        btns.append([InlineKeyboardButton("🔙 Back", callback_data="open_shop")])
        
        await callback.message.edit_caption(f"**{srv['name']}**\n\n{srv['desc']}\n\n👇 **Select duration:**", reply_markup=InlineKeyboardMarkup(btns))

    # Payment QR Show (Universal Logic)
    elif data.startswith("pay|") or data.startswith("payshort|"):
        is_short = "payshort" in data
        key = data.split("|")[1]
        
        # Determine Name, Price, ID
        if is_short:
            name = DRAMA_APPS[key]["name"]
            price = DRAMA_APPS[key]["price"]
            label = "Lifetime"
            plan_id = "short"
        else:
            plan_id = data.split("|")[2]
            srv = SERVICES[key]
            plan = next(p for p in srv["plans"] if p["id"] == plan_id)
            name = srv["name"]
            price = plan["price"]
            label = plan["label"]

        text = (
            f"💳 **Place Your Order**\n\n"
            f"Service: **{name}**\n"
            f"Plan: **{label}**\n"
            f"Amount: **₹{price}**\n"
            f"Order ID: `JBZR{uid}X{plan_id}`\n\n"
            f"⏰ Pay within 10 minutes.\n"
            f"👇 **Scan QR or Pay to:**\n`{UPI_ID}`"
        )
        
        # Setup State
        USER_STATE[uid] = {"step": ST_PHOTO, "key": key, "is_short": is_short, "plan_id": plan_id}

        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Check Payment (Submit Proof)", callback_data="ask_proof")],
            [InlineKeyboardButton("🔙 Back", callback_data="open_drama" if is_short else f"srv|{key}")]
        ])
        
        await callback.message.edit_media(InputMediaPhoto(QR_IMAGE_URL, caption=text), reply_markup=btns)

    elif data == "ask_proof":
        await callback.message.edit_caption("📸 **Upload Payment Screenshot**\n\nPlease send the screenshot of your payment now.", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel")]]))

    elif data == "cancel":
        if uid in USER_STATE: del USER_STATE[uid]
        await callback.message.delete()
        await client.send_message(uid, "❌ Cancelled.", reply_markup=get_start_keyboard())

    # --- ADMIN ACTIONS ---
    elif data.startswith("adm_"):
        action = data.split("|")[0]
        target_uid = int(data.split("|")[1])

        if action == "adm_inv": # Invite Sent
            await client.send_message(target_uid, "✅ **Order Completed!**\n\nWe have sent the Invite Link to your Email.\nPlease check your Inbox/Spam folder.")
            await callback.edit_message_caption("✅ **Invite Sent.**")

        elif action == "adm_std": # Standard (ID/Pass)
            USER_STATE[ADMIN_ID] = {"step": ST_ADMIN_TXT, "target": target_uid}
            await callback.edit_message_caption("✍️ **Enter ID/Pass to send:**")

        elif action == "adm_otp": # Ask Number
            await client.send_message(target_uid, "✅ **Payment Accepted!**\n\nPlease send your **Mobile Number** now.")
            USER_STATE[target_uid] = {"step": ST_WAIT_NUM}
            await callback.edit_message_caption("⏳ **Waiting for User Number...**")

        elif action == "adm_reqotp": # Ask OTP
            await client.send_message(target_uid, "🔔 **OTP Requested!**\n\nPlease send the **OTP**.")
            USER_STATE[target_uid] = {"step": ST_WAIT_OTP}
            await callback.edit_message_caption("⏳ **Waiting for OTP...**")

        elif action == "adm_suc": # Success
            await client.send_message(target_uid, "✅ **Login Successful!**\n\nThank you for purchasing.")
            await callback.edit_message_caption("✅ **Success.**")

        elif action == "adm_rej": # Reject
            await client.send_message(target_uid, "❌ **Payment Rejected.**\nContact Admin.")
            await callback.edit_message_caption("❌ **Rejected.**")

# --- USER MESSAGE HANDLER ---
@app.on_message(filters.photo | filters.text)
async def handle_msg(client, message):
    uid = message.from_user.id

    # --- ADMIN TEXT INPUT LOGIC ---
    if uid == ADMIN_ID and uid in USER_STATE and USER_STATE[uid]["step"] == ST_ADMIN_TXT:
        target_uid = USER_STATE[uid]["target"]
        text_to_send = message.text
        await client.send_message(target_uid, f"✅ **Order Delivered!**\n\nHere are your details:\n`{text_to_send}`\n\nThank you!")
        await message.reply("✅ **Sent to User.**")
        del USER_STATE[ADMIN_ID]
        return

    # --- USER PURCHASE FLOW ---
    if uid not in USER_STATE: return
    state = USER_STATE[uid]
    step = state["step"]

    # Step 1: User sends Screenshot
    if step == ST_PHOTO:
        if not message.photo: 
            await message.reply("⚠️ Please send a Photo (Screenshot).")
            return
        state["pid_proof"] = message.photo.file_id
        state["step"] = ST_UTR
        await message.reply("📝 **Screenshot Received.**\n\nNow please type the **UTR / Transaction ID**:")

    # Step 2: User sends UTR -> Check Product Type
    elif step == ST_UTR:
        if not message.text: return
        state["utr"] = message.text
        
        # Determine Service Type
        if state.get("is_short"):
            srv_type = "std" # Drama apps behave like ID/Pass
        else:
            srv_key = state["key"]
            srv_type = SERVICES[srv_key]["type"]

        # If it's an INVITE product -> Ask for Email
        if srv_type == "invite":
            state["step"] = ST_WAIT_EMAIL
            await message.reply("📧 **Payment Verified!**\n\nTo activate this subscription, please enter your **Email Address**:")
        
        # If it's OTP or STD -> Send to Admin immediately
        else:
            await send_proof_to_admin(client, uid, state)
            await message.reply("✅ **Details Submitted!**\nPlease wait for Admin approval.")
            if srv_type == "std": del USER_STATE[uid]

    # Step 3: Email (Invite products)
    elif step == ST_WAIT_EMAIL:
        state["email"] = message.text
        await send_proof_to_admin(client, uid, state)
        await message.reply("✅ **Details Submitted!**\nAdmin will send the invite shortly.")
        del USER_STATE[uid]

    # Step 4: Number (OTP Flow)
    elif step == ST_WAIT_NUM:
        await client.send_message(ADMIN_ID, f"📱 **User Number:** `{message.text}`\nUser: {uid}", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Request OTP", callback_data=f"adm_reqotp|{uid}")]]))
        await message.reply("✅ Sent to Admin. Waiting for OTP request...")

    # Step 5: OTP (OTP Flow)
    elif step == ST_WAIT_OTP:
        await client.send_message(ADMIN_ID, f"🔑 **OTP:** `{message.text}`\nUser: {uid}", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Confirm Login", callback_data=f"adm_suc|{uid}")]]))
        await message.reply("✅ OTP Sent to Admin.")
        del USER_STATE[uid]

async def send_proof_to_admin(client, uid, state):
    # Fetch details based on Short Drama or Main Service
    if state.get("is_short"):
        name = DRAMA_APPS[state["key"]]["name"]
        price = DRAMA_APPS[state["key"]]["price"]
        label = "Lifetime"
        srv_type = "std"
    else:
        srv = SERVICES[state["key"]]
        plan_id = state["plan_id"]
        plan = next(p for p in srv["plans"] if p["id"] == plan_id)
        name = srv["name"]
        price = plan["price"]
        label = plan["label"]
        srv_type = srv["type"]
    
    caption = (
        f"🚨 **NEW ORDER** 🚨\n\n"
        f"👤 User: `{uid}`\n"
        f"🛒 Item: **{name}**\n"
        f"📅 Plan: {label}\n"
        f"💰 Price: ₹{price}\n"
        f"🧾 UTR: `{state['utr']}`"
    )

    btns = []
    if srv_type == "invite":
        caption += f"\n📧 **Email:** `{state.get('email', 'N/A')}`"
        btns.append([InlineKeyboardButton("✅ Invite Sent (Close Order)", callback_data=f"adm_inv|{uid}")])
    
    elif srv_type == "otp":
        btns.append([InlineKeyboardButton("✅ Approve (Ask Number)", callback_data=f"adm_otp|{uid}")])
    
    else: # std
        btns.append([InlineKeyboardButton("✅ Approve (Send Creds)", callback_data=f"adm_std|{uid}")])
    
    btns.append([InlineKeyboardButton("❌ Reject Payment", callback_data=f"adm_rej|{uid}")])

    await client.send_photo(ADMIN_ID, state["pid_proof"], caption=caption, reply_markup=InlineKeyboardMarkup(btns))

print("Bot with COMPLETE Services Running...")
app.run()
