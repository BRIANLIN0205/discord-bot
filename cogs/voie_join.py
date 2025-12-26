import discord
from discord.ext import commands
# 指令讓 Bot 加入語音頻道
class voice_join(commands.Cog):
    @commands.command()
    async def join(self, ctx):
        if not ctx.author.voice:
            await ctx.send("⚠️ 你必須先在語音頻道內！")
            return
        channel = ctx.author.voice.channel
        try:
            await channel.connect()
            await ctx.send(f"✅ 已加入語音頻道：{channel.name}")
        except Exception as e:
            await ctx.send(f"❌ 無法加入語音頻道：{e}")

    # 指令讓 Bot 離開語音頻道
    @commands.command()
    async def leave(self, ctx):
        vc = ctx.voice_client
        if vc:
            await vc.disconnect()
            await ctx.send("👋 已離開語音頻道")
        else:
            await ctx.send("⚠️ 我不在語音頻道！")
async def setup(bot):
    await bot.add_cog(voice_join(bot))
