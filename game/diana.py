"""Диана: простые кнопки, общая основа и информационные экраны."""
from pathlib import Path
import pygame

ROOT = Path(__file__).resolve().parents[1]


class Art:
    """Загружает готовые картинки один раз и хранит их в словаре."""
    def __init__(self):
        self.images = {}

    def draw(self, surface, name, position=(0, 0)):
        if name not in self.images:
            path = ROOT / 'assets' / (name + '.png')
            self.images[name] = pygame.image.load(str(path)).convert_alpha()
        surface.blit(self.images[name], position)


class Button:
    """Хранит картинку, прямоугольник и вызываемое действие."""
    def __init__(self, name, rect, action):
        self.name = name
        self.rect = pygame.Rect(rect)
        self.action = action

    def draw(self, surface, art):
        art.draw(surface, self.name, self.rect.topleft)


class Screen:
    """Общая отрисовка и обработка кнопок для всех экранов."""
    def __init__(self, game, background):
        self.game = game
        self.background = background
        self.buttons = []

    def handle(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for button in self.buttons:
                if button.rect.collidepoint(event.pos):
                    button.action()
                    return True
        return False

    def draw(self, surface):
        self.game.art.draw(surface, self.background)
        for button in self.buttons:
            button.draw(surface, self.game.art)


class InfoScreen(Screen):
    """Один класс для меню, правил, истории, результата и финала."""
    def __init__(self, game, name, hero=None, outcome=None):
        super().__init__(game, name)
        if name == 'menu':
            self.buttons = [Button('play', (480, 320, 320, 78), game.start),
                            Button('about_button', (480, 410, 320, 78), game.about),
                            Button('exit', (480, 500, 320, 78), game.stop)]
        elif name == 'about':
            self.buttons = [Button('back', (572, 590, 136, 52), game.menu)]
        elif name == 'hero':
            self.background = 'hero_' + hero.id
            self.buttons = [Button('workshop_button', (850, 632, 344, 68), game.workshop),
                            Button('back', (25, 650, 136, 52), game.menu)]
        elif name == 'result':
            self.background = f'result_{hero.id}_{outcome}'
            if outcome == 'nightmare':
                self.buttons = [Button('retry', (920, 615, 299, 82), game.workshop)]
            else:
                self.buttons = [Button('next', (920, 615, 299, 82), game.advance)]
            self.buttons.append(Button('back', (25, 650, 136, 52), game.menu))
        elif name == 'victory':
            self.background = 'victory_' + str(game.progress.total_stars)
            self.buttons = [Button('menu_button', (516, 632, 248, 72), game.menu)]


def start_music():
    """Включает одну фоновую мелодию; без аудио игра продолжает работать."""
    try:
        pygame.mixer.music.load(str(ROOT / 'assets/music.ogg'))
        pygame.mixer.music.set_volume(0.35)
        pygame.mixer.music.play(-1)
    except pygame.error:
        pass
