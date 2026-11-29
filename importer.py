# Модуль импорта — загружаем доску из внешних источников
# Используется для миграции данных и восстановления из бэкапа

import json
import os
from datetime import datetime


class ImporterDoski:
    def __init__(self, board, storage):
        self.board = board
        self.storage = storage

    def iz_json(self, filepath):
        # импортируем доску из JSON файла
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Файл не найден: {filepath}")

        with open(filepath, encoding="utf-8") as f:
            danye = json.load(f)

        # импортируем карточки
        importirovano = 0
        for card_id, card_data in danye.get("cards", {}).items():
            if card_id not in self.board.cards:
                from models import Card
                card = Card.from_dict(card_data)
                self.board.cards[card_id] = card
                importirovano += 1

        self.storage.save(self.board)
        print(f"✓ Импортировано карточек: {importirovano}")
        return importirovano

    def iz_csv(self, filepath):
        # импортируем карточки из CSV
        import csv
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Файл не найден: {filepath}")

        importirovano = 0
        # берём первую колонку для импорта
        if not self.board.columns:
            print("Нет колонок для импорта")
            return 0

        column_id = self.board.columns[0].id

        with open(filepath, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for stroka in reader:
                try:
                    self.board.add_card(
                        title=stroka["Название"].strip(),
                        column_id=column_id,
                        description=stroka.get("Описание", "").strip(),
                        priority=stroka.get("Приоритет", "normal").strip()
                    )
                    importirovano += 1
                except KeyError as e:
                    print(f"! Пропущена строка: нет колонки {e}")

        self.storage.save(self.board)
        print(f"✓ Импортировано из CSV: {importirovano}")
        return importirovano