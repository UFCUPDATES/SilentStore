import random
import string
import asyncio
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery, InputMediaPhoto

# --- CONFIGURATION (Apni details bharein) ---
API_ID = 25609334
API_HASH = "ad0ff353206ea1ebce1ab8bfca9f3f7b"
BOT_TOKEN = "8038919105:AAHvf-boHewHQlS9JJDNpztvWNSmkW2qRCk"

ADMIN_ID = 8217013403
# QR Code Image 
QR_IMAGE_URL = "https://files.catbox.moe/waawkz.jpg"
# Start Banner Image
START_IMAGE_URL = "https://files.catbox.moe/waawkz.jpg"

app = Client("SilentStore", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# --- DATABASE (Simulated) ---
USER_DATA = {} 

# --- TEXT TEMPLATES ---
DESC_OTP = (
    "To activate your subscription, you will need to provide:\n\n"
    "- Your mobile number\n"
    "- The OTP (from JioFiber) sent to that number\n\n"
    "We will link your mobile number with JioFiber to activate your subscription.\n\n"
    "✅ This activation process is 100% secure\n"
    "✅ Trusted by Silent Store customers"
)

DESC_EMAIL_ACT = (
    "We will activate the subscription on your email for the specified duration.\n\n"
    "Requirements: Email and Password of your account"
)

DESC_INVITE = (
    "You'll receive a Google One Family Invite directly on your email.\n\n"
    "⚠️ **Please Note:**\n"
    "- An email can join or switch Google Families only twice within a 12-month period.\n"
    "- If you've already reached this limit, you won't be able to join the family plan.\n"
    "- We are not responsible if you're unable to join due to Google's restrictions."
)

DESC_CREDENTIALS = (
    "We will provide you with an email and password for the account.\n\n"
    "You can use this access for the specified duration of your subscription."
)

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
        "desc": "To activate your subscription, please provide the email address on which you want Canva Premium.\n\nWe will then send an invite to your email.",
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
        "desc": "You'll receive a 1-month YouTube Premium Family Invite directly on your email.\n\n⚠️ **Please Note:**\n- An email can join family only twice a year.",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 25}]
    },
    "sonyliv": {
        "name": "SonyLiv Premium",
        "desc": DESC_OTP,
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 40}]
    },
    "prime": {
        "name": "Prime Video",
        "desc": "🚀 **Prime Video Offer Details**\n\n- 1 Month Prime Video is shared. (5 people will use the same account).\n- 6 Months Prime Video is personal and will be activated on your own email.",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 25}, {"id": "6m", "label": "⏱️ 6 Months", "price": 175}]
    },
    "crunchy": {
        "name": "Crunchyroll Mega Fan",
        "desc": DESC_CREDENTIALS,
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 40}]
    },
    "yt_prime": {
        "name": "YouTube + Prime Video",
        "desc": "You'll receive a 1-month YouTube Premium invite + One-time login email for Prime Video.",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 45}]
    },
    "family": {
        "name": "Family Plans",
        "desc": "Select duration and pricing:",
        "plans": [{"id": "yt_fam", "label": "📺 YouTube Family 1M", "price": 75}, {"id": "prime_fam", "label": "📦 Prime Video 1M", "price": 75}]
    },
    "amz_shop": {
        "name": "Amazon Prime (Shopping)",
        "desc": DESC_EMAIL_ACT,
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 70}]
    },
    "octo": {
        "name": "Octohide VPN",
        "desc": DESC_EMAIL_ACT.replace("subscription", "VPN subscription"),
        "plans": [{"id": "3m", "label": "⏱️ 3 Months", "price": 60}]
    },
    "adobe": {
        "name": "Adobe Creative Cloud",
        "desc": DESC_EMAIL_ACT,
        "plans": [{"id": "4m", "label": "⏱️ 4 Months", "price": 200}]
    },
    "duo": {
        "name": "Super Duolingo",
        "desc": "Select duration and pricing:",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 40}]
    },
    "lovable": {
        "name": "Lovable AI Pro",
        "desc": "Select duration and pricing:",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 50}]
    },
    "cosine": {
        "name": "Cosine Professional",
        "desc": "We will activate the subscription on your email.\n\nRequirements: Stripe Checkout link after choosing the Plan",
        "plans": [{"id": "1m", "label": "⏱️ 1 Month", "price": 50}]
    }
}

