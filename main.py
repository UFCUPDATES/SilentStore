from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

# --- CONFIGURATION (Enter Your Details Here) ---
API_ID = 25609334           
API_HASH = "ad0ff353206ea1ebce1ab8bfca9f3f7b"
BOT_TOKEN = "8038919105:AAHvf-boHewHQlS9JJDNpztvWNSmkW2qRCk"

ADMIN_ID = 8217013403        # Your Telegram ID (Who will receive payment proof)
UPI_ID = "the.luckyxrajakumar@fam"     # Your UPI ID

# 🔥 PASTE YOUR QR CODE IMAGE LINK HERE 🔥
QR_IMAGE_URL = "https://files.catbox.moe/waawkz.jpg" 

app = Client("ShopBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# --- MEMORY ---
USER_STATE = {}   
ADMIN_STATE = {}  

# --- PRODUCTS DATA ---
SHOP_DATA = {
    "ott": {
        "title": "🎬 OTT & Entertainment",
        "items": [
            {"id": "nf_1m", "name": "Netflix (Shared) - 1 M", "price": 99},
            {"id": "amz_1m", "name": "Amazon Prime - 1 M", "price": 49},
            {"id": "amz_6m", "name": "Amazon Prime - 6 M", "price": 99},
            {"id": "hot_prem_1m", "name": "Hotstar Prem (4K) - 1 M", "price": 79},
            {"id": "hot_prem_3m", "name": "Hotstar Prem (4K) - 3 M", "price": 199},
            {"id": "hot_sup_1m", "name": "Hotstar Super - 1 M", "price": 60},
            {"id": "sony_1m", "name": "SonyLIV (4K) - 1 M", "price": 60},
            {"id": "zee_1y", "name": "Zee5 Premium - 1 Y", "price": 199},
            {"id": "apple_6m", "name": "Apple TV+ - 6 M", "price": 399},
            {"id": "kuku_1m", "name": "Kuku/QuickTV - 1 M", "price": 139},
        ]
    },
    "yt_anime": {
        "title": "▶️ YouTube & Anime",
        "items": [
            {"id": "yt_inv_1m", "name": "YT Invite - 1 M", "price": 29},
            {"id": "yt_fam_1m", "name": "YT Family - 1 M", "price": 59},
            {"id": "yt_ind_1m", "name": "YT Individual - 1 M", "price": 79},
            {"id": "crun_1m", "name": "Crunchyroll - 1 M", "price": 49},
            {"id": "crun_3m", "name": "Crunchyroll - 3 M", "price": 119},
            {"id": "crun_6m", "name": "Crunchyroll - 6 M", "price": 179},
            {"id": "crun_12m", "name": "Crunchyroll - 12 M", "price": 259},
        ]
    },
    "tools": {
        "title": "🎨 Tools & Work",
        "items": [
            {"id": "canva_1m", "name": "Canva Pro - 1 M", "price": 25},
            {"id": "canva_3m", "name": "Canva Pro - 3 M", "price": 50},
            {"id": "canva_6m", "name": "Canva Pro - 6 M", "price": 75},
            {"id": "canva_12m", "name": "Canva Pro - 1 Y", "price": 100},
            {"id": "adobe_4m", "name": "Adobe CC - 4 M", "price": 499},
            {"id": "ms365", "name": "MS 365 - Lifetime", "price": 499},
            {"id": "gemini_1m", "name": "Gemini Pro - 1 M", "price": 99},
            {"id": "gemini_12m", "name": "Gemini Pro - 1 Y", "price": 499},
            {"id": "gone_1m", "name": "Google One - 1 M", "price": 49},
            {"id": "gone_12m", "name": "Google One - 1 Y", "price": 499},
        ]
    },
    "vpn_other": {
        "title": "🛡 VPN & Others",
        "items": [
            {"id": "surf_1m", "name": "Surfshark - 1 M", "price": 69},
            {"id": "octo_3m", "name": "Octohide - 3 M", "price": 99},
            {"id": "times_1y", "name": "Times Prime - 1 Y", "price": 199},
            {"id": "love_2m", "name": "Loveable - 2 M", "price": 599},
        ]
    }
}

# --- START COMMAND ---
@app.on_message(filters.command("start"))
async def start(_, message):
    if message.from_user.id in USER_STATE: del USER_STATE[message.from_user.id]
    
    text = "**👋 Welcome to Premium Store!**\n\n👇 **Select Category:**"
    buttons = InlineKeyboardMarkup([
        [InlineKeyboardButton("🎬 OTT & Movies", callback_data="cat_ott"), InlineKeyboardButton("▶️ YouTube & Anime", callback_data="cat_yt_anime")],
        [InlineKeyboardButton("🎨 Tools & Work", callback_data="cat_tools"), InlineKeyboardButton("🛡 VPN & Others", callback_data="cat_vpn_other")],
        [InlineKeyboardButton("🆘 Support", url="https://t.me/YourUserHandle")]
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
            cb_data = f"pay|{key}|{item['id']}"
            btns.append([InlineKeyboardButton(f"{item['name']} - ₹{item['price']}", callback_data=cb_data)])
        btns.append([InlineKeyboardButton("🔙 Back", callback_data="main_menu")])
        await callback.message.edit_text(f"📂 **{cat['title']}**", reply_markup=InlineKeyboardMarkup(btns))

    # 2. Show YOUR STATIC QR Code & UPI Text
    elif data.startswith("pay|"):
        _, key, item_id = data.split("|")
        item = next((i for i in SHOP_DATA[key]["items"] if i["id"] == item_id), None)
        
        # Caption with UPI ID and details
        text = (
            f"💳 **Payment Request**\n"
            f"━━━━━━━━━━━━━━\n"
            f"🛒 **Item:** {item['name']}\n"
            f"💰 **Amount:** ₹{item['price']}\n"
            f"━━━━━━━━━━━━━━\n\n"
            f"👇 **UPI ID (Tap to Copy):**\n"
            f"`{UPI_ID}`\n\n"
            f"👆 **Scan QR** or **Copy UPI ID** to pay."
        )
        
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("📤 Submit Screenshot & UTR", callback_data=f"ask|{key}|{item_id}")],
            [InlineKeyboardButton("❌ Cancel", callback_data="main_menu")]
        ])
        
        # We delete previous message here because we are sending a Photo
        await callback.message.delete()
        await callback.message.reply_photo(photo=QR_IMAGE_URL, caption=text, reply_markup=btns)

    # 3. Ask for Screenshot
    elif data.startswith("ask|"):
        _, key, item_id = data.split("|")
        USER_STATE[uid] = {"step": "photo", "cat": key, "id": item_id}
        await callback.message.delete()
        await callback.message.reply_text(
            "📸 **Upload Screenshot**\n\nPlease upload the payment screenshot.", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Cancel", callback_data="cancel")]])
        )

    # 4. Admin Approves
    elif data.startswith("appr|"):
        target_user = int(data.split("|")[1])
        ADMIN_STATE[uid] = {"step": "deliver", "target": target_user}
        
        await callback.message.edit_caption(
            "✍️ **Approved! Now Send Product**\n\n"
            "Type the product details (ID:Pass or Link) below.\n"
            "The bot will forward this directly to the user."
        )

    # 5. Admin Rejects
    elif data.startswith("rej|"):
        target_user = int(data.split("|")[1])
        await callback.message.edit_caption("❌ **Order Rejected.**")
        try: await client.send_message(target_user, "❌ **Payment Rejected.**\nCheck details and try again.")
        except: pass

    # 6. Back/Cancel (FIXED: Smooth Edit)
    elif data == "main_menu" or data == "cancel":
        if uid in USER_STATE: del USER_STATE[uid]
        
        text = "**👋 Welcome to Premium Store!**\n\n👇 **Select Category:**"
        buttons = InlineKeyboardMarkup([
            [InlineKeyboardButton("🎬 OTT & Movies", callback_data="cat_ott"), InlineKeyboardButton("▶️ YouTube & Anime", callback_data="cat_yt_anime")],
            [InlineKeyboardButton("🎨 Tools & Work", callback_data="cat_tools"), InlineKeyboardButton("🛡 VPN & Others", callback_data="cat_vpn_other")],
            [InlineKeyboardButton("🆘 Support", url="https://t.me/YourUserHandle")]
        ])
        
        # Try to edit the message (Smooth). If it fails (e.g. previous was a Photo), delete and send.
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

    # B. USER PAYMENT PROOF
    if uid not in USER_STATE: return
    state = USER_STATE[uid]

    if state["step"] == "photo":
        if not message.photo: return await message.reply("⚠️ Please send a Photo only.")
        state["pid"] = message.photo.file_id
        state["step"] = "utr"
        await message.reply("🔢 **Enter UTR / Transaction ID (Text):**")
    
    elif state["step"] == "utr":
        if not message.text: return await message.reply("⚠️ Please send the UTR as text.")
        
        item = next((i for i in SHOP_DATA[state["cat"]]["items"] if i["id"] == state["id"]), None)
        
        caption = (
            f"🔔 **NEW ORDER**\n"
            f"👤 User: {message.from_user.first_name} (`{uid}`)\n"
            f"🛒 Item: {item['name']} (₹{item['price']})\n"
            f"🔢 UTR: `{message.text}`\n\n"
            f"👇 **If payment received, click 'Approve'.**"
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
