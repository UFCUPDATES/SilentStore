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

# --- TEXT DESCRIPTIONS (Video Wala Text) ---
DESC_OTP = "• Activation via Mobile Number & OTP.\n• 100% Secure & Trusted."
DESC_INVITE = "• Subscription activated on your Email.\n• We will send an invite link."
DESC_IDPASS = "• We will provide Email & Password.\n• Login and enjoy."

# --- 🛒 FULL PRODUCT LIST (Video Se) ---
SERVICES = {
    # 1. OTP Based (Mobile Number maangega)
    "hotstar": {
        "name": "Hotstar Super/Premium",
        "type": "otp",
        "desc": f"🎬 **Hotstar Plans**\n\n{DESC_OTP}",
        "plans": [
            {"id": "sup_1m", "label": "Super 1 Month", "price": 40},
            {"id": "prem_1m", "label": "Premium 1 Month", "price": 80}
        ]
    },
    "sonyliv": {
        "name": "SonyLIV Premium",
        "type": "otp",
        "desc": f"📺 **SonyLIV Premium**\n\n{DESC_OTP}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 40}]
    },
    "zee5": {
        "name": "Zee5 Premium",
        "type": "otp",
        "desc": f"📺 **Zee5 Premium**\n\n{DESC_OTP}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 40}, {"id": "1y", "label": "1 Year", "price": 200}]
    },
    "hoichoi": {
        "name": "Hoichoi Premium",
        "type": "otp",
        "desc": f"📽 **Hoichoi Premium**\n\n{DESC_OTP}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 40}]
    },

    # 2. Invite Based (Email Maangega)
    "canva": {
        "name": "Canva Premium (Edu)",
        "type": "invite",
        "desc": f"🎨 **Canva Premium**\n\n{DESC_INVITE}",
        "plans": [
            {"id": "1m", "label": "1 Month", "price": 25},
            {"id": "6m", "label": "6 Months", "price": 75},
            {"id": "12m", "label": "1 Year", "price": 100}
        ]
    },
    "yt_prem": {
        "name": "YouTube Premium",
        "type": "invite",
        "desc": f"▶️ **YouTube Premium**\n\n{DESC_INVITE}",
        "plans": [
            {"id": "1m", "label": "1 Month", "price": 25}
        ]
    },
    "gemini": {
        "name": "Gemini + 2TB AI",
        "type": "invite",
        "desc": f"🤖 **Gemini Advanced AI**\n\n{DESC_INVITE}",
        "plans": [
            {"id": "1m", "label": "1 Month", "price": 35},
            {"id": "share_1y", "label": "1 Year Shared", "price": 150}
        ]
    },
    "adobe": {
        "name": "Adobe Creative Cloud",
        "type": "invite", 
        "desc": f"🎨 **Adobe All Apps**\n\n{DESC_INVITE}\n(Need Email & Pass if upgrading existing)",
        "plans": [{"id": "1m", "label": "1 Month", "price": 199}]
    },
    "duolingo": {
        "name": "Super Duolingo",
        "type": "invite",
        "desc": f"🦉 **Super Duolingo**\n\n{DESC_INVITE}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 40}]
    },
    "octohide": {
        "name": "Octohide VPN",
        "type": "invite",
        "desc": f"🛡 **Octohide VPN**\n\n{DESC_INVITE}",
        "plans": [{"id": "3m", "label": "3 Months", "price": 60}]
    },
    "cosine": {
        "name": "Cosine Professional",
        "type": "invite",
        "desc": f"💻 **Cosine AI Coding**\n\n{DESC_INVITE}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 50}]
    },
    "lovable": {
        "name": "Lovable AI Pro",
        "type": "invite",
        "desc": f"❤️ **Lovable AI**\n\n{DESC_INVITE}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 50}]
    },

    # 3. Standard ID/Pass (Payment ke baad Admin ID dega)
    "crunchy": {
        "name": "Crunchyroll Mega Fan",
        "type": "std",
        "desc": f"🍿 **Crunchyroll**\n\n{DESC_IDPASS}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 40}]
    },
    "prime": {
        "name": "Prime Video",
        "type": "std",
        "desc": f"📦 **Amazon Prime Video**\n\n{DESC_IDPASS}\n(1 Month is Shared Account)",
        "plans": [
            {"id": "1m", "label": "1 Month", "price": 25},
            {"id": "6m", "label": "6 Months (Personal)", "price": 175}
        ]
    },
    "amz_shop": {
        "name": "Amazon Prime (Shopping)",
        "type": "std",
        "desc": f"🛍 **Amazon Prime Shopping**\n\n{DESC_IDPASS}",
        "plans": [{"id": "1m", "label": "1 Month", "price": 70}]
    },
    "combo": {
        "name": "YouTube + Prime",
        "type": "std",
        "desc": "📺 **Combo Pack**\n\nGet YouTube Premium + Prime Video together!",
        "plans": [{"id": "1m", "label": "1 Month", "price": 45}]
    },
    "family": {
        "name": "Family Plans",
        "type": "std",
        "desc": "👨‍👩‍👧 **Full Family Accounts**",
        "plans": [
            {"id": "yt_fam", "label": "YouTube Family", "price": 75},
            {"id": "pv_fam", "label": "Prime Video Family", "price": 75}
        ]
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
    buttons = []
    for key, data in SERVICES.items():
        buttons.append(InlineKeyboardButton(data["name"], callback_data=f"srv|{key}"))
    
    # Grid Layout (2 buttons per row)
    grid = [buttons[i:i+2] for i in range(0, len(buttons), 2)]
    grid.append([InlineKeyboardButton("🔙 Back to Main Menu", callback_data="main_menu")])
    return InlineKeyboardMarkup(grid)

# --- BOT COMMANDS ---
@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_photo(
        START_IMAGE_URL, 
        caption=f"Hey, **{message.from_user.first_name}**\n\n🌟 **Welcome to Jarvis Bazar Payment Bot!**\n💳 Securely make payments using UPI!\n\n👇 **Choose an option below:**", 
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
        await callback.message.edit_caption("🛒 **Select a Service**\nChoose the streaming service you want to purchase:", reply_markup=get_services_keyboard())

    elif data == "terms":
        await callback.answer("Policy: No Refunds after delivery.", show_alert=True)

    # Product Details
    elif data.startswith("srv|"):
        key = data.split("|")[1]
        srv = SERVICES[key]
        btns = []
        for plan in srv["plans"]:
            btns.append([InlineKeyboardButton(f"⏱ {plan['label']} - ₹{plan['price']}", callback_data=f"pay|{key}|{plan['id']}")])
        btns.append([InlineKeyboardButton("🔙 Back to Services", callback_data="open_shop")])
        
        await callback.message.edit_caption(f"**{srv['name']}**\n\n{srv['desc']}\n\n👇 **Select duration and pricing:**", reply_markup=InlineKeyboardMarkup(btns))

    # Payment QR Show
    elif data.startswith("pay|"):
        _, key, plan_id = data.split("|")
        srv = SERVICES[key]
        plan = next(p for p in srv["plans"] if p["id"] == plan_id)
        
        text = (
            f"💳 **Place Your Order**\n\n"
            f"Service: **{srv['name']}**\n"
            f"Duration: **{plan['label']}**\n"
            f"Amount: **₹{plan['price']}**\n"
            f"Order ID: `JBZR{uid}X{plan_id}`\n\n"
            f"⏰ Pay within 10 minutes.\n"
            f"👇 **Scan QR or Pay to:**\n`{UPI_ID}`"
        )
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Check Payment (Submit Proof)", callback_data=f"proof|{key}|{plan_id}")],
            [InlineKeyboardButton("🔙 Back", callback_data=f"srv|{key}")]
        ])
        
        # Edit media to show QR
        await callback.message.edit_media(InputMediaPhoto(QR_IMAGE_URL, caption=text), reply_markup=btns)

    # Ask for Screenshot
    elif data.startswith("proof|"):
        _, key, plan_id = data.split("|")
        USER_STATE[uid] = {"step": ST_PHOTO, "key": key, "plan_id": plan_id}
        await callback.message.edit_caption("📸 **Upload Payment Screenshot**\n\nPlease send the screenshot of your payment now.", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel")]]))

    elif data == "cancel":
        if uid in USER_STATE: del USER_STATE[uid]
        await callback.message.delete()
        await client.send_message(uid, "❌ Transaction Cancelled.", reply_markup=get_start_keyboard())

    # --- ADMIN ACTIONS (Buttons click karne par) ---
    
    # 1. Invite Sent Confirm
    elif data.startswith("adm_inv|"):
        target_uid = int(data.split("|")[1])
        try:
            await client.send_message(target_uid, "✅ **Order Completed!**\n\nWe have sent the Invite Link to your Email.\nPlease check your Inbox/Spam folder and join.")
            await callback.edit_message_caption("✅ **Invite Sent & Order Closed.**")
        except: pass

    # 2. Standard Approval (Admin will type credentials)
    elif data.startswith("adm_std|"):
        target_uid = int(data.split("|")[1])
        USER_STATE[ADMIN_ID] = {"step": ST_ADMIN_TXT, "target": target_uid}
        await callback.edit_message_caption("✍️ **Enter ID/Pass/Text to send to user:**")

    # 3. OTP Approval (Ask Number)
    elif data.startswith("adm_otp|"):
        target_uid = int(data.split("|")[1])
        await client.send_message(target_uid, "✅ **Payment Accepted!**\n\nTo login, please send your **Mobile Number** now.")
        USER_STATE[target_uid] = {"step": ST_WAIT_NUM}
        await callback.edit_message_caption("⏳ **Waiting for User Number...**")

    # 4. Request OTP
    elif data.startswith("adm_reqotp|"):
        target_uid = int(data.split("|")[1])
        await client.send_message(target_uid, "🔔 **OTP Requested!**\n\nPlease send the **OTP** sent to your number.")
        USER_STATE[target_uid] = {"step": ST_WAIT_OTP}
        await callback.edit_message_caption("⏳ **Waiting for OTP...**")

    # 5. Confirm OTP Success
    elif data.startswith("adm_suc|"):
        target_uid = int(data.split("|")[1])
        await client.send_message(target_uid, "✅ **Login Successful!**\n\nThank you for purchasing.")
        await callback.edit_message_caption("✅ **Order Closed (Success).**")

    # 6. Reject
    elif data.startswith("adm_rej|"):
        target_uid = int(data.split("|")[1])
        await client.send_message(target_uid, "❌ **Payment Rejected.**\nPlease contact Admin for support.")
        await callback.edit_message_caption("❌ **Order Rejected.**")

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
        await message.reply("📝 **Screenshot Received.**\n\nNow please type the **UTR / Transaction ID** (or write 'Paid'):")

    # Step 2: User sends UTR -> Check Product Type
    elif step == ST_UTR:
        if not message.text: return
        state["utr"] = message.text
        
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
            if srv_type == "std": del USER_STATE[uid] # Clear state for STD users as they just wait now

    # Step 3: User sends Email (Only for Invite products)
    elif step == ST_WAIT_EMAIL:
        state["email"] = message.text
        await send_proof_to_admin(client, uid, state)
        await message.reply("✅ **Details Submitted!**\nAdmin will send the invite to your email shortly.")
        del USER_STATE[uid]

    # Step 4: User sends Mobile Number (OTP Flow)
    elif step == ST_WAIT_NUM:
        await client.send_message(ADMIN_ID, f"📱 **User Number:** `{message.text}`\nUser: {uid}", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Request OTP", callback_data=f"adm_reqotp|{uid}")]]))
        await message.reply("✅ Sent to Admin. Waiting for OTP request...")

    # Step 5: User sends OTP (OTP Flow)
    elif step == ST_WAIT_OTP:
        await client.send_message(ADMIN_ID, f"🔑 **OTP:** `{message.text}`\nUser: {uid}", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Confirm Login", callback_data=f"adm_suc|{uid}")]]))
        await message.reply("✅ OTP Sent to Admin.")
        del USER_STATE[uid]

async def send_proof_to_admin(client, uid, state):
    srv = SERVICES[state["key"]]
    plan_id = state["plan_id"]
    plan = next(p for p in srv["plans"] if p["id"] == plan_id)
    
    caption = (
        f"🚨 **NEW ORDER** 🚨\n\n"
        f"👤 User: `{uid}`\n"
        f"🛒 Item: **{srv['name']}**\n"
        f"📅 Plan: {plan['label']}\n"
        f"💰 Price: ₹{plan['price']}\n"
        f"🧾 UTR: `{state['utr']}`"
    )

    btns = []
    if srv["type"] == "invite":
        caption += f"\n📧 **Email:** `{state.get('email', 'N/A')}`"
        btns.append([InlineKeyboardButton("✅ Invite Sent (Close Order)", callback_data=f"adm_inv|{uid}")])
    
    elif srv["type"] == "otp":
        btns.append([InlineKeyboardButton("✅ Approve (Ask Number)", callback_data=f"adm_otp|{uid}")])
    
    else: # std
        btns.append([InlineKeyboardButton("✅ Approve (Send Creds)", callback_data=f"adm_std|{uid}")])
    
    btns.append([InlineKeyboardButton("❌ Reject Payment", callback_data=f"adm_rej|{uid}")])

    await client.send_photo(ADMIN_ID, state["pid_proof"], caption=caption, reply_markup=InlineKeyboardMarkup(btns))

print("Bot with FULL Services Started...")
app.run()
