import asyncio
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery, InputMediaPhoto

# --- CONFIGURATION ---
API_ID = 25609334
API_HASH = "ad0ff353206ea1ebce1ab8bfca9f3f7b"
BOT_TOKEN = "8038919105:AAHvf-boHewHQlS9JJDNpztvWNSmkW2qRCk"

# ⚠️ ADMIN ID (Numbers Only)
ADMIN_ID = 8217013403
UPI_ID = "the.luckyxrajakumar@fam"     

# Images
QR_IMAGE_URL = "https://files.catbox.moe/waawkz.jpg" 
START_IMAGE_URL = "https://files.catbox.moe/8ietvv.jpg"
USDT_ADDRESS = "TXxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" 
USD_RATE = 87 

app = Client("SilentStore", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# --- MEMORY & STATES ---
USER_STATE = {}
# State Constants
ST_PHOTO = 1
ST_UTR = 2
ST_WAIT_NUM = 3   # Waiting for User to send Number
ST_WAIT_OTP = 4   # Waiting for User to send OTP
ST_ADMIN_TXT = 5  # Admin typing Creds

# --- DESCRIPTIONS ---
DESC_JIO = (
    "To activate your subscription, you will need to provide:\n\n"
    "- Your mobile number\n"
    "- The OTP (from JioFiber) sent to that number\n\n"
    "We will link your mobile number with JioFiber to activate your subscription.\n\n"
    "✔️ 100% Secure & Trusted"
)

# --- PRODUCTS DATA ---
# 'type': 'otp' (For Mobile/OTP flow) or 'std' (For ID/Pass flow)
SERVICES = {
    "spotify": {
        "name": "Spotify Premium",
        "type": "std",
        "currency": "$", # Special flag for Dollar only
        "desc": (
            "📱 **Spotify Premium Plans**\n"
            "🎵 Ad-Free • High Audio • Offline\n\n"
            "✔️ **Lite ($2.5):** 1 Acc, ~160kbps\n"
            "✔️ **Standard ($4):** 1 Acc, ~320kbps, Offline\n"
            "✔️ **Platinum ($6):** 3 Accs, Lossless, AI DJ"
        ),
        "plans": [
            {"id": "lite", "label": "✔️ Lite Plan", "price": 2.5},
            {"id": "std", "label": "✔️ Standard Plan", "price": 4},
            {"id": "plat", "label": "✔️ Platinum Plan", "price": 6}
        ]
    },
    "netflix": {
        "name": "Netflix (Shared)",
        "type": "std",
        "desc": "🎬 **Netflix 4K Shared**\n• 1 Profile with PIN\n• TV/Mobile/Laptop",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 99}]
    },
    "hotstar_sup": {
        "name": "Hotstar Super",
        "type": "otp",
        "desc": DESC_JIO,
        "plans": [{"id": "1m", "label": "📺 Super 1 Month", "price": 60}]
    },
    "hotstar_prem": {
        "name": "Hotstar Premium",
        "type": "otp", # Assuming OTP login for single device too
        "desc": "🎬 **Hotstar Premium**\n• 4K UHD • Ad-free • Mobile/TV/Laptop",
        "plans": [
            {"id": "1m", "label": "💎 1 Month", "price": 79},
            {"id": "3m", "label": "💎 3 Months", "price": 199}
        ]
    },
    "sonyliv": {
        "name": "SonyLIV (4K)",
        "type": "otp",
        "desc": DESC_JIO,
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 60}]
    },
    "zee5": {
        "name": "Zee5 Premium",
        "type": "otp",
        "desc": DESC_JIO,
        "plans": [{"id": "1y", "label": "⏱️ 1 Year", "price": 199}]
    },
    "hoichoi": {
        "name": "Hoichoi Premium",
        "type": "otp",
        "desc": DESC_JIO,
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 40}]
    },
    "prime": {
        "name": "Amazon Prime",
        "type": "std",
        "desc": "Activated on your Email.\n1 Month = Shared | 6 Month = Private",
        "plans": [
            {"id": "1m", "label": "⏱️ 1 Month", "price": 49},
            {"id": "6m", "label": "⏱️ 6 Months", "price": 99}
        ]
    },
    "yt_prem": {
        "name": "YouTube Premium",
        "type": "std",
        "desc": "Family Invite or Account.\n⚠️ 12-Month Family restriction applies.",
        "plans": [
            {"id": "inv", "label": "📩 Invite 1M", "price": 29},
            {"id": "fam", "label": "👨‍👩‍👧 Family Acc 1M", "price": 59},
            {"id": "ind", "label": "👤 Individual 1M", "price": 59}
        ]
    },
    "crunchy": {
        "name": "Crunchyroll",
        "type": "std",
        "desc": "🎬 **Crunchyroll Mega Fan**\nSingle Device Access (Shared)",
        "plans": [
            {"id": "1m", "label": "1 Month", "price": 49},
            {"id": "3m", "label": "3 Months", "price": 99},
            {"id": "6m", "label": "6 Months", "price": 149},
            {"id": "12m", "label": "12 Months", "price": 199}
        ]
    },
    "gemini": {
        "name": "Gemini AI",
        "type": "std",
        "desc": "Google One Family Invite / Account",
        "plans": [
            {"id": "2tb_1m", "label": "☁️ 2TB + AI (1M)", "price": 35},
            {"id": "2tb_1y", "label": "☁️ 2TB + AI (1Y)", "price": 150},
            {"id": "ultra_1m", "label": "⚡ Ultra 1 Month", "price": 999}
        ]
    },
    "chatgpt": {
        "name": "ChatGPT",
        "type": "std",
        "desc": "On your Email.",
        "plans": [
            {"id": "plus", "label": "➕ Plus (1 Month)", "price": 299},
            {"id": "go", "label": "🚀 Go (1 Year)", "price": 249}
        ]
    },
    "canva": {
        "name": "Canva Pro",
        "type": "std",
        "desc": "Education Invite on Email.",
        "plans": [
            {"id": "1m", "label": "1 Month", "price": 25},
            {"id": "6m", "label": "6 Months", "price": 70},
            {"id": "12m", "label": "1 Year", "price": 90}
        ]
    },
    "coursera": {
        "name": "Coursera Premium",
        "type": "std",
        "desc": "🎓 Learn without limits.\n1 Year Subscription.",
        "plans": [{"id": "1y", "label": "⏱️ 1 Year", "price": 1299}]
    },
    "applemusic": {
        "name": "Apple Music",
        "type": "std",
        "desc": "🎵 Stream Ad-free music.",
        "plans": [{"id": "6m", "label": "⏱️ 6 Months", "price": 399}]
    },
    "linkedin": {
        "name": "LinkedIn Career",
        "type": "std",
        "desc": "💼 Boost your career.",
        "plans": [{"id": "3m", "label": "⏱️ 3 Months", "price": 299}]
    },
    "capcut": {
        "name": "CapCut Pro",
        "type": "std",
        "desc": "🎬 Video Editing Unlocked.",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 299}]
    },
    "proton": {
        "name": "Proton VPN",
        "type": "std",
        "desc": "🔒 Secure & Private. On Mail.",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 299}]
    },
    "appletv": {
        "name": "Apple TV+",
        "type": "std",
        "desc": "🍎 Apple Originals.",
        "plans": [{"id": "6m", "label": "⏱️ 6 Months", "price": 399}]
    },
    # SHORT DRAMA APPS
    "quicktv": {
        "name": "Quick TV",
        "type": "std",
        "desc": "📺 Short Drama App",
        "plans": [{"id": "sub", "label": "Subscription", "price": 29}]
    },
    "kukutv": {
        "name": "Kuku TV",
        "type": "std",
        "desc": "📺 Short Drama App",
        "plans": [{"id": "sub", "label": "Subscription", "price": 29}]
    },
    "dash": {
        "name": "Dash Reels",
        "type": "std",
        "desc": "📺 Short Drama App",
        "plans": [{"id": "sub", "label": "Subscription", "price": 29}]
    }
}

