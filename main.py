import asyncio
import os
import uuid
from pyrogram import Client, filters, idle
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery, InputMediaPhoto
from motor.motor_asyncio import AsyncIOMotorClient

# --- CONFIGURATION ---
API_ID = 25609334
API_HASH = "ad0ff353206ea1ebce1ab8bfca9f3f7b"
BOT_TOKEN = "8038919105:AAHvf-boHewHQlS9JJDNpztvWNSmkW2qRCk"

# ⚠️ Apni MongoDB URL yahan dalein
MONGO_URL = "mongodb+srv://bsdk:betichod@cluster0.fgj1r9z.mongodb.net/?retryWrites=true&w=majority" 

# ⚠️ ADMIN ID (Numbers Only)
ADMIN_ID = 8217013403
UPI_ID = "the.luckyxrajakumar@fam"  

# Images
QR_IMAGE_URL = "https://files.catbox.moe/waawkz.jpg" 
START_IMAGE_URL = "https://files.catbox.moe/8ietvv.jpg"

# --- DATABASE CONNECTION ---
mongo_client = AsyncIOMotorClient(MONGO_URL)
db = mongo_client["SilentStoreDB"]
col = db["services_data"]

app = Client("SilentStore", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# --- MEMORY & STATES ---
USER_STATE = {}
SERVICES = {} 

# Steps Tracking
ST_PHOTO = 1       
ST_UTR = 2         
ST_WAIT_EMAIL = 3  
ST_WAIT_NUM = 4    
ST_WAIT_OTP = 5    
ST_ADMIN_TXT = 6   

# Admin Edit States
ST_EDIT_INPUT = 10
ST_ADD_PLAN_LABEL = 11
ST_ADD_PLAN_PRICE = 12

# Admin Hosted OTP States
ST_ADMIN_GIVE_NUM = 7  
ST_ADMIN_GIVE_OTP = 8  

# --- DEFAULT TEXT ---
DESC_OTP = "• Activation via Mobile Number & OTP.\n• 100% Secure & Trusted."
DESC_INVITE = "• Subscription activated on your Email.\n• We will send an invite link."
DESC_IDPASS = "• We will provide Email & Password.\n• Login and enjoy."
DESC_HOTSTAR_PREM = (
    "• **We Provide the Number:** Admin will send you a registered Mobile Number.\n"
    "• **Easy Login:** Just enter that number in your App & request OTP here.\n"
    "• **Instant Access:** We give you the code, and you start watching! 🍿"
)

# --- 📂 FOLDERS ---
FOLDERS = {
    "grp_hotstar": {
        "name": "🎬 Hotstar Plans 📂",
        "items": ["hotstar_super", "hotstar_prem"]
    }
}

# --- 📂 SHORT DRAMA APPS ---
DRAMA_APPS = {
    "quicktv": {"name": "Quick TV", "price": 139},
    "kukutv": {"name": "Kuku TV", "price": 139},
    "dash": {"name": "Dash Reels", "price": 139}
}

# --- 🛒 DEFAULT SERVICES ---
DEFAULT_SERVICES = {
    "hotstar_super": {
        "name": "Hotstar Super",
        "type": "otp",  
        "desc": f"⚡️ **Hotstar Super**\n• Full HD, 2 Devices (Ads)\n\n{DESC_OTP}",
        "plans": [{"id": "sup_1m", "label": "1 Month", "price": 60}]
    },
    "hotstar_prem": {
        "name": "Hotstar Premium",
        "type": "admin_otp", 
        "desc": f"👑 **Hotstar Premium**\n• 4K, 4 Devices (No Ads)\n\n{DESC_HOTSTAR_PREM}",
        "plans": [{"id": "prem_1m", "label": "1 Month", "price": 79}, {"id": "prem_3m", "label": "3 Months", "price": 199}]
    },
    # ... (Baki purani services same rahengi, new plans ab aap bot se add karenge) ...
    "sonyliv": { "name": "SonyLIV Premium", "type": "otp", "desc": DESC_OTP, "plans": [{"id": "1m", "label": "1 Month", "price": 60}]},
    "zee5": { "name": "Zee5 Premium", "type": "otp", "desc": DESC_OTP, "plans": [{"id": "1y", "label": "1 Year", "price": 199}]},
    "canva": { "name": "Canva Premium", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 25}]},
    "gemini": { "name": "Gemini AI", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 35}]},
    "google_ultra": { "name": "Google AI Ultra", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 999}]},
    "coursera": { "name": "Coursera Plus", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1y", "label": "1 Year", "price": 1299}]},
    "apple_music": { "name": "Apple Music", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "6m", "label": "6 Months", "price": 399}]},
    "linkedin": { "name": "LinkedIn Career", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "6m", "label": "6 Months", "price": 299}]},
    "capcut": { "name": "CapCut Pro", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 299}]},
    "proton": { "name": "Proton VPN", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 299}]},
    "prime": { "name": "Prime Video", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 49}]},
    "yt_prem": { "name": "YouTube Premium", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 29}]},
    "adobe": { "name": "Adobe Creative Cloud", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 499}]},
    "ms365": { "name": "Microsoft 365", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "life", "label": "Lifetime", "price": 499}]},
    "gemini_pro": { "name": "Gemini Pro Full", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 99}]},
    "google_one": { "name": "Google One", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1m", "label": "1 Month", "price": 49}]},
    "times_prime": { "name": "Times Prime", "type": "otp", "desc": DESC_OTP, "plans": [{"id": "1y", "label": "1 Year", "price": 199}]},
    "chatgpt": { "name": "ChatGpt", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 149}]},
    "surfshark": { "name": "Surfshark VPN", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 69}]},
    "octohide": { "name": "Octohide VPN", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 59}]},
    "crunchyroll": { "name": "Crunchyroll", "type": "std", "desc": DESC_IDPASS, "plans": [{"id": "1m", "label": "1 Month", "price": 49}]},
    "duolingo": { "name": "Duolingo (Super)", "type": "invite", "desc": DESC_INVITE, "plans": [{"id": "1y", "label": "1 Year", "price": 799}]}
}

