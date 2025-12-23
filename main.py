from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

# --- CONFIGURATION (Enter Your Details Here) ---
API_ID = 25609334           
API_HASH = "ad0ff353206ea1ebce1ab8bfca9f3f7b"
BOT_TOKEN = "8038919105:AAHvf-boHewHQlS9JJDNpztvWNSmkW2qRCk"

ADMIN_ID = 8217013403        # Your Telegram ID
UPI_ID = "the.luckyxrajakumar@fam"     # Your UPI ID

# 🔥 QR CODE IMAGE LINK 🔥
QR_IMAGE_URL = "https://files.catbox.moe/waawkz.jpg" 

# 💲 USDT (TRC20) WALLET ADDRESS 💲
USDT_ADDRESS = "TXxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" 

# 💱 Exchange Rate ($1 = ₹87)
USD_RATE = 87 

app = Client("ShopBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# --- MEMORY ---
USER_STATE = {}   
ADMIN_STATE = {}  

# --- PRODUCTS DATA (WITH EMOJIS) ---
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
        "title": "🎨 Tools Ai & Work",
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

# --- START COMMAND ---
@app.on_message(filters.command("start"))
async def start(_, message):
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
    await message.reply_text(text, reply_markup=buttons)

# --- CALLBACK HANDLER ---
@app.on_callback_query()
async def handle_cb(client, callback: CallbackQuery):
    data = callback.data
    uid = callback.from_user.id

    # 1. Show Products
    if data.startswith("cat_"):
        key = data.replace("cat_", "")
        cat = SHOP_DATA.get(key)
        btns = []
        for item in cat["items"]:
            usd_price = round(item['price'] / USD_RATE, 2)
            cb_data = f"pay_select|{key}|{item['id']}"
            btns.append([InlineKeyboardButton(f"{item['name']} - ₹{item['price']} (${usd_price})", callback_data=cb_data)])
            
        btns.append([InlineKeyboardButton("🔙 Back", callback_data="main_menu")])
        await callback.message.edit_text(f"📂 **{cat['title']}**", reply_markup=InlineKeyboardMarkup(btns))

    # 2. SELECT PAYMENT METHOD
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
            await callback.message.edit_text(text, reply_markup=btns)
        except:
            await callback.message.delete()
            await callback.message.reply_text(text, reply_markup=btns)

    # 3A. SHOW UPI / QR CODE
    elif data.startswith("method_upi|"):
        _, key, item_id = data.split("|")
        item = next((i for i in SHOP_DATA[key]["items"] if i["id"] == item_id), None)
        
        text = (
            f"💳 **Payment Request (UPI)**\n"
            f"━━━━━━━━━━━━━━\n"
            f"🛒 **Item:** {item['name']}\n"
            f"💰 **Amount:** ₹{item['price']}\n"
            f"━━━━━━━━━━━━━━\n\n"
            f"👇 **UPI ID (Tap to Copy):**\n"
            f"`{UPI_ID}`\n\n"
            f"👆 **Scan QR** or **Copy UPI ID** to pay."
        )
        
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("📤 Submit Screenshot & UTR", callback_data=f"ask|{key}|{item_id}|UPI")],
            [InlineKeyboardButton("🔙 Back", callback_data=f"pay_select|{key}|{item_id}")]
        ])
        
        await callback.message.delete()
        await callback.message.reply_photo(photo=QR_IMAGE_URL, caption=text, reply_markup=btns)

    # 3B. SHOW USDT ADDRESS
    elif data.startswith("method_usdt|"):
        _, key, item_id = data.split("|")
        item = next((i for i in SHOP_DATA[key]["items"] if i["id"] == item_id), None)
        usd_price = round(item['price'] / USD_RATE, 2)
        
        text = (
            f"💲 **Payment Request (USDT)**\n"
            f"━━━━━━━━━━━━━━\n"
            f"🛒 **Item:** {item['name']}\n"
            f"💰 **Amount:** ${usd_price} (USDT)\n"
            f"⚠️ **Network:** TRC20 (Tron)\n"
            f"━━━━━━━━━━━━━━\n\n"
            f"👇 **Wallet Address (Tap to Copy):**\n"
            f"`{USDT_ADDRESS}`\n\n"
            f"Please send exactly **${usd_price}**."
        )
        
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("📤 Submit Proof / Hash", callback_data=f"ask|{key}|{item_id}|USDT")],
            [InlineKeyboardButton("🔙 Back", callback_data=f"pay_select|{key}|{item_id}")]
        ])
        
        try:
            await callback.message.edit_text(text, reply_markup=btns)
        except:
            await callback.message.delete()
            await callback.message.reply_text(text, reply_markup=btns)

    # 4. ASK FOR PROOF (SMART LOGIC HERE)
    elif data.startswith("ask|"):
        parts = data.split("|")
        key = parts[1]
        item_id = parts[2]
        method = parts[3] 
        
        USER_STATE[uid] = {"step": "photo", "cat": key, "id": item_id, "method": method}
        
        msg_text = "Transaction Hash (TxID)" if method == "USDT" else "UTR Number"

        await callback.message.delete()
        await callback.message.reply_text(
            f"📸 **Upload Proof ({method})**\n\n"
            f"Please upload the payment screenshot containing the **{msg_text}**.", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Cancel", callback_data="cancel")]])
        )

    # 5. REPORT ISSUE (UPDATED)
    elif data == "report_issue":
        USER_STATE[uid] = {"step": "waiting_report"}
        await callback.message.delete()
        await callback.message.reply_text(
            "📝 **Report an Issue**\n\n"
            "Please send a **Message** or a **Screenshot** describing your problem.\n"
            "The Admin will be notified immediately.",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="main_menu")]])
        )

    # 6. ADMIN APPROVES
    elif data.startswith("appr|"):
        target_user = int(data.split("|")[1])
        ADMIN_STATE[uid] = {"step": "deliver", "target": target_user}
        
        await callback.message.edit_caption(
            "✍️ **Approved! Now Send Product**\n\n"
            "Type the product details (ID:Pass or Link) below.\n"
            "The bot will forward this directly to the user."
        )

    # 7. ADMIN REJECTS
    elif data.startswith("rej|"):
        target_user = int(data.split("|")[1])
        await callback.message.edit_caption("❌ **Order Rejected.**")
        try: await client.send_message(target_user, "❌ **Payment Rejected.**\nCheck details and try again.")
        except: pass

    # 8. BACK / CANCEL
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
        
        try:
            await callback.message.edit_text(text, reply_markup=buttons)
        except:
            await callback.message.delete()
            await callback.message.reply_text(text, reply_markup=buttons)

