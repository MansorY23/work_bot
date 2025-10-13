from aiogram import F, Router
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import default_state
from aiogram.types import CallbackQuery, Message
from sqlalchemy.ext.asyncio import AsyncSession

#from work_bot.states import FSMEmployer
""" 

router = Router()


@router.message(StateFilter(default_state), F.text == 'Добавить продажу')
async def process_start_button(message: Message,
                               state: FSMContext,
                               session: AsyncSession) -> None:

    await message.answer(text='Привет бизнесмен!',
                         reply_markup=create_sale_keyboard()
                         )
    await state.set_state(state=)
"""