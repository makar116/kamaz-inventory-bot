   import asyncio
   import logging
   from aiogram import Bot, Dispatcher, types, Router
   from aiogram.filters.command import Command
   from aiogram.fsm.context import FSMContext
   from aiogram.fsm.state import State, StatesGroup
   from aiogram.fsm.storage.memory import MemoryStorage
   from db import add_computer, get_all_computers

   logging.basicConfig(level=logging.INFO)

   # СЮДА ВСТАВЬТЕ ТОКЕН ОТ @BotFather (если планируете запускать бота у себя)
   BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"

   bot = Bot(token=BOT_TOKEN)
   dp = Dispatcher(storage=MemoryStorage())
   router = Router()

   class InventoryStates(StatesGroup):
       waiting_for_mac = State()
       waiting_for_hostname = State()

   @router.message(Command("start"))
   async def cmd_start(message: types.Message, state: FSMContext):
       await message.answer("Привет! 👋 Я бот для инвентаризации ПК.\nОтправь мне MAC-адрес компьютера.")
       await state.set_state(InventoryStates.waiting_for_mac)

   @router.message(InventoryStates.waiting_for_mac)
   async def get_mac(message: types.Message, state: FSMContext):
       await state.update_data(mac=message.text)
       await message.answer("MAC-адрес принят. Теперь отправь hostname (имя компьютера).")
       await state.set_state(InventoryStates.waiting_for_hostname)

   @router.message(InventoryStates.waiting_for_hostname)
   async def get_hostname(message: types.Message, state: FSMContext):
       user_data = await state.get_data()
       mac = user_data.get("mac")
       hostname = message.text
       
       add_computer(mac, hostname)
       await message.answer(f"✅ Сохранено!\nMAC: {mac}\nHostname: {hostname}")
       await state.clear()
       await message.answer("Чтобы добавить еще, отправь новый MAC-адрес.\nЧтобы посмотреть список, используй /get.")

   @router.message(Command("get"))
   async def cmd_get(message: types.Message):
       computers = get_all_computers()
       if not computers:
           await message.answer("📭 База пуста. Добавьте первый компьютер!")
           return
           
       text = "💻 Список инвентаризированных ПК:\n\n"
       for mac, hostname in computers:
           text += f"• MAC: <code>{mac}</code> | Hostname: <b>{hostname}</b>\n"
           
       await message.answer(text, parse_mode="HTML")

   async def main():
       dp.include_router(router)
       await bot.delete_webhook(drop_pending_updates=True)
       await dp.start_polling(bot)

   if __name__ == "__main__":
       asyncio.run(main())