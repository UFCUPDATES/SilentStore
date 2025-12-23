import asyncio
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery, InputMediaPhoto

# --- CONFIGURATION ---
API_ID = 25609334
API_HASH = "ad0ff353206ea1ebce1ab8bfca9f3f7b"
BOT_TOKEN = "8038919105:AAHvf-boHewHQlS9JJDNpztvWNSmkW2qRCk"

ADMIN_ID = 8217013403
UPI_ID = "the.luckyxrajakumar@fam"     

QR_IMAGE_URL = "https://files.catbox.moe/waawkz.jpg" 
START_IMAGE_URL = "https://files.catbox.moe/8ietvv.jpg"
USDT_ADDRESS = "TXxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" 
USD_RATE = 87 

app = Client("SilentStore", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

USER_STATE = {}
ST_PHOTO, ST_UTR, ST_WAIT_NUM, ST_WAIT_OTP, ST_ADMIN_TXT = 1, 2, 3, 4, 5

# --- DESCRIPTIONS ---
DESC_JIO_FORMAT = (
    "To activate your subscription, you will need to provide:\n\n"
    "- Your mobile number\n"
    "- The OTP (from JioFiber) sent to that number\n\n"
    "We will link your mobile number with JioFiber to activate your subscription.\n\n"
    "✔️ This activation process is 100% secure\n"
    "✔️ Trusted by Silent Store customers\n\n"
    "Select duration and pricing:"
)

SERVICES = {
    "netflix": {
        "name": "Netflix (Shared Profile)",
        "type": "std",
        "desc": "🎬 **Netflix (Shared Profile)**\n\nWe will provide you with an email and password for a shared Netflix profile.\n\nSelect duration and pricing:",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 99}]
    },
    "prime": {
        "name": "Amazon Prime (On Your Mail)",
        "type": "std",
        "desc": (
            "🎬 **Prime Video Offer Details**\n\n"
            "- 1 Month Prime Video is shared. (5 people will use the same account, one time login only)\n"
            "- 6 Months Prime Video is personal and will be activated on your own email. (You can use it on up to 5 devices)\n\n"
            "📌 **Important:**\n"
            "Make sure to follow all the rules and instructions that will be sent to you after payment.\n\n"
            "Select duration and pricing:"
        ),
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 49}, {"id": "6m", "label": "⏱️ 6 Months", "price": 99}]
    },
    "canva": {
        "name": "Canva Premium (edu)",
        "type": "std",
        "desc": (
            "To activate your subscription, please provide the email address on which you want Canva Premium.\n\n"
            "We will then send an invite to your email.\n"
            "Once you accept and join, your subscription will be activated for the specified duration.\n\n"
            "Select duration and pricing:"
        ),
        "plans": [{"id": "1m", "label": "⏱ 1 Month", "price": 25.0}, {"id": "3m", "label": "⏱ 3 Months", "price": 40.0}, {"id": "6m", "label": "⏱ 6 Months", "price": 60.0}, {"id": "12m", "label": "⏱ 12 Months", "price": 90.0}]
    },
    "sonyliv": {"name": "SonyLiv Premium", "type": "otp", "desc": DESC_JIO_FORMAT, "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 60}]},
    "hotstar_sup": {"name": "Hotstar Super Plan", "type": "otp", "desc": DESC_JIO_FORMAT, "plans": [{"id": "1m", "label": "📺 Super 1 Month", "price": 60}]},
    "hotstar_prem": {
        "name": "Hotstar Premium Plan",
        "type": "otp",
        "desc": "🎬 **Hotstar Premium Plan**\n\n• Hotstar Premium is a single device plan\n• Login via OTP\n• 4K UHD Quality\n• Mobile, TV, Laptop\n\nSelect duration and pricing:",
        "plans": [{"id": "1m", "label": "💎 1 Month", "price": 79}, {"id": "3m", "label": "💎 3 Months", "price": 199}]
    },
    "hoichoi": {"name": "Hoichoi Premium Plan", "type": "otp", "desc": DESC_JIO_FORMAT, "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 40}]},
    "zee5": {"name": "Zee5 Premium Plan", "type": "otp", "desc": DESC_JIO_FORMAT, "plans": [{"id": "1y", "label": "⏱️ 1 Year", "price": 199}]},
    "yt_prem": {
        "name": "YouTube Premium",
        "type": "std",
        "desc": "You'll receive a YouTube Premium Family Invite directly on your email.\n\n⚠️ 12-month family restriction applies.\n\nSelect duration and pricing:",
        "plans": [{"id": "inv", "label": "📩 Family Invite 1M", "price": 29}, {"id": "fam", "label": "👨‍👩‍👧 Family Acc 1M", "price": 59}, {"id": "ind", "label": "👤 Individual 1M", "price": 59}]
    },
    "gemini": {
        "name": "Gemini AI",
        "type": "std",
        "desc": "You'll receive a Google One Family Invite directly on your email.\n\nSelect duration and pricing:",
        "plans": [{"id": "2tb_1m", "label": "☁️ 2TB + AI (1M)", "price": 35}, {"id": "ultra_1m", "label": "⚡ Ultra 1 Month", "price": 999}]
    },
    "chatgpt": {
        "name": "ChatGPT Subscriptions",
        "type": "std",
        "desc": "🤖 **ChatGPT Subscriptions – Details**\n\n**ChatGPT Plus** • Own email\n**ChatGPT Go** • Basic access\n\nSelect duration and pricing:",
        "plans": [{"id": "plus", "label": "➕ Plus (1 Month)", "price": 299}, {"id": "go", "label": "🚀 Go (1 Year)", "price": 249}]
    },
    "spotify": {
        "name": "Spotify Premium",
        "type": "std",
        "currency": "$",
        "desc": "📱 **Spotify Premium Plans**\n🎵 Ad-Free • Offline\n\nSelect duration:",
        "plans": [{"id": "lite", "label": "✔️ Lite", "price": 2.5}, {"id": "std", "label": "✔️ Standard", "price": 4}, {"id": "plat", "label": "✔️ Platinum", "price": 6}]
    },
    "quicktv": {"name": "Quick TV", "type": "std", "desc": "📺 Short Drama App", "plans": [{"id": "sub", "label": "Subscription", "price": 29}]},
    "kukutv": {"name": "Kuku TV", "type": "std", "desc": "📺 Short Drama App", "plans": [{"id": "sub", "label": "Subscription", "price": 29}]},
    "dash": {"name": "Dash Reels", "type": "std", "desc": "📺 Short Drama App", "plans": [{"id": "sub", "label": "Subscription", "price": 29}]}
}

# --- KEYBOARDS ---
def get_start_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🛒 Premium Store", callback_data="open_shop")],
        [InlineKeyboardButton("📋 Terms of Service", callback_data="terms")],
        [InlineKeyboardButton("📞 Contact", url=f"tg://user?id={ADMIN_ID}"), InlineKeyboardButton("🆘 Help", callback_data="help")]
    ])

