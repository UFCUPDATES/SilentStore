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
SERVICES = {
    # --- SPOTIFY PREMIUM ---
    "spotify": {
        "name": "Spotify Premium",
        "type": "std",
        "desc": "📱 **Spotify Premium**\n\n🎵 Ad-Free Music • Better Sound • Smooth Experience\n\n⚡️ Stable Access • Instant Setup\n📩 **Order Now:** @SellerSilent_Official\n\n✨ Music without limits. One month at a time.\n\n👇 Select duration and pricing:",
        "plans": [
            {"id": "lite", "label": "✔️ Lite Plan", "price": 2.5},
            {"id": "std", "label": "✔️ Standard Plan", "price": 4},
            {"id": "plat", "label": "✔️ Platinum Plan", "price": 6}
        ]
    },

    # --- OTP / MOBILE BASED SERVICES ---
    "hotstar_sup": {
        "name": "Hotstar Super",
        "type": "otp",
        "desc": "🎬 **Hotstar Super Plan**\n\n✔️ Single Device Plan\n✔️ Login via OTP\n✔️ Ad-free streaming\n✔️ Works on Mobile, TV & Laptop\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 60}]
    },
    "hotstar_prem": {
        "name": "Hotstar Premium Plan",
        "type": "otp",
        "desc": "🎬 **Hotstar Premium Plan**\n\n✔️ Single Device Plan\n✔️ Login via OTP\n✔️ Ad-free streaming\n✔️ Supports up to 4K UHD\n✔️ Works on Mobile, TV & Laptop\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [
            {"id": "1m", "label": "⏱️ 1 Month", "price": 79},
            {"id": "3m", "label": "⏱️ 3 Months", "price": 199}
        ]
    },
    "sonyliv": {
        "name": "SonyLIV (4K Plan)",
        "type": "otp",
        "desc": "📺 **SonyLIV Premium**\n\n✔️ Single Device Plan\n✔️ Login via OTP\n✔️ Ad-free streaming\n✔️ Works on Mobile, TV & Laptop\n\n👇 Select duration and pricing:",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 60}]
    },
    "zee5": {
        "name": "Zee5 Premium (1080p)",
        "type": "otp",
        "desc": "📺 **Zee5 Premium**\n\n✔️ Single Device Plan\n✔️ Login via OTP\n✔️ Ad-free streaming\n✔️ Works on Mobile, TV & Laptop\n\n👇 Select duration and pricing:",
        "plans": [{"id": "1y", "label": "⏱️ 1 Year", "price": 199}]
    },
    "hoichoi": {
        "name": "Hoichoi Premium",
        "type": "otp",
        "desc": "📺 **Hoichoi Premium**\n\n✔️ Single Device Plan\n✔️ Login via OTP\n✔️ Ad-free streaming\n✔️ Works on Mobile, TV & Laptop\n\n👇 Select duration and pricing:",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 40}]
    },

    # --- EMAIL / GMAIL BASED SERVICES ---
    "canva": {
        "name": "Canva Premium (EDU)",
        "type": "std",
        "desc": "🎨 **Canva Premium (EDU)**\n\n✔️ Activated via email invite\n✔️ Personal / Education account\n✔️ Ad-free premium templates\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [
            {"id": "1m", "label": "⏱️ 1 Month", "price": 25},
            {"id": "3m", "label": "⏱️ 3 Months", "price": 50},
            {"id": "6m", "label": "⏱️ 6 Months", "price": 75},
            {"id": "12m", "label": "⏱️ 12 Months", "price": 100}
        ]
    },
    "crunchy": {
        "name": "Crunchyroll Mega Fan",
        "type": "std",
        "desc": "🍿 **Crunchyroll Mega Fan**\n\n✔️ Single Device Access\n✔️ Email & Password Provided\n\n👇 Select duration and pricing:",
        "plans": [
            {"id": "1m", "label": "⏱️ 1 Month", "price": 49},
            {"id": "3m", "label": "⏱️ 3 Months", "price": 99},
            {"id": "6m", "label": "⏱️ 6 Months", "price": 149},
            {"id": "12m", "label": "⏱️ 12 Months", "price": 199}
        ]
    },
    "gemini": {
        "name": "Gemini AI",
        "type": "std",
        "desc": "🤖 **Gemini AI**\n\n✔️ Email-based activation\n✔️ Multi-device use\n✔️ Family / 2TB options available\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [
            {"id": "2tb_1m", "label": "☁️ 2TB + AI (1 Month)", "price": 35},
            {"id": "2tb_1y", "label": "☁️ 2TB + AI (1 Year)", "price": 150},
            {"id": "ultra_1m", "label": "⚡ Ultra (1 Month)", "price": 999}
        ]
    },
    "coursera": {
        "name": "Coursera Premium",
        "type": "std",
        "desc": "🎓 **Coursera Premium Subscription**\n\n✔️ 1 Year Access to all courses\n✔️ Activated on your email\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [{"id": "1y", "label": "⏱️ 1 Year", "price": 1299}]
    },
    "applemusic": {
        "name": "Apple Music",
        "type": "std",
        "desc": "🎵 **Apple Music Subscription**\n\n✔️ Ad-free streaming\n✔️ Multi-device use\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [{"id": "6m", "label": "⏱️ 6 Months", "price": 399}]
    },
    "linkedin": {
        "name": "LinkedIn Career",
        "type": "std",
        "desc": "💼 **LinkedIn Premium Career**\n\n✔️ Boost professional profile\n✔️ Access Premium job features\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [{"id": "3m", "label": "⏱️ 3 Months", "price": 299}]
    },
    "capcut": {
        "name": "CapCut Pro",
        "type": "std",
        "desc": "🎬 **CapCut Pro Subscription**\n\n✔️ Unlock all premium video editing features\n✔️ Ad-free editing experience\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 299}]
    },
    "proton": {
        "name": "Proton VPN",
        "type": "std",
        "desc": "🔒 **Proton VPN Subscription**\n\n✔️ Secure & private browsing\n✔️ Activated on your email\n✔️ Multi-device support\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 299}]
    },

    # --- SHARED / FAMILY ACCOUNT SERVICES ---
    "prime": {
        "name": "Prime Video",
        "type": "std",
        "desc": "🎬 **Prime Video**\n\n• 1 Month: Shared (5 users, one-time login)\n• 6 Months: Personal on your email\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [
            {"id": "1m", "label": "⏱️ 1 Month (Shared)", "price": 49},
            {"id": "6m", "label": "⏱️ 6 Months (Personal)", "price": 99}
        ]
    },
    "yt_prem": {
        "name": "YouTube Premium",
        "type": "std",
        "desc": "📺 **YouTube Premium – Family / Account**\n\n✔️ Family Invite or Full Account\n✔️ 1 Month usage\n⚠️ 12-month family switch restriction applies\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [
            {"id": "inv", "label": "📩 Family Invite 1 Month", "price": 29},
            {"id": "fam", "label": "👨‍👩‍👧 Full Family Account 1 Month", "price": 59},
            {"id": "ind", "label": "👤 Individual Plan 1 Month", "price": 59}
        ]
    },

    # --- SHORT DRAMA PREMIUM ---
    "quicktv": {
        "name": "Quick TV",
        "type": "std",
        "desc": "🎬 **Short Drama Premium Access**\n\n✔️ Unlimited premium short drama episodes\n✔️ HD Streaming & Ad-free\n✔️ Access via account / email login\n\n👇 Select duration and pricing:",
        "plans": [{"id": "sub", "label": "Premium Subscription", "price": 29}]
    },
    "kukutv": {
        "name": "Kuku TV",
        "type": "std",
        "desc": "🎬 **Short Drama Premium Access**\n\n✔️ Unlimited premium short drama episodes\n✔️ HD Streaming & Ad-free\n✔️ Access via account / email login\n\n👇 Select duration and pricing:",
        "plans": [{"id": "sub", "label": "Premium Subscription", "price": 29}]
    },
    "dash": {
        "name": "Dash Reels",
        "type": "std",
        "desc": "🎬 **Short Drama Premium Access**\n\n✔️ Unlimited premium short drama episodes\n✔️ HD Streaming & Ad-free\n✔️ Access via account / email login\n\n👇 Select duration and pricing:",
        "plans": [{"id": "sub", "label": "Premium Subscription", "price": 29}]
    },

    # --- DESIGN / EDUCATION / VPN / SECURITY ---
    "adobe_cc": {
        "name": "Adobe Creative Cloud",
        "type": "std",
        "desc": "🎨 **Adobe Creative Cloud**\n\n✔️ Full access to Adobe apps for 4 months\n✔️ Email-based activation\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [{"id": "4m", "label": "⏱️ 4 Months", "price": 499}]
    },
    "ms365": {
        "name": "Microsoft 365",
        "type": "std",
        "desc": "📱 **Microsoft 365**\n\n✔️ Lifetime Access\n✔️ Email-based activation\n✔️ Multi-device support\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [{"id": "lifetime", "label": "Lifetime Access", "price": 499}]
    },
    "gemini_pro": {
        "name": "Gemini Pro — Full Account",
        "type": "std",
        "desc": "🤖 **Gemini Pro**\n\n✔️ Full account access\n✔️ Email-based activation\n✔️ Multi-device use\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [
            {"id": "1m", "label": "⏱️ 1 Month", "price": 99},
            {"id": "12m", "label": "⏱️ 12 Months", "price": 499}
        ]
    },
    "google_one": {
        "name": "Google One (Family Invite)",
        "type": "std",
        "desc": "☁️ **Google One Family Invite**\n\n✔️ Activated via email\n✔️ Family account access\n⚠️ Note: Email can join/switch families only twice in 12 months\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [
            {"id": "1m", "label": "⏱️ 1 Month", "price": 49},
            {"id": "12m", "label": "⏱️ 12 Months", "price": 499}
        ]
    },
    "times_prime": {
        "name": "Times Prime Code",
        "type": "std",
        "desc": "🎁 **Times Prime Code**\n\n✔️ 12 Months Subscription\n✔️ Activated on your email\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [{"id": "12m", "label": "⏱️ 12 Months", "price": 199}]
    },
    "loveable_mail": {
        "name": "Loveable On Mail",
        "type": "std",
        "desc": "💌 **Loveable On Mail**\n\n✔️ 2 Months access\n✔️ Email-based activation\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [{"id": "2m", "label": "⏱️ 2 Months", "price": 599}]
    },
    "surfshark": {
        "name": "Surfshark VPN",
        "type": "std",
        "desc": "🌍 **Surfshark VPN**\n\n✔️ 1 Month subscription\n✔️ Email-based activation\n✔️ Secure & private browsing\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 69}]
    },
    "octohide": {
        "name": "Octohide VPN (On Mail)",
        "type": "std",
        "desc": "🛡 **Octohide VPN**\n\n✔️ 3 Months subscription\n✔️ Email-based activation\n✔️ Secure & private browsing\n\n📌 Important: Follow all rules sent after payment.\n\n👇 Select duration and pricing:",
        "plans": [{"id": "3m", "label": "⏱️ 3 Months", "price": 99}]
    }
}

