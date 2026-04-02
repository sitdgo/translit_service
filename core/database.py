import dbm
import json
import time


class HistoryDB:
    def __init__(self, db_path='./local_history_data'):
        # Теперь мы просто запоминаем путь к базе,
        # но НЕ открываем её при инициализации класса.
        self.db_path = db_path

    def save_request(self, result_text: str):
        key = str(time.time()).encode('utf-8')
        value = json.dumps({"data": result_text}).encode('utf-8')

        # Открываем БД только на время записи в конкретном потоке Flask
        with dbm.open(self.db_path, 'c') as db:
            db[key] = value

    def get_history_generator(self, n: int):
        # Открываем БД только на время чтения
        with dbm.open(self.db_path, 'c') as db:
            keys = sorted(db.keys(), reverse=True)

            count = 0
            for key in keys:
                if count >= n:
                    break

                value = db[key]
                record = json.loads(value.decode('utf-8'))
                yield record['data']
                count += 1

    def get_last_n(self, n: int) -> list:
        return [item for item in self.get_history_generator(n)]
