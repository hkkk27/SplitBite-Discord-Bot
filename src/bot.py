import os
import discord
from discord.ext import commands
import random
import asyncio
from dotenv import load_dotenv

load_dotenv()  # Load DISCORD_TOKEN from .env file

# ---- Discord Bot Code ----

intents = discord.Intents.default()
intents.messages = True
intents.guilds = True
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

class OrderSession:
    def __init__(self, fastfood):
        self.fastfood = fastfood
        self.members = []
        self.orders = {}
        self.channel = None
        self.orderer = None
        self.total = 0

active_sessions = {}

def get_session_by_channel(ctx):
    guild = ctx.guild
    if guild.id in active_sessions:
        for session in active_sessions[guild.id].values():
            if session.channel and session.channel.id == ctx.channel.id:
                return session
    return None

def normalize_outlet(outlet: str) -> str:
    return outlet.lower().strip().replace(" ", "")

@bot.event
async def on_ready():
    print(f'✅ Logged in as {bot.user}')

@bot.command(name='startorder')
async def start_order(ctx, *, fastfood: str):
    guild = ctx.guild
    creator = ctx.author
    outlet = normalize_outlet(fastfood)

    if guild.id in active_sessions and outlet in active_sessions[guild.id]:
        session = active_sessions[guild.id][outlet]
        if session.channel is not None:
            await ctx.send(
                f"A group order for **{outlet}** already exists in {session.channel.mention}! Use `!joinorder {fastfood}` to join."
            )
            return

    overwrites = {
        guild.default_role: discord.PermissionOverwrite(read_messages=False),
        creator: discord.PermissionOverwrite(read_messages=True)
    }

    channel = await guild.create_text_channel(name=f"group-order-{outlet}", overwrites=overwrites)

    session = OrderSession(outlet)
    session.members.append(creator)
    session.channel = channel

    if guild.id not in active_sessions:
        active_sessions[guild.id] = {}
    active_sessions[guild.id][outlet] = session

    await ctx.send(f"✅ Created order channel {channel.mention} for **{fastfood}**! Others can join with `!joinorder {fastfood}`")
    await channel.send(
        f"🍽️ **Welcome to the {fastfood} group order!**\n"
        f"👤 {creator.mention} started this group.\n"
        f"➡️ Others join using `!joinorder {fastfood}`\n"
        f"⏳ Once 4 people join, ordering begins!"
    )

@bot.command(name='joinorder')
async def join_order(ctx, *, fastfood: str):
    guild = ctx.guild
    user = ctx.author
    outlet = normalize_outlet(fastfood)

    if guild.id not in active_sessions or outlet not in active_sessions[guild.id]:
        await ctx.send("⚠️ No active order session for that outlet!")
        return

    session = active_sessions[guild.id][outlet]

    if user in session.members:
        await ctx.send("You are already in this group!")
        return

    if len(session.members) >= 4:
        await ctx.send("❌ This group is full! Create your own using `!startorder <outlet>`")
        return

    await session.channel.set_permissions(user, read_messages=True)
    session.members.append(user)

    await ctx.send(f"✅ {user.mention} joined **{fastfood}**! Check {session.channel.mention}")

    if len(session.members) == 4:
        await session.channel.send(
            "🎉 **Group of 4 complete!**\n"
            "Now submit your orders using:\n"
            "`!order <items> $<amount>`\n"
            "Example: `!order Burger & Fries $150`"
        )

@bot.command(name='order')
async def submit_order(ctx, *, order_details: str):
    user = ctx.author
    session = get_session_by_channel(ctx)

    if session is None:
        await ctx.send("⚠️ This channel has no active order session!")
        return

    try:
        amount_str = order_details.split('$')[-1].strip()
        amount = float(amount_str)

        session.orders[user] = {
            'items': order_details.split('$')[0].strip(),
            'amount': amount
        }
        session.total += amount

        await ctx.send(f"✅ Order received from {user.mention}")

        if len(session.orders) == len(session.members):
            await select_orderer(session, ctx.channel)

    except Exception:
        await ctx.send("❌ Invalid format!\nUse: `!order Burger $120`")

async def select_orderer(session, channel):
    session.orderer = random.choice(session.members)

    summary = "\n".join(
        f"🍴 {member.mention}: {data['items']} — ₹{data['amount']}"
        for member, data in session.orders.items()
    )

    per_person = session.total / len(session.members)

    await channel.send(
        f"🧾 **Order Summary:**\n{summary}\n\n"
        f"💵 **Total:** ₹{session.total:.2f}\n"
        f"👤 **Orderer Selected:** {session.orderer.mention}\n"
        f"Each pays: ₹{per_person:.2f}\n\n"
        f"{session.orderer.mention}, confirm using `!confirmorder`"
    )

@bot.command(name='confirmorder')
async def confirm_order(ctx):
    session = get_session_by_channel(ctx)

    if session is None:
        await ctx.send("⚠️ Not in an order session channel!")
        return

    if ctx.author != session.orderer:
        await ctx.send("❌ Only the selected orderer can confirm!")
        return

    per_person = session.total / len(session.members)

    await ctx.send(
        f"💳 **Payment Instructions:**\n"
        f"Send ₹{per_person:.2f} to {session.orderer.mention}\n"
        f"After receiving payments, use `!paymentreceived`"
    )

@bot.command(name='paymentreceived')
async def payment_received(ctx):
    session = get_session_by_channel(ctx)
    if session is None:
        await ctx.send("⚠️ No active session detected!")
        return

    if ctx.author != session.orderer:
        await ctx.send("❌ Only the orderer can finalize!")
        return

    await ctx.send("✅ **Order Completed!**\nChannel will close in 60 seconds.")

    await asyncio.sleep(60)
    await ctx.channel.delete()

bot.run(os.getenv('DISCORD_TOKEN'))
