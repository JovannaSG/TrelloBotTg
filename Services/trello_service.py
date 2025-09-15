import aiohttp
import calendar
from datetime import datetime, timedelta
import logging

from config import config

logger = logging.getLogger(__name__)


class TrelloService:
    def __init__(self):
        self.api_key = config.trello_api_key.get_secret_value()
        self.token = config.trello_token.get_secret_value()
        self.board_id = config.trello_board_id.get_secret_value()

    async def fetch_all_cards(self):
        try:
            url: str = "https://api.trello.com/1/boards/{}/cards?key={}&token={}"\
                .format(self.board_id, self.api_key, self.token)
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    if response.status == 200:
                        return await response.json()
                    else:
                        return []
        except Exception as e:
            print(f"Error to fetch data: {str(e)}")
            return []


    async def get_monthly_tasks(self):
        cards = await self.fetch_all_cards()
        
        current_datetime: datetime = datetime.now()
        first_day = datetime(current_datetime.year, current_datetime.month, 1)
        last_day = datetime(
            current_datetime.year,
            current_datetime.month,
            calendar.monthrange(
                current_datetime.year,
                current_datetime.month
            )[1],
            23, 59, 59
        )

        monthly_tasks: list = []
        for card in cards:
            if card.get("due") and not card.get("closed", False):
                try:
                    # Парсим дату с учетом временной зоны
                    if card["due"].endswith("Z"):
                        due_data_str = card["due"].replace("Z", "+00:00")
                    else:
                        due_data_str = card["due"]
                    
                    due_date = datetime.fromisoformat(due_data_str)
                    # Приводим к локальному времени, если необходимо
                    if due_date.tzinfo:
                        due_date = due_date.astimezone().replace(tzinfo=None)
                    
                    # Проверяем находится ли дедлайн в текущем месяце
                    if first_day <= due_date and due_date <= last_day:
                        time_left = due_date - current_datetime
                        
                        # Добавляем задачу в список, если до дедлайна меньше 7 дней
                        if time_left > timedelta(days=0) and time_left < timedelta(days=7):
                            monthly_tasks.append({
                                "name": card["name"],
                                "due_date": due_date,
                                "url": card["shortUrl"],
                                "days_left": time_left.days
                            })
                except (KeyError, ValueError) as e:
                    print(
                        "Ошибка обработки карточки {}: {}"
                        .format(
                            card.get('id', 'unknown'),
                            str(e)
                        )
                    )
                    continue
        return monthly_tasks

# Создаем экземпляр сервиса для использования в других модулях
trello_service = TrelloService()
