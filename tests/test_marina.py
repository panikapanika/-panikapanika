import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock
from main import arguments
from game.marina import Game


class GameTest(unittest.TestCase):
    def setUp(self):
        # Конструктор не открывает окно, поэтому не нужен __new__.
        self.game = Game('Арина', '.')
        self.game.show = Mock()

    def test_arguments(self):
        args = arguments(['--player','Арина','--save-dir','demo'])
        self.assertEqual(args.player, 'Арина')
        self.assertEqual(args.save_dir, Path('demo'))

    def test_start_and_advance(self):
        self.game.start()
        self.game.show.assert_called_with('hero', self.game.catalog.heroes[0])
        self.game.progress.record(1)
        self.game.advance()
        self.game.show.assert_called_with('hero', self.game.catalog.heroes[1])

    def test_finish_and_save(self):
        hero = self.game.catalog.heroes[0]
        # Подменяем оценку сна готовым результатом: тестируем Game, а не Dream.
        dream = Mock(hero=hero)
        dream.evaluate.return_value = 'good'
        self.game.finish(dream)
        self.game.show.assert_called_with('result',hero,'good')
        self.assertEqual(self.game.progress.total_stars, 3)
        self.assertEqual(self.game.progress.attempts[0]['stars'], 3)
        with TemporaryDirectory() as folder:
            self.game.folder = Path(folder)
            self.game.save_session()
            rows = json.loads((Path(folder)/'results/sessions.json').read_text(encoding='utf-8'))
            self.assertEqual(rows[0]['player'], 'Арина')
            self.assertEqual(rows[0]['attempt_count'], 1)

    def test_restart_saves_partial_campaign(self):
        self.game.start()
        hero = self.game.catalog.heroes[0]
        self.game.progress.record_attempt(hero, 'nightmare')
        with TemporaryDirectory() as folder:
            self.game.folder = Path(folder)
            self.game.start()
            rows = json.loads((Path(folder)/'results/sessions.json').read_text(encoding='utf-8'))
            self.assertEqual(rows[0]['attempt_count'], 1)
            self.assertFalse(rows[0]['complete'])
            self.assertEqual(self.game.progress.attempts, [])

    def test_victory(self):
        for _ in range(5):
            self.game.progress.record(3)
        self.game.advance()
        self.game.show.assert_called_with('victory')

    def test_nightmare_stays_on_same_level(self):
        hero = self.game.catalog.heroes[0]
        dream = Mock(hero=hero)
        dream.evaluate.return_value = 'nightmare'
        self.game.finish(dream)
        self.assertEqual(self.game.progress.level, 1)
        self.game.show.assert_called_with('result', hero, 'nightmare')
