from discord.ext import commands
import  random
class Roll(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    @commands.command()
    async def roll(self, ctx, dice: str = "1d6"):

        rolls, limit = map(int, dice.lower().split('d'))
        result = ", ".join(str(random.randint(1, limit)) for _ in range(rolls))
        await ctx.send(f"🎲 {ctx.author.mention} 擲出了：{result}")

async def setup(bot):
    await bot.add_cog(Roll(bot))