# --- HELPER FUNCTIONS ---

def get_order_id():
    return "SS" + "".join(random.choices(string.digits, k=14))

def get_start_keyboard():
    # UPDATED MENU: "Premium Store" added, "Telegram Accounts" removed
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🛒 Premium Store", callback_data="open_shop")],
        [InlineKeyboardButton("🌎 My Silent Coins", callback_data="my_coins"), InlineKeyboardButton("🔗 Referral Link", callback_data="referral")],
        [InlineKeyboardButton("📋 Terms of Service", callback_data="terms")],
        [InlineKeyboardButton("📞 Contact ↗", url="https://t.me/YourAdminID"), InlineKeyboardButton("🆘 Help", callback_data="help")]
    ])

def get_services_keyboard():
    buttons = []
    for key, data in SERVICES.items():
        buttons.append(InlineKeyboardButton(data["name"], callback_data=f"srv|{key}"))
    
    grid = []
    for i in range(0, len(buttons), 2):
        grid.append(buttons[i:i+2])
    
    grid.append([InlineKeyboardButton("🔙 Back to Main Menu", callback_data="main_menu")])
    return InlineKeyboardMarkup(grid)

# --- BOT COMMANDS ---

@app.on_message(filters.command("start"))
async def start_command(client, message):
    user_name = message.from_user.first_name
    
    # NAME CHANGED TO SILENT STORE
    text = (
        f"Hey, {user_name}\n\n"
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

@app.on_callback_query()
async def callbacks(client, callback: CallbackQuery):
    data = callback.data
    uid = callback.from_user.id
    
    # 1. MAIN MENU
    if data == "main_menu":
        text = f"Hey, {callback.from_user.first_name}\n\n🌟 **Welcome to Silent Store Payment Bot!**\n🌟\n💳 **Securely make payments using UPI!**\n\n👇 **Choose an option below:**"
        try: await callback.message.edit_media(InputMediaPhoto(START_IMAGE_URL, caption=text), reply_markup=get_start_keyboard())
        except: 
            await callback.message.delete()
            await client.send_photo(uid, START_IMAGE_URL, caption=text, reply_markup=get_start_keyboard())

    # 2. OPEN SHOP
    elif data == "open_shop":
        text = "🛒 **Select a Service**\n\nChoose the streaming service you want to purchase:"
        try: await callback.message.edit_caption(text, reply_markup=get_services_keyboard())
        except: 
            await callback.message.delete()
            await client.send_photo(uid, START_IMAGE_URL, caption=text, reply_markup=get_services_keyboard())

    # 3. SERVICE SELECTED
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
            btns.append([InlineKeyboardButton(f"{plan['label']} - ₹{plan['price']}", callback_data=f"buy|{key}|{plan['id']}")])
        
        btns.append([InlineKeyboardButton("🔙 Back to Services", callback_data="open_shop")])
        
        try: await callback.message.edit_caption(text, reply_markup=InlineKeyboardMarkup(btns))
        except: pass

    # 4. BUY PLAN
    elif data.startswith("buy|"):
        _, key, plan_id = data.split("|")
        service = SERVICES[key]
        plan = next(p for p in service["plans"] if p["id"] == plan_id)
        
        order_id = get_order_id()
        
        text = (
            f"💳 **Place Your Order**\n\n"
            f"**Service:** {service['name']}\n"
            f"**Duration:** {plan['label'].replace('⏱️ ', '')}\n"
            f"**Amount:** ₹{plan['price']}\n"
            f"**Order ID:** `{order_id}`\n\n"
            f"⏰ **Pay within 10 minutes to place your order**\n\n"
            f"Scan the QR code to make payment"
        )
        
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Check Payment", callback_data=f"chk|{order_id}")]
        ])
        
        try: await callback.message.edit_media(InputMediaPhoto(QR_IMAGE_URL, caption=text), reply_markup=btns)
        except: 
            await callback.message.delete()
            await client.send_photo(uid, QR_IMAGE_URL, caption=text, reply_markup=btns)

    # 5. CHECK PAYMENT
    elif data.startswith("chk|"):
        await callback.answer("Checking payment...", show_alert=False)
        await asyncio.sleep(1)
        
        text = "📸 **Payment Verification**\n\nPlease upload the payment **Screenshot** or enter the **UTR Number**."
        btns = InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Cancel", callback_data="main_menu")]])
        
        try: await callback.message.edit_caption(text, reply_markup=btns)
        except: pass

    # 6. MY SILENT COINS
    elif data == "my_coins":
        text = (
            "💰 **My Silent Coins**\n\n"
            "**Current Balance:** 0.0 Silent Coins\n\n"
            "📉 **Recent Transactions:**\n"
            "No transactions yet\n\n"
            "💡 **Earn More Coins:**\n"
            "- Refer friends using your referral link\n"
            "- Earn 10.0% for each purchase they make\n"
            "- Use coins to pay for services\n\n"
            "🌍 **1 Silent Coin = ₹1**"
        )
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("📉 Transaction History", callback_data="hist")],
            [InlineKeyboardButton("🔗 Earn More Coins", callback_data="referral")],
            [InlineKeyboardButton("🏠 Back to Main Menu", callback_data="main_menu")]
        ])
        try: await callback.message.edit_caption(text, reply_markup=btns)
        except: pass

    # 7. REFERRAL LINK
    elif data == "referral":
        ref_link = f"https://t.me/{app.me.username}?start={uid}"
        text = (
            "🔗 **Your Referral Link**\n\n"
            "Share this link with friends and earn **10.0% Silent Coins** for every purchase they make!\n\n"
            "**Your Link:**\n"
            f"`{ref_link}`\n\n"
            "📊 **Your Stats:**\n"
            "💰 Silent Coins: 0.0\n"
            "👥 Total Referrals: 0\n"
            "💸 Total Coins Earned: 0.0\n\n"
            "💡 **How it works:**\n"
            "- Share your referral link\n"
            "- When a NEW user joins using your link\n"
            "- They should purchase any service\n"
            "- You earn 10.0% of purchase amount in Coins!\n"
            "- You can use these coins to get discounts on your own purchases"
        )
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("🚀 Share Referral Link", url=f"https://t.me/share/url?url={ref_link}")],
            [InlineKeyboardButton("🏠 Back to Main Menu", callback_data="main_menu")]
        ])
        try: await callback.message.edit_caption(text, reply_markup=btns)
        except: pass

    # 8. TERMS
    elif data == "terms":
        text = (
            "📋 **SILENT STORE POLICIES**\n\n"
            "🔄 **REFUND POLICY**\n"
            "**Full Refund:** If your order is not fulfilled within 48 hours of payment, you are eligible for a full refund.\n\n"
            "**No Refunds After Fulfillment:** Once the service has been fulfilled or delivered, no refunds will be provided under any circumstances.\n\n"
            "Support & Queries: @YourAdminID"
        )
        btns = InlineKeyboardMarkup([[InlineKeyboardButton("🏠 Back to Main Menu", callback_data="main_menu")]])
        try: await callback.message.edit_caption(text, reply_markup=btns)
        except: pass

    # 9. HELP
    elif data == "help":
        text = (
            "🆘 **Help Section**\n\n"
            "1. Click 'Premium Store' to initiate payment\n"
            "2. Select a Service and Plan\n"
            "3. Scan the QR code with your UPI app\n"
            "4. After payment, click Check Payment\n"
            "5. Send screenshot/UTR for verification\n\n"
            "Need help? Contact Admin"
        )
        btns = InlineKeyboardMarkup([
            [InlineKeyboardButton("📞 Contact ↗", url="https://t.me/YourAdminID"), InlineKeyboardButton("🔙 Back", callback_data="main_menu")]
        ])
        try: await callback.message.edit_caption(text, reply_markup=btns)
        except: pass

print("Bot deployed...")
app.run()