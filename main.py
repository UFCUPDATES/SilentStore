import asyncio
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery, InputMediaPhoto

# --- CONFIGURATION (Apni Details Bharein) ---
API_ID = 25609334
API_HASH = "ad0ff353206ea1ebce1ab8bfca9f3f7b"
BOT_TOKEN = "8326967306:AAEelrj8-8edm9Ebd4rMiFdCDW8YnWlvnQU"

# ⚠️ APNA ADMIN ID YAHAN DAALEIN (Numbers only)
ADMIN_ID = 8217013403
UPI_ID = "the.luckyxrajakumar@fam"     

# Images
QR_IMAGE_URL = "https://files.catbox.moe/waawkz.jpg" 
START_IMAGE_URL = "https://files.catbox.moe/8ietvv.jpg"
USDT_ADDRESS = "TXxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" 
USD_RATE = 87 

app = Client("SilentStore", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# --- MEMORY (Temporary Storage) ---
USER_STATE = {}

# --- TEXT TEMPLATES (Video Style) ---
DESC_OTP = "To activate, provide:\n- Mobile Number\n- OTP from JioFiber\n✅ 100% Secure & Trusted"
DESC_EMAIL_ACT = "We will activate the subscription on your email.\nReq: Email & Password"
DESC_INVITE = "You will receive a Family Invite on your email."
DESC_CREDENTIALS = "We will provide you with an email and password."

# --- PRODUCTS DATA ---
SERVICES = {
    "hotstar": {
        "name": "Hotstar Super",
        "desc": DESC_OTP,
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 40}]
    },
    "hoichoi": {
        "name": "Hoichoi Premium",
        "desc": DESC_OTP,
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 40}]
    },
    "zee5": {
        "name": "Zee5 Premium",
        "desc": DESC_OTP,
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 40}, {"id": "1y", "label": "⏱️ 1 Year", "price": 200}]
    },
    "canva": {
        "name": "Canva Premium (edu)",
        "desc": "Provide email for invite.",
        "plans": [
            {"id": "1m", "label": "⏱️ 1 Month", "price": 25},
            {"id": "3m", "label": "⏱️ 3 Months", "price": 40},
            {"id": "6m", "label": "⏱️ 6 Months", "price": 70},
            {"id": "12m", "label": "⏱️ 12 Months", "price": 90}
        ]
    },
    "gemini": {
        "name": "Gemini Premium + 2TB",
        "desc": DESC_INVITE,
        "plans": [{"id": "1y", "label": "⏱️ 1 Year Shared", "price": 150}, {"id": "1m", "label": "⏱️ 1 Month", "price": 35}]
    },
    "yt_prem": {
        "name": "YouTube Premium",
        "desc": DESC_INVITE,
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 25}]
    },
    "sonyliv": {
        "name": "SonyLiv Premium",
        "desc": DESC_OTP,
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 40}]
    },
    "prime": {
        "name": "Prime Video",
        "desc": "Shared account access.",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 25}, {"id": "6m", "label": "⏱️ 6 Months", "price": 175}]
    },
    "crunchy": {
        "name": "Crunchyroll Mega Fan",
        "desc": DESC_CREDENTIALS,
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 40}]
    },
    "family": {
        "name": "Family Plans",
        "desc": "Cheap family plans.",
        "plans": [{"id": "yt_fam", "label": "📺 YouTube Fam", "price": 75}, {"id": "prime_fam", "label": "📦 Prime Fam", "price": 75}]
    },
    "amz_shop": {
        "name": "Amazon Prime (Shop)",
        "desc": DESC_EMAIL_ACT,
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 70}]
    },
    "octo": {
        "name": "Octohide VPN",
        "desc": DESC_EMAIL_ACT,
        "plans": [{"id": "3m", "label": "⏱️ 3 Months", "price": 60}]
    },
    "adobe": {
        "name": "Adobe Creative Cloud",
        "desc": DESC_EMAIL_ACT,
        "plans": [{"id": "4m", "label": "⏱️ 4 Months", "price": 200}]
    },
    "duo": {
        "name": "Super Duolingo",
        "desc": "Select duration:",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 40}]
    },
    "lovable": {
        "name": "Lovable AI Pro",
        "desc": "Select duration:",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 50}]
    },
    "cosine": {
        "name": "Cosine Professional",
        "desc": DESC_EMAIL_ACT,
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 50}]
    }
}

# --- HELPER: KEYBOARDS ---
def get_start_keyboard():
    # Removed Coins and Referral buttons
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🛒 Premium Store", callback_data="open_shop")],
        [InlineKeyboardButton("📋 Terms of Service", callback_data="terms")],
        [InlineKeyboardButton("📞 Contact ↗", url=f"tg://user?id={ADMIN_ID}"), InlineKeyboardButton("🆘 Help", callback_data="help")]
    ])