# --- HELPER: KEYBOARDS ---
def get_start_keyboard():
    # 'Short Drama' button hataya (removed)
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🛒 Premium Store", callback_data="open_shop")],
        [InlineKeyboardButton("📋 Terms of Service", callback_data="terms")],
        [InlineKeyboardButton("📞 Contact", url=f"tg://user?id={ADMIN_ID}"), InlineKeyboardButton("🆘 Help", callback_data="help")]
    ])

def get_services_keyboard(category="main"):
    buttons = []
    drama_keys = ["quicktv", "kukutv", "dash"]
    
    # Grid logic
    grid = []
    
    if category == "main":
        # Add Drama Button INSIDE Premium Store at the TOP
        grid.append([InlineKeyboardButton("🎬 Short Drama Apps 📂", callback_data="open_drama")])
        
        # Then list other services
        for key, data in SERVICES.items():
            if key not in drama_keys:
                buttons.append(InlineKeyboardButton(data["name"], callback_data=f"srv|{key}"))
                
    elif category == "drama":
        # Only list Drama apps
        for key in drama_keys:
            data = SERVICES[key]
            buttons.append(InlineKeyboardButton(data["name"], callback_data=f"srv|{key}"))
            
    # Create 2-column grid for buttons
    srv_rows = [buttons[i:i+2] for i in range(0, len(buttons), 2)]
    grid.extend(srv_rows)

    # Back buttons
    if category == "drama":
        grid.append([InlineKeyboardButton("🔙 Back to Store", callback_data="open_shop")])
    else:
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

    # 2. OPEN SHOPS (Premium Store)
    elif data == "open_shop":
        text = "🛒 **Premium Store**\n\nSelect a category or service below:"
        try: await callback.message.edit_caption(text, reply_markup=get_services_keyboard("main"))
        except: await callback.message.delete(); await client.send_photo(uid, START_IMAGE_URL, caption=text, reply_markup=get_services_keyboard("main"))

    # 3. OPEN DRAMA FOLDER
    elif data == "open_drama":
        text = "🎬 **Short Drama Apps**\n\nSelect an app:"
        try: await callback.message.edit_caption(text, reply_markup=get_services_keyboard("drama"))
        except: pass

    # 4. SHOW PLANS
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
        
        # Smart Back Button
        drama_keys = ["quicktv", "kukutv", "dash"]
        back_cb = "open_drama" if key in drama_keys else "open_shop"
        btns.append([InlineKeyboardButton("🔙 Back", callback_data=back_cb)])
        
        try: await callback.message.edit_caption(text, reply_markup=InlineKeyboardMarkup(btns))
        except: pass

    # 5. PAYMENT METHOD
    elif data.startswith("meth|"):
        _, key, plan_id = data.split("|")
        service = SERVICES[key]
        plan = next(p for p in service["plans"] if p["id"] == plan_id)
        
        if service.get("currency") == "$":
            inr_price = "N/A"
            usd_price = plan['price']
            inr_calc = round(usd_price * USD_RATE)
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

    # 6. SHOW QR
    elif data.startswith("pay|"):
        _, key, plan_id, method = data.split("|")
        service = SERVICES[key]
        plan = next(p for p in service["plans"] if p["id"] == plan_id)
        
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

    # 7. ASK PROOF
    elif data.startswith("proof|"):
        _, key, plan_id, method = data.split("|")
        USER_STATE[uid] = {"step": ST_PHOTO, "key": key, "plan_id": plan_id, "method": method}
        text = "📸 **Upload Proof**\n\nPlease send the **Screenshot** of payment."
        try: await callback.message.edit_caption(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Cancel", callback_data="cancel")]]))
        except: await callback.message.delete(); await callback.message.reply_text(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Cancel", callback_data="cancel")]]))

    # 8. TERMS & HELP
    elif data == "terms":
        text = "📋 **POLICIES**\n\n• **Refund:** If not delivered in 48hrs.\n• **No Refund:** After delivery.\n• **Support:** @SilentStoreSupportBot"
        btns = InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="main_menu")]])
        try: await callback.message.edit_caption(text, reply_markup=btns)
        except: pass

    elif data == "cancel":
        if uid in USER_STATE: del USER_STATE[uid]
        await callback.message.delete()
        await client.send_photo(uid, START_IMAGE_URL, caption="👋 **Welcome Back!**", reply_markup=get_start_keyboard())

    # --- ADMIN ACTIONS ---
    elif data.startswith("appr_std|"):
        target_uid = int(data.split("|")[1])
        USER_STATE[ADMIN_ID] = {"step": ST_ADMIN_TXT, "target": target_uid}
        await callback.message.edit_caption("✍️ **Standard Order**\nEnter ID/Password/Code to send to user:")

    elif data.startswith("appr_otp|"):
        target_uid = int(data.split("|")[1])
        try:
            await client.send_message(target_uid, "🔔 **Admin Accepted Payment!**\n\nPlease send your **Mobile Number** to proceed.")
            USER_STATE[target_uid] = {"step": ST_WAIT_NUM} 
            await callback.message.edit_caption("⏳ **Waiting for User Number...**")
        except:
            await callback.message.edit_caption("❌ Failed to contact user.")

    elif data.startswith("req_otp|"):
        target_uid = int(data.split("|")[1])
        try:
            await client.send_message(target_uid, "🔔 **OTP Requested!**\n\nPlease send the **OTP** received on your mobile.")
            USER_STATE[target_uid] = {"step": ST_WAIT_OTP}
            await callback.message.edit_caption("⏳ **Waiting for User OTP...**")
        except:
             await callback.message.edit_caption("❌ Failed.")

    elif data.startswith("conf_suc|"):
        target_uid = int(data.split("|")[1])
        try:
            await client.send_message(target_uid, "✅ **Order Successful!**\n\nLogin Complete. Enjoy your service! 🎉")
            await callback.message.edit_caption("✅ **Order Closed (Success).**")
        except:
            await callback.message.edit_caption("❌ Failed.")

    elif data.startswith("rej|"):
        target_uid = int(data.split("|")[1])
        try: await client.send_message(target_uid, "❌ **Payment Rejected.**\nContact support if this is a mistake.")
        except: pass
        await callback.message.edit_caption("❌ **Order Rejected.**")

