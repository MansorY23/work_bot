from aiogram.fsm.state import State, StatesGroup


class FSMEmployer(StatesGroup):
    start_work = State()