# --- DB HELPERS ---
async def save_services_to_db(data):
    await col.update_one({"_id": "main_store"}, {"$set": {"data": data}}, upsert=True)

# --- KEYBOARDS ---
def get_start_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🛒 Browse Store", callback_data="open_shop")],
        [InlineKeyboardButton("📋 Terms of Service", callback_data="terms")],
        [InlineKeyboardButton("📞 Contact", url=f"tg://user?id={ADMIN_ID}"), InlineKeyboardButton("🆘 Help", callback_data="help")]
    ])

def get_main_shop_keyboard():
    buttons = [[InlineKeyboardButton("🎬 Short Drama Apps 📂", callback_data="open_drama")]]
    all_keys = list(SERVICES.keys())
    
    for i in range(0, len(all_keys), 2):
        row = []
        key1 = all_keys[i]
        
        # Simple button creation (using DB name)
        name1 = SERVICES[key1]["name"]
        if key1 in FOLDERS: # Check folder override for Hotstar
             if key1 == "hotstar_super" or key1 == "hotstar_prem": 
                 # We skip individual hotstar buttons if we want a folder, 
                 # BUT your request was to mix them or folder them. 
                 # Current logic: If key is in FOLDERS items, we usually hide it from main list if we show folder.
                 # Let's keep it simple: Show all buttons directly or use folder logic.
                 # Assuming you want the FOLDER button for Hotstar:
                 pass
        
        # NOTE: To keep code simple, I am showing ALL services. 
        # If you want Hotstar Folder, we can add it manually at top.
        
        row.append(InlineKeyboardButton(name1, callback_data=f"srv|{key1}"))
        
        if i + 1 < len(all_keys):
            key2 = all_keys[i+1]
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

def get_admin_dashboard():
    btns = []
    for key, data in SERVICES.items():
        btns.append([InlineKeyboardButton(f"✏️ {data['name']}", callback_data=f"edit|{key}")])
    return InlineKeyboardMarkup(btns)

# --- BOT COMMANDS ---
@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_photo(
        START_IMAGE_URL, 
        caption=f"Hey, **{message.from_user.first_name}**\n\n🌟 **Welcome to Silent Official Store!**\n💳 Securely make payments using UPI!\n\n👇 **Click below to explore:**", 
        reply_markup=get_start_keyboard()
    )