# --- MESSAGES HANDLER ---
@app.on_message(filters.photo | filters.text)
async def handle_msg(client, message):
    uid = message.from_user.id
    
    # ADMIN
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

    # USER
    if uid not in USER_STATE: return
    state = USER_STATE[uid]
    step = state["step"]

    if step == ST_PHOTO:
        if not message.photo: return
        state["pid_proof"] = message.photo.file_id
        state["step"] = ST_UTR
        await message.reply("🔢 **Received!** Now enter **UTR / Transaction Hash**:")

    elif step == ST_UTR:
        if not message.text: return
        
        srv_key = state["key"]
        srv = SERVICES[srv_key]
        plan = next(p for p in srv["plans"] if p["id"] == state["plan_id"])
        
        if srv.get("type") == "otp":
            btn_cb = f"appr_otp|{uid}"
            btn_txt = "✅ Approve (Ask Number)"
        else:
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
        
        if srv.get("type") == "std": del USER_STATE[uid]

    elif step == ST_WAIT_NUM:
        txt = message.text
        await client.send_message(ADMIN_ID, f"📱 **User Number:** `{txt}`\n👤: {message.from_user.mention}", 
                                  reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Request OTP", callback_data=f"req_otp|{uid}")]]))
        await message.reply("✅ **Sent to Admin.** Waiting for them to request OTP...")

    elif step == ST_WAIT_OTP:
        txt = message.text
        await client.send_message(ADMIN_ID, f"🔑 **User OTP:** `{txt}`\n👤: {message.from_user.mention}",
                                  reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Confirm Success", callback_data=f"conf_suc|{uid}")]]))
        await message.reply("✅ **OTP Sent!** verifying...")
        del USER_STATE[uid]

print("Bot deployed...")
app.run()