# Модуль тегов — управляем метками карточек на доске
# Используется для группировки задач по темам

import json
import os

TAGS_FILE = "tags.json"


class MenedzherTegov:
    def __init__(self, board, filepath=TAGS_FILE):
        self.board = board
        self.filepath = filepath

    def _zagruzit(self):
        if not os.path.exists(self.filepath):
            return {}
        with open(self.filepath, encoding="utf-8") as f:
            return json.load(f)

    def _sohranit(self, danye):
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(danye, f, ensure_ascii=False, indent=2)

    def dobavit(self, card_id, teg):
        card = self.board.get_card(card_id)
        if not card:
            print(f"Карточка #{card_id} не найдена")
            return

        if teg not in card.tags:
            card.tags.append(teg)
            print(f"✓ Тег '{teg}' добавлен к карточке")
        else:
            print(f"Тег '{teg}' уже есть у карточки")

    def udalit(self, card_id, teg):
        card = self.board.get_card(card_id)
        if not card:
            return

        if teg in card.tags:
            card.tags.remove(teg)
            print(f"✓ Тег '{teg}' удалён с карточки")

    def vse_tegi(self):
        # все уникальные теги на доске
        tegi = set()
        for card in self.board.cards.values():
            tegi.update(card.tags)
        return sorted(tegi)

    def kartochki_po_tegu(self, teg):
        return [
            card for card in self.board.cards.values()
            if teg in card.tags
        ]

    def vyvesti_vse(self):
        tegi = self.vse_tegi()
        if not tegi:
            print("Тегов нет")
            return

        # считаем общее количество карточек с тегами
        vsego_s_tegami = len([
            card for card in self.board.cards.values()
            if card.tags
        ])

        print(f"\n{'=' * 40}")
        print(f"  ТЕГИ НА ДОСКЕ ({len(tegi)})")
        print(f"  Карточек с тегами: {vsego_s_tegami}")
        print(f"{'=' * 40}")
        for teg in tegi:
            kartochki = self.kartochki_po_tegu(teg)
            print(f"  #{teg} — {len(kartochki)} карточек")
            for card in kartochki[:2]:
                print(f"    · {card.title}")
        print(f"{'=' * 40}\n")