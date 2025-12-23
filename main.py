import random
import string
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery, InputMediaPhoto
from pyrogram.errors import MessageNotModified

# --- CONFIGURATION ---
API_ID = 25609334           
API_HASH = "ad0ff353206ea1ebce1ab8bfca9f3f7b"
BOT_TOKEN = "8038919105:AAHvf-boHewHQlS9JJDNpztvWNSmkW2qRCk"

ADMIN_ID = 8217013403        
UPI_ID = "the.luckyxrajakumar@fam"     
QR_IMAGE_URL = "https://files.catbox.moe/waawkz.jpg" 
START_IMAGE_URL = "https://files.catbox.moe/waawkz.jpg" 

app = Client("ShopBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# --- MEMORY ---
USER_STATE = {}   

# --- DATA STRUCTURE (Video Style) ---
# Har service ke andar alag-alag plans ho sakte hain
SERVICES = {
    "hotstar": {
        "name": "Hotstar Super",
        "desc": "To activate your subscription, you will need to provide:\n- Your mobile number\n- The OTP sent to that number\n\n✅ 100% Secure Process",
        "plans": [
            {"id": "1m", "label": "⏱️ 1 Month", "price": 40},
            {"id": "3m", "label": "⏱️ 3 Months", "price": 120}
        ]
    },
    "zee5": {
        "name": "Zee5 Premium",
        "desc": "Enjoy Zee5 Premium content on your device.\n✅ 4K Supported\n✅ Ad-free experience",
        "plans": [
            {"id": "1m", "label": "⏱️ 1 Month", "price": 40},
            {"id": "1y", "label": "⏱️ 1 Year", "price": 200}
        ]
    },
    "family": {
        "name": "Family Plans",
        "desc": "Select the family plan you want to join:",
        "plans": [
            {"id": "yt_fam", "label": "📺 YouTube Family 1M", "price": 75},
            {"id": "prime_fam", "label": "📦 Prime Video 1M", "price": 75}
        ]
    },
    "spotify": {
        "name": "Spotify Premium",
        "desc": "Ad-free music listening. Individual Plan.",
        "plans": [
            {"id": "1m", "label": "🎵 1 Month", "price": 29},
            {"id": "3m", "label": "🎵 3 Months", "price": 79}
        ]
    },
     "canva": {
        "name": "Canva Premium (edu)",
        "desc": "Unlock Canva Pro features instantly via invite link.",
        "plans": [
             {"id": "life", "label": "🎨 Lifetime", "price": 49},
        ]
    },
    "youtube": {
        "name": "YouTube Premium",
        "desc": "Ad-free YouTube + Background Play.",
        "plans": [
             {"id": "1m", "label": "▶️ 1 Month", "price": 59},
             {"id": "3m", "label": "▶️ 3 Months", "price": 149}
        ]
    },
    # Aur bhi services yahan add kar sakte hain...
}

# --- HELPER: GENERATE ORDER ID ---
def get_order_id():
    return "JB" + "".join(random.choices(string.ascii_uppercase + string.digits, k=10))

# --- HELPER: MAIN DASHBOARD BUTTONS ---
def get_dashboard_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🛒 Start Payment", callback_data="open_shop")],
        [InlineKeyboardButton("🛍️ Telegram Accounts", callback_data="dummy_tg"), InlineKeyboardButton("💰 My Coins", callback_data="dummy_coins")],
        [InlineKeyboardButton("🔗 Referral Link", callback_data="dummy_ref"), InlineKeyboardButton("📜 Terms", callback_data="dummy_terms")],
        [InlineKeyboardButton("📞 Contact", url="https://t.me/YourAdminID"), InlineKeyboardButton("🆘 Help", callback_data="dummy_help")]
    ])

# --- HELPER: SERVICE GRID BUTTONS ---
def get_services_kb():
    buttons = []
    # Create buttons for each service category
    for key, data in SERVICES.items():
        buttons.append(InlineKeyboardButton(data["name"], callback_data=f"srv|{key}"))
    
    # 2 Column Grid
    grid = []
    for i in range(0, len(buttons), 2):
        grid.append(buttons[i:i+2])
    
    grid.append([InlineKeyboardButton("🔙 Back to Main Menu", callback_data="main_menu")])
    return InlineKeyboardMarkup(grid)

# --- START COMMAND ---
@app.on_message(filters.command("start"))
async def start(client, message):
    if message.from_user.id in USER_STATE: del USER_STATE[message.from_user.id]
    
    text = (
        f"Hey, {message.from_user.first_name}\n\n"
        "🌟 **Welcome to Jarvis Bazar Payment Bot!**\n"
        "🌟\n"
        "🛍️ **Securely make payments using UPI!**\n\n"
        "👇 **Choose an option below:**"
    )
    
    await message.reply_photo(photo=START_IMAGE_URL, caption=text, reply_markup=get_dashboard_kb())

