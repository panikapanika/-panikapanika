import os
import unittest
from unittest.mock import Mock
from pathlib import Path

os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')
os.environ.setdefault('SDL_AUDIODRIVER', 'dummy')
try:
    import pygame
    from game.diana import Art, Button, Screen, InfoScreen
    from game.workshop import WorkshopScreen
except ModuleNotFoundError:
    pygame = None

from game.kristina import Catalog


@unittest.skipIf(pygame is None, 'Не установлен pygame')
class ScreenTest(unittest.TestCase):
    def setUp(self):
        pygame.init()
        self.addCleanup(pygame.quit)
        self.surface = pygame.display.set_mode((1280,720))
        self.game = Mock()
        self.game.art = Art()
        self.game.catalog = Catalog()

    def click(self, screen, point):
        screen.handle(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=point))

    def test_button(self):
        screen = Screen(self.game, 'menu')
        action = Mock()
        screen.buttons = [Button('play', (0,0,320,78), action)]
        self.click(screen, (400,400))
        action.assert_not_called()
        self.click(screen, (10,10))
        action.assert_called_once()
        screen.draw(self.surface)

    def test_workshop(self):
        screen = WorkshopScreen(self.game, self.game.catalog.heroes[0])
        self.assertEqual(len(screen.cards), 20)
        screen.draw(self.surface)
        self.click(screen, screen.create.rect.center)
        self.game.finish.assert_not_called()
        for index in (0,5,10,15):
            self.click(screen, screen.cards[index][1].center)
        screen.draw(self.surface)
        self.click(screen, screen.create.rect.center)
        self.game.finish.assert_called_once_with(screen.dream)

    def test_back_buttons(self):
        hero = self.game.catalog.heroes[0]
        workshop = WorkshopScreen(self.game, hero)
        self.click(workshop, workshop.buttons[0].rect.center)
        self.game.advance.assert_called_once()
        for name in ('hero', 'result'):
            screen = InfoScreen(self.game, name, hero, 'good')
            self.click(screen, screen.buttons[-1].rect.center)
        self.assertEqual(self.game.menu.call_count, 2)

    def test_all_screens_render(self):
        for name in ('menu','about'):
            InfoScreen(self.game,name).draw(self.surface)
        for hero in self.game.catalog.heroes:
            InfoScreen(self.game,'hero',hero).draw(self.surface)
            for result in ('good','strange','nightmare'):
                InfoScreen(self.game,'result',hero,result).draw(self.surface)
        for stars in range(5,16,2):
            self.game.progress.total_stars = stars
            InfoScreen(self.game,'victory').draw(self.surface)
