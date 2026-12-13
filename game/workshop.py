"""Арина: мастерская без прокрутки, таймеров и анимаций."""
import pygame
from game.arina import CATEGORIES, Dream
from game.diana import Screen, Button


class WorkshopScreen(Screen):
    """Все пять карточек каждой категории видны сразу."""
    def __init__(self, game, hero):
        super().__init__(game, 'workshop_' + hero.id)
        self.dream = Dream(hero)
        self.buttons = [Button('back', (25, 650, 136, 52), game.advance)]
        self.cards = []
        # Карточки идут в заранее перемешанном порядке из JSON.
        for row, category in enumerate(CATEGORIES):
            for column, item in enumerate(game.catalog.by_category(category)):
                rect = pygame.Rect(208 + column * 140, 157 + row * 115, 78, 114)
                self.cards.append((item, rect))
        self.create = Button('create', (1004, 540, 224, 53), self.start)

    def start(self):
        if self.dream.ready:
            self.game.finish(self.dream)

    def handle(self, event):
        if super().handle(event):  # Кнопка «Назад» возвращает к истории героя.
            return
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return
        if self.create.rect.collidepoint(event.pos):
            self.start()
            return
        for item, rect in self.cards:
            if rect.collidepoint(event.pos):
                self.dream.toggle(item)
                return

    def draw(self, surface):
        super().draw(surface)
        for item, rect in self.cards:
            selected = int(self.dream.selected.get(item.category) == item)
            self.game.art.draw(surface, f'card_{item.id}_{selected}', rect.topleft)
        if self.dream.ready:
            self.create.draw(surface, self.game.art)
        else:
            self.game.art.draw(surface, 'create_disabled', self.create.rect.topleft)