# --- CALLBACK HANDLER ---
@app.on_callback_query()
async def handle_cb(client, callback: CallbackQuery):
    data = callback.data
    uid = callback.from_user.id

    # 1. MAIN MENU (Dashboard)
    if data == "main_menu":
        if uid in USER_STATE: del USER_STATE[uid]
        text = f"Hey, {callback.from_user.first_name}\n\n🌟 **Welcome to Jarvis Bazar Payment Bot!**\n👇 **Choose an option below:**"
        try:
            await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption=text), reply_markup=get_dashboard_kb())
        except:
            await callback.message.delete()
            await client.send_photo(uid, START_IMAGE_URL, caption=text, reply_markup=get_dashboard_kb())

    # 2. OPEN SHOP (Service Grid)
    elif data == "open_shop":
        text = "🛒 **Select a Service**\n\nChoose the service you want to purchase:"
        try:
            await callback.message.edit_caption(text, reply_markup=get_services_kb())
        except:
            await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption=text), reply_markup=get_services_kb())

    # 3. SERVICE SELECTED -> SHOW PLANS
    elif data.startswith("srv|"):
        _, srv_key = data.split("|")
        service = SERVICES.get(srv_key)
        
        text = (
            f"**{service['name']}**\n\n"
            f"{service['desc']}\n\n"
            "**Select duration and pricing:**"
        )
        
        # Make buttons for plans
        btns = []
        for plan in service["plans"]:
            btn_text = f"{plan['label']} - ₹{plan['price']}"
            btns.append([InlineKeyboardButton(btn_text, callback_data=f"buy|{srv_key}|{plan['id']}")])
        
        btns.append([InlineKeyboardButton("🔙 Back to Services", callback_data="open_shop")])
        
        try: await callback.message.edit_caption(text, reply_markup=InlineKeyboardMarkup(btns))
        except: await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption=text), reply_markup=InlineKeyboardMarkup(btns))

    # 4. PLAN SELECTED -> SHOW PAYMENT PAGE (QR)
    elif data.startswith("buy|"):
        _, srv_key, plan_id = data.split("|")
        service = SERVICES.get(srv_key)
        plan = next((p for p in service["plans"] if p["id"] == plan_id), None)
        
        # Generate Order ID
        order_id = get_order_id()
        
        # Save state for checking
        USER_STATE[uid] = {
            "srv": service["name"],
            "plan": plan["label"],
            "amt": plan["price"],
            "oid": order_id
        }
        
        text = (
            f"💳 **Place Your Order**\n\n"
            f"**Service:** {service['name']}\n"
            f"**Duration:** {plan['label']}\n"
            f"**Amount:** ₹{plan['price']}\n"
            f"**Order ID:** `{order_id}`\n\n"
            f"⏰ **Pay within 10 minutes to place your order**\n\n"
            f"Scan the QR code to make payment."
        )
        
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Check Payment", callback_data="check_payment")],
            [InlineKeyboardButton("🔙 Cancel Order", callback_data=f"srv|{srv_key}")]
        ])
        
        # Show QR Code
        try: await callback.message.edit_media(InputMediaPhoto(QR_IMAGE_URL, caption=text), reply_markup=btns)
        except: 
            await callback.message.delete()
            await client.send_photo(uid, QR_IMAGE_URL, caption=text, reply_markup=btns)

    # 5. CHECK PAYMENT (Verify)
    elif data == "check_payment":
        if uid not in USER_STATE:
            return await callback.answer("Session expired. Please start again.", show_alert=True)
            
        # Ask for Proof (Screenshot/UTR)
        USER_STATE[uid]["step"] = "waiting_proof"
        
        text = "📸 **Verify Payment**\n\nPlease upload the **Screenshot** or enter the **UTR Number** to verify your payment."
        
        try: await callback.message.edit_caption(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Cancel", callback_data="main_menu")]]))
        except: await callback.message.edit_text(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Cancel", callback_data="main_menu")]]))

    # 6. DUMMY BUTTONS (For visuals)
    elif data.startswith("dummy"):
        await callback.answer("This feature is coming soon!", show_alert=True)

# --- MESSAGE HANDLER (For Proof) ---
@app.on_message(filters.photo | filters.text)
async def handle_inputs(client, message):
    uid = message.from_user.id
    if uid not in USER_STATE or "step" not in USER_STATE[uid]: return
    
    state = USER_STATE[uid]
    
    # User ne proof bheja
    if state["step"] == "waiting_proof":
        
        # Admin ko forward karein
        order_info = (
            f"🔔 **NEW ORDER RECEIVED**\n"
            f"👤 User: {message.from_user.mention}\n"
            f"🛒 Item: {state['srv']} ({state['plan']})\n"
            f"💰 Amount: ₹{state['amt']}\n"
            f"🆔 Order ID: `{state['oid']}`\n"
            f"👇 **Proof Attached Below:**"
        )
        
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Approve", callback_data=f"appr|{uid}"), InlineKeyboardButton("❌ Reject", callback_data=f"rej|{uid}")]
        ])
        
        if message.photo:
            await client.send_photo(ADMIN_ID, message.photo.file_id, caption=order_info, reply_markup=btns)
        else:
            await client.send_message(ADMIN_ID, f"{order_info}\n\n🔢 **UTR/Ref:** `{message.text}`", reply_markup=btns)
            
        await message.reply("✅ **Payment verification submitted!**\nPlease wait while we verify your order.")
        del USER_STATE[uid]

    # Admin Actions (Same as before)
    elif uid == ADMIN_ID:
        # (Admin logic pichle code jaisa hi rakh sakte hain)
        pass 

# --- ADMIN CALLBACKS (Approve/Reject) ---
@app.on_callback_query(filters.regex(r"^(appr|rej)\|"))
async def admin_actions(client, callback: CallbackQuery):
    action, target_uid = callback.data.split("|")
    target_uid = int(target_uid)
    
    if action == "appr":
        await callback.message.edit_caption("✅ **Order Approved!**\nSend product details now (Reply to this message).")
        # Note: Iske liye ek simple reply logic chahiye hoga admin side pe
        ADMIN_STATE = {callback.from_user.id: {"target": target_uid}} # Simple global state for demo
        
    elif action == "rej":
        await callback.message.edit_caption("❌ **Order Rejected.**")
        try: await client.send_message(target_uid, "❌ **Payment Rejected.** Please contact admin.")
        except: pass

print("Bot deployed...")
app.run()
