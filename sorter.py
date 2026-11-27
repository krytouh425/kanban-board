# Модуль сортировки — упорядочиваем карточки в колонках
# Используется для удобного отображения задач на доске

from datetime import datetime

PORYADOK_PRIORITETOV = {"high": 0, "normal": 1, "low": 2}


class SortirovshchikKartochek:
    def __init__(self, board):
        self.board = board

    def po_prioritetu(self, card_ids):
        # сортируем по приоритету — высокий первый
        kartochki = [
            self.board.cards[id]
            for id in card_ids
            if id in self.board.cards
        ]
        return sorted(
            kartochki,
            key=lambda c: PORYADOK_PRIORITETOV.get(c.priority, 99)
        )

    def po_date(self, card_ids, novye_pervye=True):
        # сортируем по дате создания
        kartochki = [
            self.board.cards[id]
            for id in card_ids
            if id in self.board.cards
        ]
        return sorted(
            kartochki,
            key=lambda c: datetime.strptime(c.created_at, "%Y-%m-%d %H:%M"),
            reverse=novye_pervye
        )

    def po_nazvaniyu(self, card_ids):
        # сортируем по алфавиту
        kartochki = [
            self.board.cards[id]
            for id in card_ids
            if id in self.board.cards
        ]
        return sorted(kartochki, key=lambda c: c.title.lower())

    def primenit_k_kolonke(self, column_id, sposob="priority"):
        # применяем сортировку к конкретной колонке
        col = self.board.get_column(column_id)
        if not col:
            return

        if sposob == "priority":
            otsortirovannye = self.po_prioritetu(col.card_ids)
        elif sposob == "date":
            otsortirovannye = self.po_date(col.card_ids)
        elif sposob == "title":
            otsortirovannye = self.po_nazvaniyu(col.card_ids)
        else:
            return

        col.card_ids = [c.id for c in otsortirovannye]
        print(f"✓ Колонка '{col.title}' отсортирована по '{sposob}'")