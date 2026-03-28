from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram import Router, F
from keyboards import kb

from translator import translating

router = Router()
user_facts = {}
@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("I'm bot with German facts", reply_markup=kb.main)



@router.message(F.text == 'Fact')
async def get_fact(message: Message):
    from get_fact import get_fact
    fact = get_fact()
    msg = await message.answer(fact, reply_markup=kb.setting)

    user_facts[msg.message_id] = fact



@router.callback_query(F.data == 'Translate')
async def get_translate(callback: CallbackQuery):
    message_id = callback.message.message_id

    fact = user_facts.get(message_id)

    if not fact:
        await callback.answer("press 'Fact'")
        return

    translated = translating(fact)

    await callback.message.edit_text(
        f"🇩🇪 {fact}\n\n🇷🇺 {translated}",
        reply_markup=kb.hide
    )

    await callback.answer()
@router.callback_query(F.data == 'Hide')
async def return_translate(callback: CallbackQuery):
    message_id = callback.message.message_id
    fact = user_facts.get(message_id)
    await callback.message.edit_text(fact,
                                     reply_markup=kb.setting)