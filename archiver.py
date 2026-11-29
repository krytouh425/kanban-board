# Модуль архивации — переносим завершённые карточки в архив
# Используется для разгрузки доски после завершения спринта

import json
import os
from datetime import datetime

ARCHIVE_FILE = "archive.json"


class ArkhivDoski:
    def __init__(self, board, filepath=ARCHIVE_FILE):
        self.board = board
        self.filepath = filepath

    def _zagruzit(self):
        if not os.path.exists(self.filepath):
            return []
        with open(self.filepath, encoding="utf-8") as f:
            return json.load(f)

    def _sohranit(self, danye):
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(danye, f, ensure_ascii=False, indent=2)

    def arhivirovat_kolonku(self, column_id):
        # архивируем все карточки из колонки
        col = self.board.get_column(column_id)
        if not col:
            print(f"Колонка не найдена")
            return 0

        arhiv = self._zagruzit()
        vremya = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        arhivirovano = 0

        for card_id in col.card_ids[:]:
            card = self.board.cards.get(card_id)
            if card:
                zapis = card.to_dict()
                zapis["arhivirovano"] = vremya
                zapis["kolonka"] = col.title
                arhiv.append(zapis)
                del self.board.cards[card_id]
                arhivirovano += 1

        col.card_ids = []
        self._sohranit(arhiv)
        print(f"✓ Архивировано карточек: {arhivirovano}")
        return arhivirovano

    def statistika(self):
        arhiv = self._zagruzit()
        if not arhiv:
            print("Архив пуст")
            return

        # группируем по колонкам
        po_kolonkam = {}
        for z in arhiv:
            kolonka = z.get("kolonka", "неизвестно")
            po_kolonkam[kolonka] = po_kolonkam.get(kolonka, 0) + 1

        print(f"\n{'=' * 40}")
        print(f"  АРХИВ ДОСКИ ({len(arhiv)} карточек)")
        print(f"{'=' * 40}")
        print(f"\n  По колонкам:")
        for kolonka, count in po_kolonkam.items():
            print(f"    {kolonka}: {count}")
        print(f"\n  Последние архивированные:")
        for z in arhiv[-5:]:
            print(f"  {z['title']} — {z['arhivirovano']}")
        print(f"{'=' * 40}\n")