def get_services_keyboard():
    buttons = []
    for key, data in SERVICES.items():
        buttons.append(InlineKeyboardButton(data["name"], callback_data=f"srv|{key}"))
    grid = [buttons[i:i+2] for i in range(0, len(buttons), 2)]
    grid.append([InlineKeyboardButton("🔙 Back to Main Menu", callback_data="main_menu")])
    return InlineKeyboardMarkup(grid)

# --- BOT COMMANDS ---
@app.on_message(filters.command("start"))
async def start_command(client, message):
    text = (
        f"Hey, {message.from_user.first_name}\n\n"
        "🌟 **Welcome to Silent Store Payment Bot!**\n"
        "🌟\n"
        "💳 **Securely make payments using UPI!**\n\n"
        "👇 **Choose an option below:**"
    )
    
    await message.reply_photo(
        photo=START_IMAGE_URL,
        caption=text,
        reply_markup=get_start_keyboard()
    )

# --- CALLBACKS ---
@app.on_callback_query()
async def callbacks(client, callback: CallbackQuery):
    data = callback.data
    uid = callback.from_user.id
    
    # 1. MAIN MENU
    if data == "main_menu":
        text = f"Hey, {callback.from_user.first_name}\n\n🌟 **Welcome to Silent Store Payment Bot!**\n👇 **Choose an option below:**"
        try: await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption=text), reply_markup=get_start_keyboard())
        except: await callback.message.delete(); await client.send_photo(uid, START_IMAGE_URL, caption=text, reply_markup=get_start_keyboard())

    # 2. OPEN SHOP
    elif data == "open_shop":
        text = "🛒 **Select a Service**\n\nChoose the streaming service you want to purchase:"
        try: await callback.message.edit_caption(text, reply_markup=get_services_keyboard())
        except: await callback.message.delete(); await client.send_photo(uid, START_IMAGE_URL, caption=text, reply_markup=get_services_keyboard())

    # 3. SERVICE SELECTED -> SHOW PLANS
    elif data.startswith("srv|"):
        key = data.split("|")[1]
        service = SERVICES[key]
        
        text = (
            f"**{service['name']}**\n\n"
            f"{service['desc']}\n\n"
            "Select duration and pricing:"
        )
        
        btns = []
        for plan in service["plans"]:
            btns.append([InlineKeyboardButton(f"{plan['label']} - ₹{plan['price']}", callback_data=f"meth|{key}|{plan['id']}")])
        
        btns.append([InlineKeyboardButton("🔙 Back to Services", callback_data="open_shop")])
        try: await callback.message.edit_caption(text, reply_markup=InlineKeyboardMarkup(btns))
        except: pass

    # 4. PLAN SELECTED -> SHOW PAYMENT METHOD
    elif data.startswith("meth|"):
        _, key, plan_id = data.split("|")
        service = SERVICES[key]
        plan = next(p for p in service["plans"] if p["id"] == plan_id)
        usd_price = round(plan['price'] / USD_RATE, 2)
        
        text = (
            f"💳 **Payment Selection**\n\n"
            f"**Service:** {service['name']}\n"
            f"**Plan:** {plan['label']}\n"
            f"**Price:** ₹{plan['price']} / ${usd_price}\n\n"
            f"👇 **Select Payment Method:**"
        )
        
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("🇮🇳 UPI (INR)", callback_data=f"pay|{key}|{plan_id}|UPI")],
            [InlineKeyboardButton("💲 USDT (Crypto)", callback_data=f"pay|{key}|{plan_id}|USDT")],
            [InlineKeyboardButton("🔙 Back", callback_data=f"srv|{key}")]
        ])
        
        try: await callback.message.edit_caption(text, reply_markup=btns)
        except: await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption=text), reply_markup=btns)

    # 5. SHOW QR / WALLET
    elif data.startswith("pay|"):
        _, key, plan_id, method = data.split("|")
        service = SERVICES[key]
        plan = next(p for p in service["plans"] if p["id"] == plan_id)
        
        if method == "UPI":
            text = (
                f"💳 **Payment Request (UPI)**\n━━━━━━━━━━━━━━\n"
                f"🛒 **Item:** {service['name']}\n💰 **Amount:** ₹{plan['price']}\n━━━━━━━━━━━━━━\n"
                f"👇 **UPI ID:**\n`{UPI_ID}`\n\nScan QR or Copy UPI ID."
            )
            media = InputMediaPhoto(QR_IMAGE_URL, caption=text)
        else:
            usd_price = round(plan['price'] / USD_RATE, 2)
            text = (
                f"💲 **Payment Request (USDT)**\n━━━━━━━━━━━━━━\n"
                f"🛒 **Item:** {service['name']}\n💰 **Amount:** ${usd_price}\n━━━━━━━━━━━━━━\n"
                f"👇 **Wallet (TRC20):**\n`{USDT_ADDRESS}`"
            )
            media = InputMediaPhoto(START_IMAGE_URL, caption=text)
            
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("📤 Submit Proof", callback_data=f"proof|{key}|{plan_id}|{method}")],
            [InlineKeyboardButton("🔙 Back", callback_data=f"meth|{key}|{plan_id}")]
        ])
        
        try: await callback.message.edit_media(media, reply_markup=btns)
        except: await callback.message.delete(); await callback.message.reply_photo(photo=(QR_IMAGE_URL if method=="UPI" else START_IMAGE_URL), caption=text, reply_markup=btns)

    # 6. ASK PROOF
    elif data.startswith("proof|"):
        _, key, plan_id, method = data.split("|")
        # Store selection in memory
        USER_STATE[uid] = {"step": "photo", "key": key, "plan_id": plan_id, "method": method}
        
        req = "Transaction Hash" if method == "USDT" else "UTR Number"
        text = f"📸 **Upload Proof**\n\nPlease upload **Screenshot** or enter **{req}**."
        
        try: await callback.message.edit_caption(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Cancel", callback_data="cancel")]]))
        except: await callback.message.delete(); await callback.message.reply_text(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Cancel", callback_data="cancel")]]))

    # 7. TERMS & HELP
    elif data == "terms":
        text = "📋 **POLICIES**\n\nFull Refund if not delivered in 48hrs."
        btns = InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="main_menu")]])
        try: await callback.message.edit_caption(text, reply_markup=btns)
        except: pass

    elif data == "help":
        text = "🆘 **Help**\n\n1. Select Service\n2. Pay via UPI/USDT\n3. Send Proof"
        btns = InlineKeyboardMarkup([[InlineKeyboardButton("📞 Contact", url=f"tg://user?id={ADMIN_ID}"), InlineKeyboardButton("🔙 Back", callback_data="main_menu")]])
        try: await callback.message.edit_caption(text, reply_markup=btns)
        except: pass
    
    elif data == "cancel":
        if uid in USER_STATE: del USER_STATE[uid]
        await callback.message.delete()
        await client.send_photo(uid, START_IMAGE_URL, caption="👋 **Welcome Back!**", reply_markup=get_start_keyboard())

    # ADMIN ACTIONS
    elif data.startswith("appr|"):
        target = int(data.split("|")[1])
        USER_STATE[ADMIN_ID] = {"step": "admin_deliver", "target": target}
        await callback.message.edit_caption("✍️ **Enter Product Details:**")

    elif data.startswith("rej|"):
        target = int(data.split("|")[1])
        await callback.message.edit_caption("❌ **Rejected.**")
        try: await client.send_message(target, "❌ Payment Rejected.")
        except: pass

