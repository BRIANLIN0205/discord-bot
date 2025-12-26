import discord
from discord.ext import commands
import asyncio
import yt_dlp
from discord import FFmpegPCMAudio
import re
FFMPEG_OPTIONS = {
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
    'options': '-vn'
}

YTDL_OPTIONS = {
    'format': 'bestaudio/best',
    'noplaylist': True
}

class Music(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.queue = {}      
        self.current = {}    

    async def ensure_voice(self, ctx):
        if ctx.author.voice is None:
            await ctx.send("⚠️ 你必須在語音頻道中")
            return None
        if ctx.voice_client is None:
            return await ctx.author.voice.channel.connect()
        if ctx.voice_client.channel != ctx.author.voice.channel:
            await ctx.voice_client.move_to(ctx.author.voice.channel)
        return ctx.voice_client
    """
    @commands.command()
    async def join(self, ctx):
        vc = await self.ensure_voice(ctx)
        if vc:
            await ctx.send(f"✅ 已加入語音頻道：{vc.channel.name}")

    @commands.command()
    async def leave(self, ctx):
        if ctx.voice_client:
            await ctx.voice_client.disconnect()
            await ctx.send("👋 已離開語音頻道")
            self.queue.pop(ctx.guild.id, None)
            self.current.pop(ctx.guild.id, None)
    """
    @commands.command()
    async def play(self, ctx, *, url):
        if not re.match(r"(https?://)?(www\.)?(youtube\.com|youtu\.be)/", url):
            await ctx.send("⚠️ 目前只支援 YouTube 連結")
            return
        vc = await self.ensure_voice(ctx)
        if not vc:
                return

        guild_id = ctx.guild.id
        if guild_id not in self.queue:
            self.queue[guild_id] = []
        self.queue[guild_id].append(url)
        await ctx.send(f"🎵 已加入隊列: {url}")

        if not vc.is_playing():
            await self.start_next(ctx)

    async def start_next(self, ctx):
        guild_id = ctx.guild.id 
        if not self.queue.get(guild_id):
            await ctx.send("✅ 隊列已空")
            return

        url = self.queue[guild_id].pop(0)
        self.current[guild_id] = url

        # 下載音源
        loop = asyncio.get_event_loop()
        data = await loop.run_in_executor(None, lambda: yt_dlp.YoutubeDL(YTDL_OPTIONS).extract_info(url, download=False))
        audio_url = data['url']
        print("音訊網址：", audio_url)  

        # 播放
        def after_playing(err):
            coro = self.start_next(ctx)
            fut = asyncio.run_coroutine_threadsafe(coro, self.bot.loop)
            try:
                fut.result()
            except:
                pass

        ctx.voice_client.play(FFmpegPCMAudio(audio_url, **FFMPEG_OPTIONS), after=after_playing)
        await ctx.send(f"▶️ 正在播放: {url}")

    @commands.command()
    async def skip(self, ctx):
        if ctx.voice_client and ctx.voice_client.is_playing():
            ctx.voice_client.stop()
            await ctx.send("⏭ 已跳過當前歌曲")

    @commands.command()
    async def list(self, ctx):
        guild_id = ctx.guild.id
        q = self.queue.get(guild_id, [])
        msg = "\n".join(f"{i+1}. {item}" for i, item in enumerate(q))
        await ctx.send(f"🎶 隊列:\n{msg or '空'}")

async def setup(bot):
    await bot.add_cog(Music(bot))
