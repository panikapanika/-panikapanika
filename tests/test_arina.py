import unittest
from dataclasses import FrozenInstanceError
from game.arina import CATEGORIES, RECIPES, Dream
from game.kristina import Catalog


class DreamTest(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog()
        self.dream = Dream(self.catalog.heroes[0])

    def choose(self, matches):
        for index, category in enumerate(CATEGORIES):
            accepted = RECIPES[self.dream.hero.id][index]
            for item in self.catalog.by_category(category):
                if (item.id in accepted) == (index < matches):
                    self.dream.toggle(item)
                    break

    def test_ingredient_is_frozen(self):
        item = self.catalog.ingredients[0]
        with self.assertRaises(FrozenInstanceError):
            item.name = 'Другой'
        self.assertEqual(str(item), item.name)

    def test_toggle_replaces_and_removes(self):
        first, second = self.catalog.by_category('Место')[:2]
        self.dream.toggle(first)
        self.dream.toggle(second)
        self.assertEqual(self.dream.selected, {'Место': second})
        self.dream.toggle(second)
        self.assertEqual(self.dream.selected, {})

    def test_selected_is_copy(self):
        self.dream.toggle(self.catalog.ingredients[0])
        copy = self.dream.selected
        copy.clear()
        self.assertEqual(len(self.dream.selected), 1)

    def test_incomplete(self):
        self.assertFalse(self.dream.ready)
        with self.assertRaises(ValueError):
            self.dream.evaluate()

    def test_all_outcomes(self):
        for matches, result in [(0,'nightmare'), (1,'nightmare'), (2,'strange'), (3,'strange'), (4,'good')]:
            with self.subTest(matches=matches):
                self.dream = Dream(self.catalog.heroes[0])
                self.choose(matches)
                self.assertTrue(self.dream.ready)
                self.assertEqual(self.dream.evaluate(), result)

    def test_every_hero_has_good_dream(self):
        for hero in self.catalog.heroes:
            with self.subTest(hero=hero.id):
                self.dream = Dream(hero)
                self.choose(4)
                self.assertEqual(self.dream.evaluate(), 'good')
