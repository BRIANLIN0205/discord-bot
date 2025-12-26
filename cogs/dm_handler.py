import discord
from discord.ext import commands

class DMHandler(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # 私訊監聽器
    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        if not isinstance(message.channel, discord.DMChannel):
            return 
        if message.author.bot:
            return 

        print(f"私訊來自 {message.author.name}：{message.content}")
        response = await self.call_ai_dm_response(message.content, message.author)
        if response:
            await message.channel.send(response)

    async def call_ai_dm_response(self, content: str, author: discord.User) -> str:
        print(f"收到私訊：{author.name} 說 {content}")
        return f"回覆：你說了「{content}」"

async def setup(bot):
    await bot.add_cog(DMHandler(bot))