def get_services_keyboard(category="main"):
    buttons = []
    drama_keys = ["quicktv", "kukutv", "dash"]
    grid = []
    if category == "main":
        grid.append([InlineKeyboardButton("🎬 Short Drama Apps 📂", callback_data="open_drama")])
        for key, data in SERVICES.items():
            if key not in drama_keys: buttons.append(InlineKeyboardButton(data["name"], callback_data=f"srv|{key}"))
    elif category == "drama":
        for key in drama_keys: buttons.append(InlineKeyboardButton(SERVICES[key]["name"], callback_data=f"srv|{key}"))
    
    rows = [buttons[i:i+2] for i in range(0, len(buttons), 2)]
    grid.extend(rows)
    grid.append([InlineKeyboardButton("🔙 Back", callback_data="main_menu" if category=="main" else "open_shop")])
    return InlineKeyboardMarkup(grid)

# --- HANDLERS ---
@app.on_message(filters.command("start"))
async def start(c, m):
    await m.reply_photo(START_IMAGE_URL, caption=f"Hey {m.from_user.first_name}!\nWelcome to **Silent Store**.", reply_markup=get_start_keyboard())

@app.on_callback_query()
async def cb_handler(c, cb: CallbackQuery):
    d = cb.data
    uid = cb.from_user.id

    if d == "main_menu":
        await cb.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption="Welcome to **Silent Store**."), reply_markup=get_start_keyboard())
    elif d == "open_shop":
        await cb.message.edit_caption("🛒 **Premium Store**", reply_markup=get_services_keyboard("main"))
    elif d == "open_drama":
        await cb.message.edit_caption("🎬 **Short Drama Apps**", reply_markup=get_services_keyboard("drama"))
    elif d == "terms":
        text = "📋 **POLICIES**\n\n• **Refund:** If not delivered in 48hrs.\n• **No Refund:** After delivery.\n\n@SilentStoreSupportBot"
        await cb.message.edit_caption(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="main_menu")]]))
    elif d.startswith("srv|"):
        key = d.split("|")[1]
        srv = SERVICES[key]
        is_usd = srv.get("currency") == "$"
        btns = [[InlineKeyboardButton(f"{p['label']} - {'$' if is_usd else '₹'}{p['price']}", callback_data=f"meth|{key}|{p['id']}")] for p in srv["plans"]]
        btns.append([InlineKeyboardButton("🔙 Back", callback_data="open_drama" if key in ["quicktv","kukutv","dash"] else "open_shop")])
        await cb.message.edit_caption(srv["desc"], reply_markup=InlineKeyboardMarkup(btns))
    elif d.startswith("meth|"):
        _, key, pid = d.split("|")
        p = next(x for x in SERVICES[key]["plans"] if x["id"] == pid)
        await cb.message.edit_caption(f"**Item:** {SERVICES[key]['name']}\n**Price:** ₹{p['price']}\n\nSelect Method:", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("UPI (INR)", callback_data=f"pay|{key}|{pid}|UPI")],[InlineKeyboardButton("USDT", callback_data=f"pay|{key}|{pid}|USDT")]]))
    elif d.startswith("pay|"):
        _, key, pid, mtd = d.split("|")
        text = f"Pay to `{UPI_ID if mtd=='UPI' else USDT_ADDRESS}` and send screenshot."
        await cb.message.edit_media(InputMediaPhoto(QR_IMAGE_URL if mtd=='UPI' else START_IMAGE_URL, caption=text), 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("📤 Submit Proof", callback_data=f"proof|{key}|{pid}")]]))
    elif d.startswith("proof|"):
        USER_STATE[uid] = {"step": ST_PHOTO, "key": d.split("|")[1], "pid": d.split("|")[2]}
        await cb.message.reply_text("Please send the **Payment Screenshot**.")
    
    # ADMIN FLOW
    elif d.startswith("appr_std|"):
        USER_STATE[ADMIN_ID] = {"step": ST_ADMIN_TXT, "target": int(d.split("|")[1])}
        await cb.message.reply_text("Enter ID/Pass to send to user:")
    elif d.startswith("appr_otp|"):
        t_uid = int(d.split("|")[1])
        USER_STATE[t_uid] = {"step": ST_WAIT_NUM}
        await c.send_message(t_uid, "✅ Payment Approved! Send your **Mobile Number**:")
    elif d.startswith("req_otp|"):
        t_uid = int(d.split("|")[1])
        USER_STATE[t_uid] = {"step": ST_WAIT_OTP}
        await c.send_message(t_uid, "🔑 Admin requested **OTP**. Please send it:")
    elif d.startswith("conf_suc|"):
        await c.send_message(int(d.split("|")[1]), "🎉 **Order Successful!** Enjoy.")