# --- MESSAGES ---
@app.on_message(filters.photo | filters.text)
async def handle_msg(client, message):
    uid = message.from_user.id
    
    # A. ADMIN
    if uid == ADMIN_ID and uid in USER_STATE:
        state = USER_STATE[ADMIN_ID]
        target = state.get("target")
        
        if state["step"] == "admin_deliver":
            try:
                # 1. Send Item to User
                await client.send_message(target, f"✅ **Order Completed!**\n\n`{message.text}`\n\nThanks!")
                await message.reply("✅ **Sent to User!**")
            except: await message.reply("⚠️ Error sending to user.")
            del USER_STATE[ADMIN_ID]
        return

    # B. USER
    if uid not in USER_STATE: return
    state = USER_STATE[uid]

    if state["step"] == "photo":
        if not message.photo: return
        state["pid_proof"] = message.photo.file_id
        state["step"] = "utr"
        await message.reply("🔢 Enter UTR/Hash:")

    elif state["step"] == "utr":
        if not message.text: return
        
        srv = SERVICES[state["key"]]
        plan = next(p for p in srv["plans"] if p["id"] == state["plan_id"])
        
        cap = f"🔔 **ORDER**\n👤: {message.from_user.mention}\n🛒: {srv['name']} - {plan['label']}\n💰: ₹{plan['price']}\n🔢: `{message.text}`"
        btns = InlineKeyboardMarkup([[InlineKeyboardButton("✅ Approve", callback_data=f"appr|{uid}"), InlineKeyboardButton("❌ Reject", callback_data=f"rej|{uid}")]])
        
        try:
            await client.send_photo(ADMIN_ID, state["pid_proof"], caption=cap, reply_markup=btns)
            await message.reply("✅ **Sent to Admin!** Please wait.")
        except: await message.reply("⚠️ Error sending to Admin.")
        del USER_STATE[uid]

print("Bot deployed...")
app.run()
