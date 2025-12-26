import discord
from discord.ext import commands, tasks
import asyncio

class AutoLeaveVoice(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.check_voice_empty.start()

    @tasks.loop(minutes=1)
    async def check_voice_empty(self):
        """每分鐘檢查 Bot 所在語音頻道是否沒人，如果沒人 5 分鐘就自動離開"""
        for vc in self.bot.voice_clients:
            human_members = [m for m in vc.channel.members if not m.bot]
            if len(human_members) == 0:
                if not hasattr(vc, "empty_since"):
                    vc.empty_since = asyncio.get_event_loop().time()
                else:
                    elapsed = asyncio.get_event_loop().time() - vc.empty_since
                    if elapsed >= 300:  
                        await vc.disconnect()
                        print(f"Bot 自動離開語音頻道 {vc.channel.name}")
            else:
                if hasattr(vc, "empty_since"):
                    del vc.empty_since

    @check_voice_empty.before_loop
    async def before_check(self):
        await self.bot.wait_until_ready()

async def setup(bot):
    await bot.add_cog(AutoLeaveVoice(bot))