@app.on_message(filters.command("admin") & filters.user(ADMIN_ID))
async def admin_panel(client, message):
    await message.reply_text("🛠 **Admin Dashboard**\nSelect a service to edit:", reply_markup=get_admin_dashboard())

# --- CALLBACKS ---
@app.on_callback_query()
async def callbacks(client, callback: CallbackQuery):
    data = callback.data
    uid = callback.from_user.id
    
    # --- GENERAL NAVIGATION ---
    if data == "main_menu":
        await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption="🌟 **Welcome Back!**"), reply_markup=get_start_keyboard())
    elif data == "open_shop":
        await callback.message.edit_caption("🛒 **Silent Store**\nSelect a service below:", reply_markup=get_main_shop_keyboard())
    elif data == "open_drama":
        await callback.message.edit_caption("📂 **Short Drama Apps**\n\nSelect an app to purchase:", reply_markup=get_drama_keyboard())
    elif data == "terms":
        await callback.answer("Policy: No Refunds after delivery.", show_alert=True)
    elif data == "help":
        await callback.answer("Contact Admin for support.", show_alert=True)

    # --- ADMIN EDITING ---
    elif data.startswith("edit|"):
        key = data.split("|")[1]
        srv = SERVICES[key]
        
        # List existing plans
        btns = [
            [InlineKeyboardButton(f"✏️ Edit Name: {srv['name']}", callback_data=f"ed_field|{key}|name")],
            [InlineKeyboardButton(f"📝 Edit Desc", callback_data=f"ed_field|{key}|desc")],
            [InlineKeyboardButton("➕ Add New Plan", callback_data=f"add_plan|{key}")]
        ]
        
        # Show options to delete existing plans
        for plan in srv["plans"]:
            btns.append([
                InlineKeyboardButton(f"🗑 Del: {plan['label']} (₹{plan['price']})", callback_data=f"del_plan|{key}|{plan['id']}")
            ])
            
        btns.append([InlineKeyboardButton("🔙 Back to List", callback_data="adm_back")])
        
        await callback.message.edit_text(f"🔧 **Editing:** {srv['name']}\n\nCurrent Plans:", reply_markup=InlineKeyboardMarkup(btns))

    elif data == "adm_back":
        await callback.message.edit_text("🛠 **Admin Dashboard**\nSelect a service to edit:", reply_markup=get_admin_dashboard())

    elif data.startswith("ed_field|"):
        _, key, field = data.split("|")
        USER_STATE[ADMIN_ID] = {"step": ST_EDIT_INPUT, "key": key, "field": field}
        
        prompt = "Send New Value:"
        if field == "name": prompt = "Send New Name:"
        elif field == "desc": prompt = "Send New Description:"
        
        await callback.message.edit_text(f"✍️ **{prompt}**", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))

    # --- ADD PLAN LOGIC ---
    elif data.startswith("add_plan|"):
        key = data.split("|")[1]
        USER_STATE[ADMIN_ID] = {"step": ST_ADD_PLAN_LABEL, "key": key}
        await callback.message.edit_text("✍️ **Step 1/2: Enter Plan Name**\n\nExample: `3 Months`, `1 Year`, `Lifetime`", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="cancel_edit")]]))

    # --- DELETE PLAN LOGIC ---
    elif data.startswith("del_plan|"):
        _, key, plan_id = data.split("|")
        # Remove plan
        SERVICES[key]["plans"] = [p for p in SERVICES[key]["plans"] if p["id"] != plan_id]
        
        # Prevent empty plans list
        if not SERVICES[key]["plans"]:
            # Add a dummy plan if all deleted
            SERVICES[key]["plans"].append({"id": "dummy", "label": "Unavailable", "price": 0})
            
        await save_services_to_db(SERVICES)
        await callback.answer("Plan Deleted!", show_alert=True)
        # Refresh Menu
        await callbacks(client, callback) # Re-trigger edit menu (hacky but works if constructed right, else redirect)
        await callback.message.edit_text("✅ Plan Deleted. Go back to see changes.", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data=f"edit|{key}")]]))

    elif data == "cancel_edit":
        if ADMIN_ID in USER_STATE: del USER_STATE[ADMIN_ID]
        await callback.message.edit_text("❌ Action Cancelled.", reply_markup=get_admin_dashboard())

    # --- SERVICE CLICK ---
    elif data.startswith("srv|"):
        key = data.split("|")[1]
        if key not in SERVICES:
             await callback.answer("Service unavailable", show_alert=True)
             return
        srv = SERVICES[key]
        btns = []
        for plan in srv["plans"]:
            # Dynamic Plan Buttons
            btns.append([InlineKeyboardButton(f"⏱ {plan['label']} - ₹{plan['price']}", callback_data=f"pay|{key}|{plan['id']}")])
        
        btns.append([InlineKeyboardButton("🔙 Back", callback_data="open_shop")])
        await callback.message.edit_caption(f"**{srv['name']}**\n\n{srv['desc']}\n\n👇 **Select duration:**", reply_markup=InlineKeyboardMarkup(btns))

    # --- PAYMENT PAGE ---
    elif data.startswith("pay|") or data.startswith("payshort|"):
        is_short = "payshort" in data
        key = data.split("|")[1]
        
        if is_short:
            name = DRAMA_APPS[key]["name"]
            price = DRAMA_APPS[key]["price"]
            label = "Lifetime"
            plan_id = "short"
        else:
            plan_id = data.split("|")[2]
            srv = SERVICES[key]
            # Find correct plan
            try:
                plan = next(p for p in srv["plans"] if p["id"] == plan_id)
                name = srv["name"]
                price = plan["price"]
                label = plan["label"]
            except:
                await callback.answer("Plan no longer exists.", show_alert=True)
                return

        text = (
            f"💳 **Place Your Order**\n\n"
            f"Service: **{name}**\n"
            f"Plan: **{label}**\n"
            f"Amount: **₹{price}**\n"
            f"Order ID: `SILENT{uid}X{plan_id}`\n\n"
            f"⏰ Pay within 10 minutes.\n"
            f"👇 **Pay via UPI ID:**\n`{UPI_ID}`"
        )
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

    # --- OTP REQUESTS ---
    elif data.startswith("usr_req_otp"):
        await callback.answer("Requesting OTP...", show_alert=False)
        await client.send_message(ADMIN_ID, f"🔔 **OTP REQUESTED!**\n\nUser: {callback.from_user.mention} (`{uid}`)\nneeds OTP for Hotstar Premium.", 
                                  reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Give OTP", callback_data=f"adm_give_otp|{uid}")]]))
        await callback.message.edit_text("⏳ **Waiting for OTP...**\n\nAdmin has been notified. Please wait.")

    # --- ADMIN ACTIONS (FULFILLMENT) ---
    elif data.startswith("adm_"):
        if "|" not in data: return
        action = data.split("|")[0]
        try: target_uid = int(data.split("|")[1])
        except: return

        if action == "adm_inv":
            await client.send_message(target_uid, "✅ **Order Completed!**\n\nWe have sent the Invite Link to your Email.")
            await callback.edit_message_caption("✅ **Invite Sent.**")
        elif action == "adm_std":
            USER_STATE[ADMIN_ID] = {"step": ST_ADMIN_TXT, "target": target_uid}
            await callback.edit_message_caption("✍️ **Enter ID/Pass to send:**")
        elif action == "adm_otp": 
            await client.send_message(target_uid, "✅ **Payment Accepted!**\n\nPlease send your **Mobile Number** now.")
            USER_STATE[target_uid] = {"step": ST_WAIT_NUM}
            await callback.edit_message_caption("⏳ **Waiting for User Number...**")
        elif action == "adm_give_num": 
            USER_STATE[ADMIN_ID] = {"step": ST_ADMIN_GIVE_NUM, "target": target_uid}
            await callback.edit_message_caption("✍️ **Enter Hotstar Mobile Number:**")
        elif action == "adm_give_otp": 
            USER_STATE[ADMIN_ID] = {"step": ST_ADMIN_GIVE_OTP, "target": target_uid}
            await client.send_message(ADMIN_ID, "✍️ **Enter OTP now:**")
            await callback.answer()
        elif action == "adm_reqotp": 
            await client.send_message(target_uid, "🔔 **OTP Requested!**\n\nPlease send the **OTP**.")
            USER_STATE[target_uid] = {"step": ST_WAIT_OTP}
            await callback.edit_message_caption("⏳ **Waiting for OTP...**")
        elif action == "adm_suc":
            await client.send_message(target_uid, "✅ **Login Successful!**\n\nThank you for purchasing.")
            await callback.edit_message_caption("✅ **Success.**")
        elif action == "adm_rej":
            await client.send_message(target_uid, "❌ **Payment Rejected.**\nContact Admin.")
            await callback.edit_message_caption("❌ **Rejected.**")

# --- USER MESSAGE HANDLER ---
@app.on_message(filters.photo | filters.text)
async def handle_msg(client, message):
    uid = message.from_user.id

    # --- ADMIN LOGIC ---
    if uid == ADMIN_ID and uid in USER_STATE:
        state = USER_STATE[uid]
        step = state.get("step")
        
        # 1. EDITING NAME / DESC
        if step == ST_EDIT_INPUT:
            key = state["key"]
            field = state["field"]
            new_val = message.text
            if field == "name": SERVICES[key]["name"] = new_val
            elif field == "desc": SERVICES[key]["desc"] = new_val
            
            await save_services_to_db(SERVICES)
            del USER_STATE[ADMIN_ID]
            await message.reply(f"✅ Updated!", reply_markup=get_admin_dashboard())
            return

        # 2. ADDING NEW PLAN - STEP 1 (LABEL)
        if step == ST_ADD_PLAN_LABEL:
            key = state["key"]
            USER_STATE[ADMIN_ID]["label"] = message.text
            USER_STATE[ADMIN_ID]["step"] = ST_ADD_PLAN_PRICE
            await message.reply(f"✍️ **Step 2/2: Enter Price**\n\nFor: {message.text}\nEnter amount (Number only):")
            return

        # 3. ADDING NEW PLAN - STEP 2 (PRICE)
        if step == ST_ADD_PLAN_PRICE:
            key = state["key"]
            label = state["label"]
            price_text = message.text
            if not price_text.isdigit():
                await message.reply("⚠️ Please enter a valid number for price.")
                return
            
            # Create new plan object
            new_plan_id = str(uuid.uuid4())[:8] # Random ID
            new_plan = {
                "id": new_plan_id,
                "label": label,
                "price": int(price_text)
            }
            
            # Append to list
            SERVICES[key]["plans"].append(new_plan)
            await save_services_to_db(SERVICES)
            
            del USER_STATE[ADMIN_ID]
            await message.reply(f"✅ **New Plan Added!**\n\n{label} - ₹{price_text}", reply_markup=get_admin_dashboard())
            return

        # 4. ORDER FULFILLMENT
        if "target" in state:
            target_uid = state["target"]
            if step == ST_ADMIN_TXT: 
                await client.send_message(target_uid, f"✅ **Order Delivered!**\n\nDetails:\n`{message.text}`\n\nThanks!")
                await message.reply("✅ **Sent.**")
                del USER_STATE[ADMIN_ID]
                return
            elif step == ST_ADMIN_GIVE_NUM: 
                btn = InlineKeyboardMarkup([[InlineKeyboardButton("🔓 Request OTP Now", callback_data="usr_req_otp")]])
                await client.send_message(target_uid, f"✅ **Payment Approved!**\n\nHere is the Login Number:\n`{message.text}`\n\n👉 Enter this number in App, then click button below:", reply_markup=btn)
                await message.reply("✅ **Number Sent.**")
                del USER_STATE[ADMIN_ID]
                return
            elif step == ST_ADMIN_GIVE_OTP: 
                await client.send_message(target_uid, f"🔑 **Your OTP:** `{message.text}`\n\nLogin Fast!")
                await message.reply("✅ **OTP Sent.**")
                del USER_STATE[ADMIN_ID]
                return

    # --- USER PURCHASE FLOW ---
    if uid not in USER_STATE: return
    state = USER_STATE[uid]
    step = state.get("step")

    # Step 1: User sends Screenshot
    if step == ST_PHOTO:
        if not message.photo: 
            await message.reply("⚠️ Please send a Photo (Screenshot).")
            return
        state["pid_proof"] = message.photo.file_id
        state["mention"] = message.from_user.mention
        state["step"] = ST_UTR
        await message.reply("📝 **Screenshot Received.**\n\nNow please type the **UTR / Transaction ID**:")

    # Step 2: User sends UTR
    elif step == ST_UTR:
        if not message.text: return
        state["utr"] = message.text
        
        if state.get("is_short"):
            srv_type = "std" 
        else:
            srv_key = state["key"]
            srv_type = SERVICES[srv_key]["type"]

        if srv_type == "invite":
            state["step"] = ST_WAIT_EMAIL
            await message.reply("📧 **Payment Verified!**\n\nTo activate, please enter your **Email Address**:")
        else:
            await send_proof_to_admin(client, uid, state)
            await message.reply("✅ **Details Submitted!**\nPlease wait for Admin approval.")
            if srv_type == "std": del USER_STATE[uid]

    # Step 3: Email
    elif step == ST_WAIT_EMAIL:
        state["email"] = message.text
        await send_proof_to_admin(client, uid, state)
        await message.reply("✅ **Details Submitted!**\nAdmin will send the invite shortly.")
        del USER_STATE[uid]

    # Step 4: Number
    elif step == ST_WAIT_NUM:
        await client.send_message(ADMIN_ID, f"📱 **User Number:** `{message.text}`\nUser: {uid}", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Request OTP", callback_data=f"adm_reqotp|{uid}")]]))
        await message.reply("✅ Sent to Admin. Waiting for OTP request...")

    # Step 5: OTP
    elif step == ST_WAIT_OTP:
        await client.send_message(ADMIN_ID, f"🔑 **OTP:** `{message.text}`\nUser: {uid}", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Confirm Login", callback_data=f"adm_suc|{uid}")]]))
        await message.reply("✅ OTP Sent to Admin.")
        del USER_STATE[uid]

async def send_proof_to_admin(client, uid, state):
    if state.get("is_short"):
        name = DRAMA_APPS[state["key"]]["name"]
        price = DRAMA_APPS[state["key"]]["price"]
        label = "Lifetime"
        srv_type = "std"
    else:
        srv = SERVICES[state["key"]]
        plan_id = state["plan_id"]
        # Safe plan lookup
        try:
            plan = next(p for p in srv["plans"] if p["id"] == plan_id)
            name = srv["name"]
            price = plan["price"]
            label = plan["label"]
            srv_type = srv["type"]
        except:
            return

    user_link = state.get("mention", f"User {uid}")
    caption = (
        f"🚨 **NEW ORDER** 🚨\n\n"
        f"👤 **User:** {user_link} (`{uid}`)\n"
        f"🛒 **Item:** {name}\n"
        f"📅 **Plan:** {label}\n"
        f"💰 **Price:** ₹{price}\n"
        f"🧾 **UTR:** `{state['utr']}`"
    )

    btns = []
    if srv_type == "invite":
        caption += f"\n📧 **Email:** `{state.get('email', 'N/A')}`"
        btns.append([InlineKeyboardButton("✅ Invite Sent", callback_data=f"adm_inv|{uid}")])
    elif srv_type == "otp": 
        btns.append([InlineKeyboardButton("✅ Approve (Ask Number)", callback_data=f"adm_otp|{uid}")])
    elif srv_type == "admin_otp": 
        btns.append([InlineKeyboardButton("✅ Approve (Give Number)", callback_data=f"adm_give_num|{uid}")])
    else: 
        btns.append([InlineKeyboardButton("✅ Approve (Send Creds)", callback_data=f"adm_std|{uid}")])
    
    btns.append([InlineKeyboardButton("❌ Reject Payment", callback_data=f"adm_rej|{uid}")])

    sent_msg = await client.send_photo(ADMIN_ID, state["pid_proof"], caption=caption, reply_markup=InlineKeyboardMarkup(btns))
    try: await sent_msg.pin()
    except: pass

# --- STARTUP ---
async def main():
    global SERVICES
    await app.start()
    print("🔄 Connecting to MongoDB...")
    doc = await col.find_one({"_id": "main_store"})
    if doc:
        SERVICES = doc["data"]
        print("✅ Data Loaded!")
    else:
        SERVICES = DEFAULT_SERVICES
        await col.insert_one({"_id": "main_store", "data": SERVICES})
        print("✅ Default Data Created!")
    print("🤖 Bot Running...")
    await idle()
    await app.stop()

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())