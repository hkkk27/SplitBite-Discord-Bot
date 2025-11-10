# 🍽️ SplitBite – Discord Group Food Order Bot

**SplitBite** is a Discord bot created under _Digital Literacy – QIJK Group 17_ that helps students and groups **save money by placing food orders together and splitting the bill fairly**.  
The bot automates the process of forming order groups, collecting individual orders, calculating the amount each member pays, and finalizing payments.

---

## 🚀 Why SplitBite?

Ordering food individually is expensive due to high delivery charges and minimum order requirements.  
**SplitBite solves this by allowing users to:**

✅ Create or join group orders  
✅ Order together and split cost automatically  
✅ Reduce delivery charges & save money  
✅ Experience a transparent and automated bill-splitting process  

> ❗ The bot is currently run locally since hosting 24/7 requires a paid cloud service.  
Users must run the bot from their own system to activate it.

---

## 📂 Project Structure

```

SplitBite-Discord-Bot
│
├── src
│   ├── bot.py                 # Main bot code
│   ├── keep_alive.py          # Optional (Used only for Replit hosting)
│
├── docs
│   ├── User-Instructions.docx             # How to run the bot locally
│   ├── Bot-Functionality-Guide.docx       # Bot features & usage guide
│
├── .gitignore                 # Prevents token & unwanted files from uploading
├── README.md                  # Project documentation
├── requirements.txt           # Dependencies
└── example.env                # Template for environment variables

````

---

## 🛠️ Setup & Installation (Run Locally)

### 1️⃣ **Install Requirements**

Open terminal in project folder and run:

```bash
pip install -r requirements.txt
````

### 2️⃣ **Add Your Discord Token**

Rename `example.env` → `.env`
Open it and add your Discord bot token:

```
DISCORD_TOKEN=YOUR_BOT_TOKEN_HERE
```

### 3️⃣ **Run the Bot**

```bash
python src/bot.py
```

If the bot connects successfully, you will see:

```
Logged in as SplitBiteBot
Bot is now online!
```

---

## 🤖 Bot Commands & Usage

### ➤ **1. Create a Group Order**

```
!startorder <outlet>
```

**Example:**
`!startorder Belgian Waffles`

Creates a **private channel** for that outlet and registers the creator as the first member.

---

### ➤ **2. Join an Existing Group Order**

```
!joinorder <outlet>
```

**Example:**
`!joinorder Belgian Waffles`

Adds you to that outlet’s private group order channel.
⚠️ A maximum of **4 members** can join a group.

---

### ➤ **3. Place Your Individual Order**

Inside the order channel, use:

```
!order [items] $[amount]
```

**Example:**
`!order 2 Cheeseburgers $250`

The bot records everyone’s orders and automatically totals the bill.

---

### ➤ **4. Confirm Order & Payment**

Once all 4 members submit orders:

* The bot **randomly selects 1 person** as the **Orderer**
* They confirm the group order:

```
!confirmorder
```

Once payment is collected:

```
!paymentreceived
```

The bot finalizes the order and **auto-closes the channel in 60 seconds**.

---

## 📌 Key Notes

| Feature                        | Detail |
| ------------------------------ | ------ |
| Max Members per Order          | 4      |
| One order per outlet at a time | ✅      |
| Private channels per group     | ✅      |
| Auto bill splitting            | ✅      |

---

## 🧭 Future Enhancements

We aim to upgrade SplitBite beyond Discord:

| Planned Feature                    | Status             |
| ---------------------------------- | ------------------ |
| Website-based ordering with UI     | 🟨 Coming Soon     |
| Automated Payments to a wallet/bot | 🔄 In Roadmap      |
| Bot places food order directly     | 🔄 Planned         |
| 24/7 Cloud Hosting                 | ❌ Requires Funding |

---

