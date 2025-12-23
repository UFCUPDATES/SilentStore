from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery, InputMediaPhoto

# --- CONFIGURATION (Enter Your Details Here) ---
API_ID = 25609334           
API_HASH = "ad0ff353206ea1ebce1ab8bfca9f3f7b"
BOT_TOKEN = "8038919105:AAHvf-boHewHQlS9JJDNpztvWNSmkW2qRCk"

ADMIN_ID = 8217013403        # Your Telegram ID
UPI_ID = "the.luckyxrajakumar@fam"     # Your UPI ID

# 🔥 QR CODE IMAGE LINK 🔥
QR_IMAGE_URL = "https://files.catbox.moe/waawkz.jpg" 

# 🔥 WELCOME IMAGE LINK (Banner) 🔥
START_IMAGE_URL = "https://files.catbox.moe/8ietvv.jpg" 

# 💲 USDT WALLET 💲
USDT_ADDRESS = "TXxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" 
USD_RATE = 87 

app = Client("ShopBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# --- MEMORY ---
USER_STATE = {}   
ADMIN_STATE = {}  

# --- PRODUCTS DATA ---
SHOP_DATA = {
    "ott": {
        "title": "🎬 OTT & Entertainment",
        "items": [
            {"id": "nf_1m", "name": "🔴 Netflix (Shared) - 1 Month", "price": 99},
            {"id": "amz_1m", "name": "📦 Amazon Prime - 1 Month", "price": 49},
            {"id": "amz_6m", "name": "📦 Amazon Prime - 6 Months", "price": 99},
            {"id": "hot_prem_1m", "name": "🏏 Hotstar Prem (4K) - 1 Month", "price": 79},
            {"id": "hot_prem_3m", "name": "🏏 Hotstar Prem (4K) - 3 Months", "price": 199},
            {"id": "hot_sup_1m", "name": "⭐ Hotstar Super - 1 Month", "price": 60},
            {"id": "sony_1m", "name": "🧡 SonyLIV (4K) - 1 Month", "price": 60},
            {"id": "zee_1y", "name": "🟣 Zee5 Premium - 1 Year", "price": 199},
            {"id": "apple_6m", "name": "🍎 Apple TV+ - 6 Months", "price": 399},
            {"id": "kuku_1m", "name": "🎧 Kuku/QuickTV - 1 Month", "price": 139},
        ]
    },
    "yt_anime": {
        "title": "▶️ YouTube & Anime",
        "items": [
            {"id": "yt_inv_1m", "name": "📧 YT Invite - 1 Month", "price": 29},
            {"id": "yt_fam_1m", "name": "👨‍👩‍👧‍👦 YT Family - 1 Month", "price": 59},
            {"id": "yt_ind_1m", "name": "👤 YT Individual - 1 Month", "price": 79},
            {"id": "crun_1m", "name": "🟠 Crunchyroll - 1 Month", "price": 49},
            {"id": "crun_3m", "name": "🟠 Crunchyroll - 3 Months", "price": 119},
            {"id": "crun_6m", "name": "🟠 Crunchyroll - 6 Months", "price": 179},
            {"id": "crun_12m", "name": "🟠 Crunchyroll - 12 Months", "price": 259},
        ]
    },
    "tools": {
        "title": "🎨 Tools & Work",
        "items": [
            {"id": "canva_1m", "name": "🎨 Canva Pro - 1 Month", "price": 25},
            {"id": "canva_3m", "name": "🎨 Canva Pro - 3 Months", "price": 50},
            {"id": "canva_6m", "name": "🎨 Canva Pro - 6 Months", "price": 75},
            {"id": "canva_12m", "name": "🎨 Canva Pro - 1 Year", "price": 100},
            {"id": "adobe_4m", "name": "🖌️ Adobe CC - 4 Months", "price": 499},
            {"id": "ms365", "name": "🪟 MS 365 - Lifetime", "price": 499},
            {"id": "gemini_1m", "name": "✨ Gemini Pro - 1 Month", "price": 99},
            {"id": "gemini_12m", "name": "✨ Gemini Pro - 1 Year", "price": 499},
            {"id": "gone_1m", "name": "☁️ Google One - 1 Month", "price": 49},
            {"id": "gone_12m", "name": "☁️ Google One - 1 Year", "price": 499},
        ]
    },
    "vpn_other": {
        "title": "🛡 VPN & Others",
        "items": [
            {"id": "surf_1m", "name": "🦈 Surfshark - 1 Month", "price": 69},
            {"id": "octo_3m", "name": "🐙 Octohide - 3 Months", "price": 99},
            {"id": "times_1y", "name": "📰 Times Prime - 1 Year", "price": 199},
            {"id": "love_2m", "name": "💖 Loveable - 2 Months", "price": 599},
        ]
    }
}

# --- START COMMAND (Banner Photo) ---
@app.on_message(filters.command("start"))
async def start(client, message):
    if message.from_user.id in USER_STATE: del USER_STATE[message.from_user.id]
    
    user_mention = message.from_user.mention 
    text = (
        f"👋 **Hello {user_mention}!**\n"
        f"**Welcome to Premium Store!** 🛒\n\n"
        f"👇 **Select a Category below:**"
    )
    
    buttons = InlineKeyboardMarkup([
        [InlineKeyboardButton("🎬 OTT & Movies", callback_data="cat_ott"), InlineKeyboardButton("▶️ YouTube & Anime", callback_data="cat_yt_anime")],
        [InlineKeyboardButton("🎨 Tools & Work", callback_data="cat_tools"), InlineKeyboardButton("🛡 VPN & Others", callback_data="cat_vpn_other")],
        [InlineKeyboardButton("⚠️ Report Issue", callback_data="report_issue")]
    ])
    
    await message.reply_photo(photo=START_IMAGE_URL, caption=text, reply_markup=buttons)

# --- CALLBACK HANDLER ---
@app.on_callback_query()
async def handle_cb(client, callback: CallbackQuery):
    data = callback.data
    uid = callback.from_user.id

    # 1. Show Products (EDIT CAPTION - NO DELETE)
    if data.startswith("cat_"):
        key = data.replace("cat_", "")
        cat = SHOP_DATA.get(key)
        btns = []
        for item in cat["items"]:
            usd_price = round(item['price'] / USD_RATE, 2)
            cb_data = f"pay_select|{key}|{item['id']}"
            btns.append([InlineKeyboardButton(f"{item['name']} - ₹{item['price']} (${usd_price})", callback_data=cb_data)])
        
        btns.append([InlineKeyboardButton("🔙 Back", callback_data="main_menu")])
        
        # Agar current message Photo hai toh Caption edit karo (Smooth)
        # Agar Text hai toh Delete karke Photo bhejo
        try:
            await callback.message.edit_caption(f"📂 **{cat['title']}**", reply_markup=InlineKeyboardMarkup(btns))
        except:
            # Agar purana message Banner nahi tha (e.g. QR code), toh wapis Banner lagao
            try:
                await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption=f"📂 **{cat['title']}**"), reply_markup=InlineKeyboardMarkup(btns))
            except:
                await callback.message.delete()
                await client.send_photo(uid, START_IMAGE_URL, caption=f"📂 **{cat['title']}**", reply_markup=InlineKeyboardMarkup(btns))

    # 2. SELECT PAYMENT METHOD (EDIT CAPTION - NO DELETE)
    elif data.startswith("pay_select|"):
        _, key, item_id = data.split("|")
        item = next((i for i in SHOP_DATA[key]["items"] if i["id"] == item_id), None)
        usd_price = round(item['price'] / USD_RATE, 2)
        
        text = (
            f"🛒 **Product:** {item['name']}\n"
            f"💰 **Price:** ₹{item['price']}  /  ${usd_price}\n\n"
            f"👇 **Select Payment Method:**"
        )
        
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("🇮🇳 UPI (INR)", callback_data=f"method_upi|{key}|{item_id}")],
            [InlineKeyboardButton("💲 USDT (Crypto)", callback_data=f"method_usdt|{key}|{item_id}")],
            [InlineKeyboardButton("🔙 Back", callback_data=f"cat_{key}")]
        ])
        
        try:
            # Wapis Banner lagane ki koshish (agar QR code tha)
            await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption=text), reply_markup=InlineKeyboardMarkup(btns))
        except:
            # Agar already banner tha toh sirf caption badlo
            try: await callback.message.edit_caption(text, reply_markup=InlineKeyboardMarkup(btns))
            except: 
                await callback.message.delete()
                await client.send_photo(uid, START_IMAGE_URL, caption=text, reply_markup=InlineKeyboardMarkup(btns))

    # 3. SHOW UPI (SWAP TO QR) OR USDT (KEEP BANNER)
    elif data.startswith("method_upi|") or data.startswith("method_usdt|"):
        is_upi = data.startswith("method_upi")
        _, key, item_id = data.split("|")
        item = next((i for i in SHOP_DATA[key]["items"] if i["id"] == item_id), None)
        
        method_name = "UPI" if is_upi else "USDT"
        
        if is_upi:
            text = (
                f"💳 **Payment Request (UPI)**\n━━━━━━━━━━━━━━\n"
                f"🛒 **Item:** {item['name']}\n💰 **Amount:** ₹{item['price']}\n━━━━━━━━━━━━━━\n"
                f"👇 **UPI ID:**\n`{UPI_ID}`"
            )
            # Swap Banner with QR Image (Smooth)
            media = InputMediaPhoto(QR_IMAGE_URL, caption=text)
        else:
            usd_price = round(item['price'] / USD_RATE, 2)
            text = (
                f"💲 **Payment Request (USDT)**\n━━━━━━━━━━━━━━\n"
                f"🛒 **Item:** {item['name']}\n💰 **Amount:** ${usd_price}\n━━━━━━━━━━━━━━\n"
                f"👇 **Wallet (TRC20):**\n`{USDT_ADDRESS}`"
            )
            # Keep Banner for USDT
            media = InputMediaPhoto(START_IMAGE_URL, caption=text)
            
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("📤 Submit Proof", callback_data=f"ask|{key}|{item_id}|{method_name}")],
            [InlineKeyboardButton("🔙 Back", callback_data=f"pay_select|{key}|{item_id}")]
        ])
        
        try:
            await callback.message.edit_media(media, reply_markup=btns)
        except:
            await callback.message.delete()
            await callback.message.reply_photo(photo=(QR_IMAGE_URL if is_upi else START_IMAGE_URL), caption=text, reply_markup=btns)

    # 4. ASK PROOF (KEEP PHOTO)
    elif data.startswith("ask|"):
        parts = data.split("|")
        USER_STATE[uid] = {"step": "photo", "cat": parts[1], "id": parts[2], "method": parts[3]}
        
        msg_text = "Transaction Hash" if parts[3] == "USDT" else "UTR Number"
        text = f"📸 **Upload Proof ({parts[3]})**\n\nUpload Screenshot containing **{msg_text}**."
        
        # Keep the previous image (QR or Banner) and just update text
        try: await callback.message.edit_caption(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Cancel", callback_data="cancel")]]))
        except: 
             await callback.message.delete()
             await callback.message.reply_text(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Cancel", callback_data="cancel")]]))

    # 5. REPORT ISSUE
    elif data == "report_issue":
        USER_STATE[uid] = {"step": "waiting_report"}
        text = "📝 **Report an Issue**\n\nSend a Message or Screenshot of your problem."
        # Keep Banner
        try: await callback.message.edit_caption(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="main_menu")]]))
        except: await callback.message.edit_text(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="main_menu")]]))

    # 6. ADMIN ACTIONS
    elif data.startswith("appr|"):
        target = int(data.split("|")[1])
        ADMIN_STATE[uid] = {"step": "deliver", "target": target}
        await callback.message.edit_caption("✍️ **Enter Product Details (ID:Pass/Link):**")

    elif data.startswith("rej|"):
        target = int(data.split("|")[1])
        await callback.message.edit_caption("❌ **Order Rejected.**")
        try: await client.send_message(target, "❌ **Payment Rejected.**\nCheck details.")
        except: pass

    elif data.startswith("reply_report|"):
        target = int(data.split("|")[1])
        ADMIN_STATE[uid] = {"step": "reply_report", "target": target}
        await callback.message.edit_caption("✍️ **Enter Reply for User:**")

    # 7. MAIN MENU (SWAP BACK TO BANNER)
    elif data == "main_menu" or data == "cancel":
        if uid in USER_STATE: del USER_STATE[uid]
        
        user_mention = callback.from_user.mention
        text = (
            f"👋 **Hello {user_mention}!**\n"
            f"**Welcome back to Premium Store!** 🛒\n\n"
            f"👇 **Select a Category below:**"
        )
        
        buttons = InlineKeyboardMarkup([
            [InlineKeyboardButton("🎬 OTT & Movies", callback_data="cat_ott"), InlineKeyboardButton("▶️ YouTube & Anime", callback_data="cat_yt_anime")],
            [InlineKeyboardButton("🎨 Tools & Work", callback_data="cat_tools"), InlineKeyboardButton("🛡 VPN & Others", callback_data="cat_vpn_other")],
            [InlineKeyboardButton("⚠️ Report Issue", callback_data="report_issue")]
        ])
        
        # Try editing media back to Banner (Smooth)
        try:
            await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption=text), reply_markup=buttons)
        except:
            await callback.message.delete()
            await client.send_photo(uid, START_IMAGE_URL, caption=text, reply_markup=buttons)