# --- HELPER: KEYBOARDS ---
def get_start_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🛒 Premium Store", callback_data="open_shop")],
        [InlineKeyboardButton("🎬 Short Drama Apps", callback_data="open_drama")],
        [InlineKeyboardButton("📋 Terms of Service", callback_data="terms")],
        [InlineKeyboardButton("📞 Contact", url=f"tg://user?id={ADMIN_ID}"), InlineKeyboardButton("🆘 Help", callback_data="help")]
    ])

def get_services_keyboard(category="main"):
    buttons = []
    # Filter for Drama vs Main
    drama_keys = ["quicktv", "kukutv", "dash"]
    
    for key, data in SERVICES.items():
        if category == "drama" and key in drama_keys:
            buttons.append(InlineKeyboardButton(data["name"], callback_data=f"srv|{key}"))
        elif category == "main" and key not in drama_keys:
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
        "💳 **Securely make payments using UPI!**\n\n"
        "👇 **Choose an option below:**"
    )
    await message.reply_photo(START_IMAGE_URL, caption=text, reply_markup=get_start_keyboard())

# --- CALLBACKS ---
@app.on_callback_query()
async def callbacks(client, callback: CallbackQuery):
    data = callback.data
    uid = callback.from_user.id
    
    # 1. MAIN MENU
    if data == "main_menu":
        text = f"Hey, {callback.from_user.first_name}\n\n🌟 **Welcome to Silent Store!**"
        try: await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption=text), reply_markup=get_start_keyboard())
        except: await callback.message.delete(); await client.send_photo(uid, START_IMAGE_URL, caption=text, reply_markup=get_start_keyboard())

    # 2. OPEN SHOPS
    elif data == "open_shop":
        text = "🛒 **Select a Service**"
        try: await callback.message.edit_caption(text, reply_markup=get_services_keyboard("main"))
        except: await callback.message.delete(); await client.send_photo(uid, START_IMAGE_URL, caption=text, reply_markup=get_services_keyboard("main"))

    elif data == "open_drama":
        text = "🎬 **Short Drama Apps**"
        try: await callback.message.edit_caption(text, reply_markup=get_services_keyboard("drama"))
        except: pass

    # 3. SHOW PLANS
    elif data.startswith("srv|"):
        key = data.split("|")[1]
        service = SERVICES[key]
        
        # Check currency type
        is_usd = service.get("currency") == "$"
        
        text = f"**{service['name']}**\n\n{service['desc']}\n\nSelect duration:"
        btns = []
        for plan in service["plans"]:
            price_tag = f"${plan['price']}" if is_usd else f"₹{plan['price']}"
            btns.append([InlineKeyboardButton(f"{plan['label']} - {price_tag}", callback_data=f"meth|{key}|{plan['id']}")])
        
        btns.append([InlineKeyboardButton("🔙 Back", callback_data="open_shop")])
        try: await callback.message.edit_caption(text, reply_markup=InlineKeyboardMarkup(btns))
        except: pass

    # 4. PAYMENT METHOD
    elif data.startswith("meth|"):
        _, key, plan_id = data.split("|")
        service = SERVICES[key]
        plan = next(p for p in service["plans"] if p["id"] == plan_id)
        
        # Currency Logic
        if service.get("currency") == "$":
            inr_price = "N/A" # Spotify logic: only USD shown mostly, but payment needs amount.
            # Assuming user pays equivalent INR or USDT. 
            # Let's fix calculation for display:
            usd_price = plan['price']
            inr_calc = round(usd_price * USD_RATE) # Calculate INR for UPI users
            price_display = f"${usd_price} (approx ₹{inr_calc})"
        else:
            inr_price = plan['price']
            usd_price = round(inr_price / USD_RATE, 2)
            price_display = f"₹{inr_price} / ${usd_price}"

        text = (
            f"💳 **Payment Selection**\n\n"
            f"**Service:** {service['name']}\n"
            f"**Plan:** {plan['label']}\n"
            f"**Price:** {price_display}\n\n"
            f"👇 **Select Payment Method:**"
        )
        
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("🇮🇳 UPI (INR)", callback_data=f"pay|{key}|{plan_id}|UPI")],
            [InlineKeyboardButton("💲 USDT (Crypto)", callback_data=f"pay|{key}|{plan_id}|USDT")],
            [InlineKeyboardButton("🔙 Back", callback_data=f"srv|{key}")]
        ])
        try: await callback.message.edit_caption(text, reply_markup=btns)
        except: await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption=text), reply_markup=btns)

    # 5. SHOW QR
    elif data.startswith("pay|"):
        _, key, plan_id, method = data.split("|")
        service = SERVICES[key]
        plan = next(p for p in service["plans"] if p["id"] == plan_id)
        
        # Calculate final amount
        if service.get("currency") == "$":
            amt_usd = plan['price']
            amt_inr = round(amt_usd * USD_RATE)
        else:
            amt_inr = plan['price']
            amt_usd = round(amt_inr / USD_RATE, 2)

        if method == "UPI":
            text = (
                f"💳 **Payment Request (UPI)**\n━━━━━━━━━━━━━━\n"
                f"🛒 **Item:** {service['name']}\n💰 **Pay Amount:** ₹{amt_inr}\n━━━━━━━━━━━━━━\n"
                f"👇 **UPI ID:**\n`{UPI_ID}`\n\nScan QR or Copy UPI ID."
            )
            media = InputMediaPhoto(QR_IMAGE_URL, caption=text)
        else:
            text = (
                f"💲 **Payment Request (USDT)**\n━━━━━━━━━━━━━━\n"
                f"🛒 **Item:** {service['name']}\n💰 **Pay Amount:** ${amt_usd}\n━━━━━━━━━━━━━━\n"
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
        USER_STATE[uid] = {"step": ST_PHOTO, "key": key, "plan_id": plan_id, "method": method}
        text = "📸 **Upload Proof**\n\nPlease send the **Screenshot** of payment."
        try: await callback.message.edit_caption(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Cancel", callback_data="cancel")]]))
        except: await callback.message.delete(); await callback.message.reply_text(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Cancel", callback_data="cancel")]]))

    # 7. TERMS & HELP
    elif data == "terms":
        text = "📋 **POLICIES**\n\n• **Refund:** If not delivered in 48hrs.\n• **No Refund:** After delivery.\n• **Support:** @SilentStoreSupportBot"
        btns = InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="main_menu")]])
        try: await callback.message.edit_caption(text, reply_markup=btns)
        except: pass

    elif data == "cancel":
        if uid in USER_STATE: del USER_STATE[uid]
        await callback.message.delete()
        await client.send_photo(uid, START_IMAGE_URL, caption="👋 **Welcome Back!**", reply_markup=get_start_keyboard())

    # --- ADMIN ACTIONS (The Advanced Logic) ---
    
    # A. STANDARD APPROVAL (Login/Pass)
    elif data.startswith("appr_std|"):
        target_uid = int(data.split("|")[1])
        USER_STATE[ADMIN_ID] = {"step": ST_ADMIN_TXT, "target": target_uid}
        await callback.message.edit_caption("✍️ **Standard Order**\nEnter ID/Password/Code to send to user:")

    # B. OTP FLOW START (Ask Number)
    elif data.startswith("appr_otp|"):
        target_uid = int(data.split("|")[1])
        # Send message to user
        try:
            await client.send_message(target_uid, "🔔 **Admin Accepted Payment!**\n\nPlease send your **Mobile Number** to proceed.")
            USER_STATE[target_uid] = {"step": ST_WAIT_NUM} # User is now waiting to send number
            await callback.message.edit_caption("⏳ **Waiting for User Number...**")
        except:
            await callback.message.edit_caption("❌ Failed to contact user.")

    # C. REQUEST OTP (After getting number)
    elif data.startswith("req_otp|"):
        target_uid = int(data.split("|")[1])
        try:
            await client.send_message(target_uid, "🔔 **OTP Requested!**\n\nPlease send the **OTP** received on your mobile.")
            USER_STATE[target_uid] = {"step": ST_WAIT_OTP} # User is now waiting to send OTP
            await callback.message.edit_caption("⏳ **Waiting for User OTP...**")
        except:
             await callback.message.edit_caption("❌ Failed.")

    # D. CONFIRM SUCCESS (Final Step)
    elif data.startswith("conf_suc|"):
        target_uid = int(data.split("|")[1])
        try:
            await client.send_message(target_uid, "✅ **Order Successful!**\n\nLogin Complete. Enjoy your service! 🎉")
            await callback.message.edit_caption("✅ **Order Closed (Success).**")
        except:
            await callback.message.edit_caption("❌ Failed.")

    # E. REJECT
    elif data.startswith("rej|"):
        target_uid = int(data.split("|")[1])
        try: await client.send_message(target_uid, "❌ **Payment Rejected.**\nContact support if this is a mistake.")
        except: pass
        await callback.message.edit_caption("❌ **Order Rejected.**")

