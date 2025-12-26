import discord
from discord.ext import commands

NOTIFY_CHANNEL_ID = 1423493927926763701  # 替換為你要通知的文字頻道 ID

class VoiceEvents(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after):
        # 忽略機器人
        if member.bot:
            return

        channel = self.bot.get_channel(NOTIFY_CHANNEL_ID)
        if not channel:
            return

        if before.channel is None and after.channel is not None:
            # 加入語音頻道
            await channel.send(f"🔊 {member.display_name} 加入語音頻道：{after.channel.name}")
        elif before.channel is not None and after.channel is None:
            # 離開語音頻道
            await channel.send(f"🔇 {member.display_name} 離開語音頻道：{before.channel.name}")
        elif before.channel != after.channel:
            # 切換語音頻道
            await channel.send(f"🔁 {member.display_name} 從 {before.channel.name} 切換到 {after.channel.name}")

async def setup(bot):
    await bot.add_cog(VoiceEvents(bot))