# --- MESSAGE HANDLER ---
@app.on_message(filters.photo | filters.text)
async def handle_inputs(client, message):
    uid = message.from_user.id
    
    # A. ADMIN PRODUCT DELIVERY
    if uid == ADMIN_ID and uid in ADMIN_STATE:
        if ADMIN_STATE[uid]["step"] == "deliver":
            target_user = ADMIN_STATE[uid]["target"]
            product_text = message.text 
            
            try:
                await client.send_message(
                    target_user,
                    f"✅ **Order Verified!**\n\nHere is your Premium Account:\n━━━━━━━━━━━━\n`{product_text}`\n━━━━━━━━━━━━\n\nThank you for shopping! ❤️"
                )
                await message.reply_text("✅ **Sent Successfully!**")
            except Exception as e:
                await message.reply_text(f"⚠️ Failed to send: {e}")
            
            del ADMIN_STATE[uid]
            return

    # B. USER REPORT & PAYMENT
    if uid not in USER_STATE: return
    state = USER_STATE[uid]

    # --- 1. HANDLING REPORT (TEXT & PHOTO) ---
    if state["step"] == "waiting_report":
        
        # Case 1: Text Report
        if message.text:
            admin_text = (
                f"⚠️ **NEW ISSUE REPORTED**\n"
                f"━━━━━━━━━━━━━━\n"
                f"👤 **User:** {message.from_user.mention} (ID: `{uid}`)\n"
                f"📝 **Issue:** {message.text}\n"
                f"━━━━━━━━━━━━━━\n"
                f"👉 *You can reply to this user directly via DM.*"
            )
            await client.send_message(ADMIN_ID, admin_text)
            await message.reply("✅ **Report Sent!**\nAdmin has received your message.")
            del USER_STATE[uid]
            return

        # Case 2: Photo Report (Screenshot)
        elif message.photo:
            caption_text = message.caption if message.caption else "No description provided."
            admin_caption = (
                f"⚠️ **NEW ISSUE REPORTED (SCREENSHOT)**\n"
                f"━━━━━━━━━━━━━━\n"
                f"👤 **User:** {message.from_user.mention} (ID: `{uid}`)\n"
                f"📝 **Note:** {caption_text}\n"
                f"━━━━━━━━━━━━━━"
            )
            await client.send_photo(ADMIN_ID, photo=message.photo.file_id, caption=admin_caption)
            await message.reply("✅ **Screenshot Sent!**\nAdmin has received your report.")
            del USER_STATE[uid]
            return
        
        else:
            await message.reply("⚠️ Please send text or a photo only.")
            return

    # --- 2. HANDLING PAYMENT PROOF (SMART LOGIC) ---
    if state["step"] == "photo":
        if not message.photo: return await message.reply("⚠️ Please send a Photo only.")
        state["pid"] = message.photo.file_id
        state["step"] = "utr"
        
        if state.get("method") == "USDT":
            await message.reply("🔢 **Enter Transaction Hash / TxID (Text):**")
        else:
            await message.reply("🔢 **Enter UTR Number (Text):**")
    
    elif state["step"] == "utr":
        if not message.text: return await message.reply("⚠️ Please send the UTR/Hash as text.")
        
        item = next((i for i in SHOP_DATA[state["cat"]]["items"] if i["id"] == state["id"]), None)
        method_used = state.get("method", "Unknown")
        usd_price = round(item['price'] / USD_RATE, 2)
        
        caption = (
            f"🔔 **NEW ORDER ({method_used})**\n"
            f"━━━━━━━━━━━━━━\n"
            f"👤 **User:** {message.from_user.mention} (ID: `{uid}`)\n"
            f"🛒 **Item:** {item['name']}\n"
            f"💰 **Amt:** ₹{item['price']} / ${usd_price}\n"
            f"💳 **Via:** {method_used}\n"
            f"🔢 **Ref/Hash:** `{message.text}`\n"
            f"━━━━━━━━━━━━━━\n"
            f"👇 **Click 'Approve' to send product.**"
        )
        
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Approve & Send Item", callback_data=f"appr|{uid}")],
            [InlineKeyboardButton("❌ Reject", callback_data=f"rej|{uid}")]
        ])
        
        await client.send_photo(ADMIN_ID, state["pid"], caption=caption, reply_markup=btns)
        await message.reply("✅ **Sent to Admin!**\nYou will receive the account here after verification.")
        del USER_STATE[uid]

print("Bot deployed...")
app.run()
