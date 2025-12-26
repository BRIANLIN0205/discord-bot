import os
import discord
from discord.ext import commands

class ModuleManager(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    @commands.is_owner()
    async def manage_modules(self, ctx):
        parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        cogs_dir = os.path.join(parent_dir, "cogs")

        if not os.path.exists(cogs_dir):
            await ctx.send("❌ 找不到 cogs 資料夾")
            return

        all_cogs = [f[:-3] for f in os.listdir(cogs_dir)
                    if f.endswith(".py") and f not in ("__init__.py", "module_manager.py")]

        if not all_cogs:
            await ctx.send("⚠️ 沒有可操作的模組")
            return

        options = [discord.SelectOption(label=cog, value=cog) for cog in all_cogs]
        select = discord.ui.Select(placeholder="選擇要操作的模組", options=options)

        bot = self.bot  

        async def select_callback(interaction: discord.Interaction):
            selected = select.values[0]

            class ControlButtons(discord.ui.View):
                @discord.ui.button(label="載入", style=discord.ButtonStyle.success)
                async def load(self, interaction: discord.Interaction, button: discord.ui.Button):
                    try:
                        await bot.load_extension(f"cogs.{selected}")
                        await interaction.response.send_message(f"✅ 已載入：{selected}", ephemeral=True)
                    except Exception as e:
                        await interaction.response.send_message(f"❌ 載入失敗：{e}", ephemeral=True)

                @discord.ui.button(label="卸載", style=discord.ButtonStyle.danger)
                async def unload(self, interaction: discord.Interaction, button: discord.ui.Button):
                    try:
                        await bot.unload_extension(f"cogs.{selected}")
                        await interaction.response.send_message(f"✅ 已卸載：{selected}", ephemeral=True)
                    except Exception as e:
                        await interaction.response.send_message(f"❌ 卸載失敗：{e}", ephemeral=True)

                @discord.ui.button(label="重新載入", style=discord.ButtonStyle.primary)
                async def reload(self, interaction: discord.Interaction, button: discord.ui.Button):
                    try:
                        await bot.reload_extension(f"cogs.{selected}")
                        await interaction.response.send_message(f"🔄 已重新載入：{selected}", ephemeral=True)
                    except Exception as e:
                        await interaction.response.send_message(f"❌ 重新載入失敗：{e}", ephemeral=True)

                

            await interaction.response.send_message(
                f"你選擇了 `{selected}` 模組。請選擇操作：",
                view=ControlButtons(),
                ephemeral=True
            )

        select.callback = select_callback
        view = discord.ui.View()
        view.add_item(select)

        await ctx.send("請選擇一個模組來管理：", view=view)

async def setup(bot):
    await bot.add_cog(ModuleManager(bot))
