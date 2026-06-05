from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import (
    Message,
)

from trade import Trade
from database import Database

router = Router()
db = Database()


@router.message(Command('start'))
async def start(message: Message):
    await message.answer('Привет, это я Trading Jornal Bot.\nХочешь добавить сделку в журнал? Пиши команду <b>/add</b>\n\n/<b>help</b> - список всех доступных команд', parse_mode='HTML')


@router.message(Command('help'))
async def start(message: Message):
    await message.answer('Список доступных команд:\n<i>/add</i> - добавить сделку в журнал\n<i>/list</i> - посмотреть все сделки в журнале\n<i>/delete</i> - удалить сделку из журнала\n<i>/stats</i> - статистика сделок', parse_mode='HTML')


@router.message(Command('add'))
async def add_trade(message: Message):
    try:
        if len(message.text.split()) == 4:
            _, pair, result, rr = message.text.split()
            trade = Trade(pair, result, float(rr))
            if trade.result in ['take', 'stop']:
                db.add_trade(trade)
                await message.answer(f'Сделка внесена в журнал!\n\n{trade}')
            else:
                await message.answer('Неверный формат\n<i>Пример: /add EURUSD take 2.6</i>', parse_mode='HTML')
        else:
            await message.answer('Неверный формат\n<i>Пример: /add EURUSD take 2.6</i>', parse_mode='HTML')
    except ValueError:
        await message.answer('Ну тут вы что-то намудрили с вводом данных, проверьте RR')


@router.message(Command('list'))
async def show_trades(message: Message):
    trades = db.get_trades()
    if len(trades) >= 1:
        lines = []
        for i, trade in enumerate(trades, start=1):
            lines.append(f'{i} | {trade[1]} | {trade[2]} | {trade[3]}')
        await message.answer(f"Журнал торговли:\n{'\n'.join(lines)}")
    else:
        await message.answer('Сделок пока нет')


@router.message(Command('delete'))
async def delete_trade(message: Message):
    try:
        if len(message.text.split()) != 2:
            await message.answer('Неверный формат\n<i>Пример: /delete 2</i>', parse_mode='HTML')
            return
        _, number = message.text.split()
        number = int(number)
        deleted = db.delete_trade(number)

        if not deleted:
            await message.answer('Ты не можешь удалить сделку, которой нет в журнале!')
            return

        await message.answer('Сделка удалена! Можете проверить, вызвав команду /list')

    except ValueError:
        await message.answer('Введите номер сделки для удаления')


@router.message(Command('stats'))
async def get_stats(message: Message):
    trades = db.get_trades()

    if not trades:
        await message.answer('Сделок пока нет')
        return

    trades_qty = len(trades)
    win_trades = []
    total_rr = 0

    for trade in trades:
        if 'take' in trade:
            win_trades.append(trade)
        total_rr += trade[3]

    winrate = len(win_trades) / len(trades)
    average_rr = total_rr / len(trades)

    await message.answer(f'Статистика:\n\n<b>Всего сделок:</b>  {trades_qty}\n<b>Winrate:</b>  {winrate:.1%}\n<b>Средний RR:</b>  {average_rr}', parse_mode='HTML')
