from discord.ext import commands

class Loader(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # 載入模組
    @commands.command()
    @commands.is_owner()  # 限 bot 擁有者使用
    async def load(self, ctx, extension):
        try:
            await self.bot.load_extension(f"cogs.{extension}")
            await ctx.send(f"✅ 成功載入：{extension}")
        except Exception as e:
            await ctx.send(f"❌ 載入失敗：{e}")

    # 卸載模組
    @commands.command()
    @commands.is_owner()
    async def unload(self, ctx, extension):
        try:
            await self.bot.unload_extension(f"cogs.{extension}")
            await ctx.send(f"✅ 成功卸載：{extension}")
        except Exception as e:
            await ctx.send(f"❌ 卸載失敗：{e}")

    # 重新載入模組
    @commands.command()
    @commands.is_owner()
    async def reload(self, ctx, extension):
        try:
            await self.bot.reload_extension(f"cogs.{extension}")
            await ctx.send(f"🔄 成功重新載入：{extension}")
        except Exception as e:
            await ctx.send(f"❌ 重新載入失敗：{e}")

# ✅ 正確的 async setup 函式
async def setup(bot):
    await bot.add_cog(Loader(bot))
