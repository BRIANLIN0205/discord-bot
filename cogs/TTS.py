import discord
from discord.ext import commands
from gtts import gTTS
import os

TTS_CHANNEL_ID = 1423669926127993016  # 指定文字頻道 ID
FFMPEG_OPTIONS = {
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
    'options': '-vn'
}

class TTSBot(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # 文字轉語音播放，會加上說話者前綴
    @commands.command()
    async def say(self, ctx, *, text: str):
        vc = ctx.voice_client
        if not vc:
            await ctx.send("⚠️ 我不在語音頻道，請先使用 !join")
            return
        # 加上前綴
        tts_text = f"{ctx.author.display_name} 說：{text}"
        tts = gTTS(text=tts_text, lang="zh-tw")
        filename = "tts1.mp3"
        tts.save(filename)
        vc.stop()
        ctx.voice_client.play(discord.FFmpegPCMAudio(filename), after=lambda e: print("播放完成", e))
        await ctx.send(f"🔊{tts_text}")

    # 自動監聽指定文字頻道，直接播 TTS


# Cog 設定
async def setup(bot):
    await bot.add_cog(TTSBot(bot))
