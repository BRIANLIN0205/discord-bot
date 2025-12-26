import discord
from discord.ext import commands
import asyncio
from gtts import gTTS
import re
from datetime import datetime

FFMPEG_OPTIONS = {
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
    'options': '-vn'
}

class TTSReminder(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.active_reminders = {}

    @commands.command()
    async def reminder(self, ctx):
        await ctx.send(
            "請輸入時間與訊息，例如：\n"
            "`10m 開會` → 10 分鐘後提醒\n"
            "`2h 吃飯` → 2 小時後提醒\n"
            "`1d 交作業` → 1 天後提醒\n"
            "`2025-10-05 14:30 開會` → 絕對時間提醒"
        )

        def check(m):
            return m.author == ctx.author and m.channel == ctx.channel

        try:
            msg = await self.bot.wait_for("message", check=check, timeout=60)
        except asyncio.TimeoutError:
            await ctx.send("⏰ 超過 60 秒未輸入，取消提醒")
            return

        # 使用正則解析時間與訊息
        time_match = re.match(
            r"(\d{1,4}-\d{2}-\d{2} \d{2}:\d{2}|\d+[mhd]) (.+)", msg.content
        )
        if not time_match:
            await ctx.send("⚠️ 時間格式錯誤")
            return

        time_str = time_match.group(1)
        remind_text = time_match.group(2)
        delay = self.parse_time(time_str)
        if delay is None or delay <= 0:
            await ctx.send("⚠️ 時間格式錯誤或必須是未來時間")
            return

        # 刪除舊提醒
        old_info = self.active_reminders.pop(ctx.author.id, None)
        if old_info:
            try:
                old_info["task"].cancel()
            except:
                pass
            for key in ["reminder_msg", "button_msg"]:
                if old_info.get(key):
                    try:
                        await old_info[key].delete()
                    except:
                        pass

        await ctx.send(f"✅ 設定成功，將在 {time_str} 後提醒你：{remind_text}")

        await asyncio.sleep(delay)

        # 停止提醒按鈕訊息
        button_msg = await ctx.send("🔘 停止提醒", view=StopReminderView(self, ctx.author.id))

        # 開始重複提醒，每 5 秒刪掉前一則訊息
        reminder_task = asyncio.create_task(self.repeat_reminder(ctx, remind_text))

        # 保存訊息與任務
        self.active_reminders[ctx.author.id] = {
            "task": reminder_task,
            "reminder_msg": None,
            "button_msg": button_msg
        }

        # 播 TTS
        await self.tts_play(ctx, remind_text)

    def parse_time(self, s):
        now = datetime.now()

        # 相對時間
        match = re.match(r"(\d+)([mhd])$", s)
        if match:
            num, unit = match.groups()
            num = int(num)
            if unit == "m":
                return num * 60
            if unit == "h":
                return num * 3600
            if unit == "d":
                return num * 86400

        # 絕對時間
        match_abs = re.match(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", s)
        if match_abs:
            dt_str = match_abs.group(0)
            try:
                dt = datetime.strptime(dt_str, "%Y-%m-%d %H:%M")
                return (dt - now).total_seconds()
            except:
                return None
        return None

    async def repeat_reminder(self, ctx, remind_text):
        last_msg = None
        try:
            while True:
                if last_msg:
                    try:
                        await last_msg.delete()
                    except:
                        pass
                last_msg = await ctx.send(f"⏰ 提醒：<@{ctx.author.id}> {remind_text}")
                if ctx.author.id in self.active_reminders:
                    self.active_reminders[ctx.author.id]["reminder_msg"] = last_msg
                await asyncio.sleep(5)
        except asyncio.CancelledError:
            if last_msg:
                try:
                    await last_msg.delete()
                except:
                    pass
            await ctx.send("✅ 提醒已停止")

    async def tts_play(self, ctx, text):
        if not ctx.author.voice or not ctx.author.voice.channel:
            return
        channel = ctx.author.voice.channel
        if ctx.voice_client is None:
            vc = await channel.connect()
        else:
            vc = ctx.voice_client
            if vc.channel != channel:
                await vc.move_to(channel)

        tts_text = f"{ctx.author.display_name} 是時候：{text}"
        filename = "tts_reminder.mp3"
        tts = gTTS(text=tts_text, lang="zh-tw")
        tts.save(filename)

        if vc.is_playing():
            vc.stop()
        vc.play(discord.FFmpegPCMAudio(filename), after=lambda e: print("播放完成", e))

    def stop_reminder(self, user_id):
        info = self.active_reminders.pop(user_id, None)
        if info:
            try:
                info["task"].cancel()
            except:
                pass
            for key in ["reminder_msg", "button_msg"]:
                if info.get(key):
                    try:
                        asyncio.create_task(info[key].delete())
                    except:
                        pass

class StopReminderView(discord.ui.View):
    def __init__(self, cog, user_id):
        super().__init__(timeout=None)
        self.cog = cog
        self.user_id = user_id

    @discord.ui.button(label="停止提醒", style=discord.ButtonStyle.danger)
    async def stop_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("⚠️ 你不能停止別人的提醒！", ephemeral=True)
            return
        self.cog.stop_reminder(self.user_id)
        await interaction.response.send_message("✅ 你的提醒已停止！", ephemeral=True)

async def setup(bot):
    await bot.add_cog(TTSReminder(bot))
