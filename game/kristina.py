"""Кристина: каталог и последовательное прохождение героев."""
import json
from dataclasses import dataclass
from pathlib import Path
from game.arina import Ingredient, STARS

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Hero:
    """Данные героя из JSON."""
    id: str
    level: int
    name: str
    role: str
    description: str
    wish: str
    outcomes: dict

    def __str__(self):
        return self.name


class Catalog:
    """Загружает героев и ингредиенты из двух файлов."""
    def __init__(self):
        with open(ROOT / 'data/heroes.json', encoding='utf-8') as file:
            self.heroes = [Hero(**item) for item in json.load(file)]
        with open(ROOT / 'data/ingredients.json', encoding='utf-8') as file:
            self.ingredients = [Ingredient(**item) for item in json.load(file)]

    def by_category(self, category):
        return [item for item in self.ingredients if item.category == category]


class Progress:
    """Сохраняет звёзды пройденных героев только в текущей кампании."""
    def __init__(self, count=5):
        self.count = count
        self._stars = []
        self.attempts = []

    @property
    def level(self):
        return len(self._stars) + 1

    @property
    def total_stars(self):
        return sum(self._stars)

    @property
    def complete(self):
        return len(self._stars) == self.count

    def record(self, stars):
        """Кошмар не открывает следующего героя и не начисляет звёзд."""
        if self.complete or type(stars) is not int or stars not in (0, 1, 3):
            raise ValueError('Некорректный результат')
        if stars > 0:
            self._stars.append(stars)

    def record_attempt(self, hero, outcome):
        """Начисляет звёзды и добавляет информацию о попытке в список."""
        stars = STARS[outcome]
        self.record(stars)
        self.attempts.append({'hero': hero.id, 'level': hero.level,
                              'outcome': outcome, 'stars': stars})