# --- MESSAGES HANDLER ---
@app.on_message(filters.photo | filters.text)
async def handle_msg(client, message):
    uid = message.from_user.id
    
    # 1. ADMIN TYPING CREDENTIALS
    if uid == ADMIN_ID and uid in USER_STATE:
        st = USER_STATE[uid]
        if st["step"] == ST_ADMIN_TXT:
            target = st["target"]
            try:
                await client.send_message(target, f"✅ **Order Delivered!**\n\n`{message.text}`\n\nThanks for shopping!")
                await message.reply("✅ **Sent to User!**")
            except: await message.reply("⚠️ Error sending to user.")
            del USER_STATE[ADMIN_ID]
            return

    # 2. USER MESSAGES
    if uid not in USER_STATE: return
    state = USER_STATE[uid]
    step = state["step"]

    # STEP: PHOTO UPLOAD
    if step == ST_PHOTO:
        if not message.photo: return
        state["pid_proof"] = message.photo.file_id
        state["step"] = ST_UTR
        await message.reply("🔢 **Received!** Now enter **UTR / Transaction Hash**:")

    # STEP: UTR ENTERED (Send to Admin)
    elif step == ST_UTR:
        if not message.text: return
        
        srv_key = state["key"]
        srv = SERVICES[srv_key]
        plan = next(p for p in srv["plans"] if p["id"] == state["plan_id"])
        
        # Decide Button Type based on Service Type
        if srv.get("type") == "otp":
            # OTP Flow Buttons
            btn_cb = f"appr_otp|{uid}"
            btn_txt = "✅ Approve (Ask Number)"
        else:
            # Standard Flow Buttons
            btn_cb = f"appr_std|{uid}"
            btn_txt = "✅ Approve (Send Creds)"

        cap = (
            f"🔔 **NEW ORDER**\n"
            f"👤: {message.from_user.mention} (`{uid}`)\n"
            f"🛒: {srv['name']} - {plan['label']}\n"
            f"💰: {plan['price']}\n"
            f"🔢: `{message.text}`"
        )
        
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton(btn_txt, callback_data=btn_cb)],
            [InlineKeyboardButton("❌ Reject", callback_data=f"rej|{uid}")]
        ])
        
        try:
            await client.send_photo(ADMIN_ID, state["pid_proof"], caption=cap, reply_markup=btns)
            await message.reply("✅ **Proof Sent!** Please wait for Admin approval.")
        except: await message.reply("⚠️ Error sending to Admin.")
        
        # Don't delete state yet if OTP flow might happen, but here we clear to wait for admin trigger
        if srv.get("type") == "std":
            del USER_STATE[uid]
        # For OTP flow, we effectively clear "upload" state, logic resumes when admin clicks button

    # STEP: USER SENDS NUMBER (OTP Flow)
    elif step == ST_WAIT_NUM:
        txt = message.text
        await client.send_message(ADMIN_ID, f"📱 **User Number:** `{txt}`\n👤: {message.from_user.mention}", 
                                  reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Request OTP", callback_data=f"req_otp|{uid}")]]))
        await message.reply("✅ **Sent to Admin.** Waiting for them to request OTP...")

    # STEP: USER SENDS OTP (OTP Flow)
    elif step == ST_WAIT_OTP:
        txt = message.text
        await client.send_message(ADMIN_ID, f"🔑 **User OTP:** `{txt}`\n👤: {message.from_user.mention}",
                                  reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Confirm Success", callback_data=f"conf_suc|{uid}")]]))
        await message.reply("✅ **OTP Sent!** verifying...")
        del USER_STATE[uid] # Done from user side logic

print("Bot deployed...")
app.run()
