"""Общая проверка взаимодействия всех модулей."""
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from game.marina import Game
from game.arina import CATEGORIES, RECIPES

# Полный путь игрока: этот тест запускается при установленном Pygame.
import os
import importlib.util


@unittest.skipUnless(importlib.util.find_spec('pygame'), 'Не установлен pygame')
class IntegrationTest(unittest.TestCase):
    def test_campaign_and_quit(self):
        os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')
        os.environ.setdefault('SDL_AUDIODRIVER', 'dummy')
        import pygame
        with TemporaryDirectory() as folder:
            game = Game('Игрок', folder)
            game.open_window()
            self.addCleanup(pygame.quit)
            game.start()
            game.workshop()
            first = game.screen
            first.handle(pygame.event.Event(pygame.MOUSEBUTTONDOWN,
                                           button=1, pos=first.cards[0][1].center))
            first.handle(pygame.event.Event(pygame.MOUSEBUTTONDOWN,
                                           button=1, pos=first.buttons[0].rect.center))
            self.assertEqual(game.screen.background, 'hero_rabbit')
            self.assertEqual(game.progress.level, 1)
            game.workshop()
            self.assertFalse(game.screen.dream.selected)
            self.assertEqual([item.id for item, _ in first.cards],
                             [item.id for item, _ in game.screen.cards])
            for hero in game.catalog.heroes:
                self.assertEqual(game.hero, hero)
                game.workshop()
                for category, accepted in zip(CATEGORIES, RECIPES[hero.id]):
                    for item, rect in game.screen.cards:
                        if item.category == category and item.id in accepted:
                            game.screen.handle(pygame.event.Event(pygame.MOUSEBUTTONDOWN,
                                                                 button=1, pos=rect.center))
                            break
                game.screen.draw(game.window)
                game.screen.start()
                game.screen.draw(game.window)
                game.advance()
            self.assertTrue(game.progress.complete)
            self.assertEqual(game.progress.total_stars, 15)
            game.screen.draw(game.window)
            pygame.event.post(pygame.event.Event(pygame.QUIT))
            game.run()
            path = Path(folder) / 'results/sessions.json'
            session = json.loads(path.read_text(encoding='utf-8'))[0]
            self.assertTrue(session['complete'])
            self.assertEqual(session['total_stars'], 15)
