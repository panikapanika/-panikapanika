import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from game.arina import CATEGORIES
from game.kristina import Catalog, Progress
from game.files import append_session, save_session


class CatalogTest(unittest.TestCase):
    def test_catalog(self):
        catalog = Catalog()
        self.assertEqual([hero.level for hero in catalog.heroes], [1,2,3,4,5])
        for category in CATEGORIES:
            self.assertEqual(len(catalog.by_category(category)), 5)

    def test_fixed_card_order(self):
        expected = ['palace', 'fairy_kingdom', 'painted_world', 'garden', 'sky_islands']
        for catalog in (Catalog(), Catalog()):
            self.assertEqual([item.id for item in catalog.by_category('Место')], expected)

    def test_progress(self):
        progress = Progress()
        progress.record(0)
        self.assertEqual(progress.level, 1)
        progress.record(1)
        self.assertEqual(progress.level, 2)
        self.assertEqual(progress.total_stars, 1)
        for _ in range(4):
            progress.record(3)
        self.assertTrue(progress.complete)
        self.assertEqual(progress.total_stars, 13)

    def test_invalid_stars(self):
        progress = Progress()
        with self.assertRaises(ValueError):
            progress.record(2)

    def test_json_append(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / 'results/sessions.json'
            append_session(path, {'player': 'Арина'})
            append_session(path, {'player': 'Кристина'})
            self.assertEqual(len(json.loads(path.read_text(encoding='utf-8'))), 2)

    def test_bad_json_not_overwritten(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / 'sessions.json'
            path.write_text('{}', encoding='utf-8')
            with self.assertRaises(ValueError):
                append_session(path, {})
            self.assertEqual(path.read_text(encoding='utf-8'), '{}')

    def test_record_attempt_and_session(self):
        hero = Catalog().heroes[0]
        progress = Progress()
        progress.record_attempt(hero, 'nightmare')
        self.assertEqual(progress.level, 1)
        progress.record_attempt(hero, 'strange')
        self.assertEqual(progress.level, 2)
        self.assertEqual(progress.total_stars, 1)
        self.assertEqual(len(progress.attempts), 2)
        with TemporaryDirectory() as folder:
            save_session(folder, 'Кристина', '2026-12-13', progress)
            path = Path(folder) / 'results/sessions.json'
            session = json.loads(path.read_text(encoding='utf-8'))[0]
            self.assertEqual(session['attempt_count'], 2)
            self.assertEqual(session['total_stars'], 1)
            self.assertFalse(session['complete'])