@app.on_message(filters.photo | filters.text)
async def msgs(c, m):
    uid = m.from_user.id
    if uid == ADMIN_ID and USER_STATE.get(uid, {}).get("step") == ST_ADMIN_TXT:
        await c.send_message(USER_STATE[uid]["target"], f"✅ **Order Delivered:**\n`{m.text}`")
        del USER_STATE[uid]
        return
    
    if uid not in USER_STATE: return
    st = USER_STATE[uid]
    
    if st["step"] == ST_PHOTO and m.photo:
        st["file"] = m.photo.file_id
        st["step"] = ST_UTR
        await m.reply("Send **UTR Number**:")
    elif st["step"] == ST_UTR and m.text:
        srv = SERVICES[st["key"]]
        btn = f"appr_{srv['type']}|{uid}"
        await c.send_photo(ADMIN_ID, st["file"], caption=f"New Order: {srv['name']}\nUTR: `{m.text}`", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Approve", callback_data=btn)]]))
        await m.reply("Proof sent! Wait for approval.")
        if srv["type"] == "std": del USER_STATE[uid]
    elif st["step"] == ST_WAIT_NUM:
        await c.send_message(ADMIN_ID, f"Number from {uid}: `{m.text}`", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Request OTP", callback_data=f"req_otp|{uid}")]]))
        await m.reply("Number sent to admin.")
    elif st["step"] == ST_WAIT_OTP:
        await c.send_message(ADMIN_ID, f"OTP from {uid}: `{m.text}`", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Confirm Success", callback_data=f"conf_suc|{uid}")]]))
        await m.reply("OTP sent. Verifying...")
        del USER_STATE[uid]

app.run()