# --- MESSAGE HANDLER ---
@app.on_message(filters.photo | filters.text)
async def handle_inputs(client, message):
    uid = message.from_user.id
    
    # === A. ADMIN ACTIONS ===
    if uid == ADMIN_ID and uid in ADMIN_STATE:
        state = ADMIN_STATE[uid]
        target = state["target"]
        
        if state["step"] == "deliver":
            msg = message.text
            try:
                await client.send_message(target, f"✅ **Order Verified!**\n\nHere is your Account:\n━━━━━━━━━━━━\n`{msg}`\n━━━━━━━━━━━━\nThank you! ❤️")
                await message.reply_text("✅ **Product Sent!**")
            except: await message.reply_text("⚠️ Failed to send.")
        
        elif state["step"] == "reply_report":
            msg = message.text
            try:
                await client.send_message(target, f"📩 **Message from Support:**\n\n{msg}")
                await message.reply_text("✅ **Reply Sent!**")
            except: await message.reply_text("⚠️ Failed to send.")
            
        del ADMIN_STATE[uid]
        return

    # === B. USER ACTIONS ===
    if uid not in USER_STATE: return
    state = USER_STATE[uid]

    # 1. HANDLE REPORT
    if state["step"] == "waiting_report":
        admin_markup = InlineKeyboardMarkup([[InlineKeyboardButton("↩️ Reply to User", callback_data=f"reply_report|{uid}")]])
        if message.text:
            text = f"⚠️ **ISSUE REPORT**\n👤: {message.from_user.mention} (`{uid}`)\n📝: {message.text}"
            await client.send_message(ADMIN_ID, text, reply_markup=admin_markup)
        elif message.photo:
            cap = f"⚠️ **ISSUE (SCREENSHOT)**\n👤: {message.from_user.mention}\n📝: {message.caption or 'No text'}"
            await client.send_photo(ADMIN_ID, message.photo.file_id, caption=cap, reply_markup=admin_markup)
        else: return await message.reply("⚠️ Text or Photo only.")
        await message.reply("✅ **Report Sent!** Admin will contact you.")
        del USER_STATE[uid]
        return

    # 2. HANDLE PROOF
    if state["step"] == "photo":
        if not message.photo: return await message.reply("⚠️ Send Photo only.")
        state["pid"] = message.photo.file_id
        state["step"] = "utr"
        msg = "Transaction Hash" if state.get("method") == "USDT" else "UTR Number"
        await message.reply(f"🔢 **Enter {msg}:**")

    elif state["step"] == "utr":
        if not message.text: return
        item = next((i for i in SHOP_DATA[state["cat"]]["items"] if i["id"] == state["id"]), None)
        
        cap = (
            f"🔔 **NEW ORDER ({state.get('method')})**\n👤: {message.from_user.mention}\n"
            f"🛒: {item['name']}\n🔢: `{message.text}`"
        )
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Approve", callback_data=f"appr|{uid}"), InlineKeyboardButton("❌ Reject", callback_data=f"rej|{uid}")]
        ])
        await client.send_photo(ADMIN_ID, state["pid"], caption=cap, reply_markup=btns)
        await message.reply("✅ **Sent to Admin!** Please wait.")
        del USER_STATE[uid]

print("Bot deployed...")
app.run()
