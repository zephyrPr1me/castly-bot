from aiogram.fsm.state import State, StatesGroup


class ChartState(StatesGroup):
    choosing_city = State()
    choosing_chart = State()
