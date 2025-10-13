from aiogram.fsm.state import State, StatesGroup


class FSMWorkerRegistration(StatesGroup):
    start_registration = State()


class FSMWorker(StatesGroup):
    start_work = State()
