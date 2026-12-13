"""Арина: ингредиенты и логика создания сна."""
from dataclasses import dataclass

CATEGORIES = ('Место', 'Действие', 'Чувство', 'Деталь')
RECIPES = {
    'rabbit': ({'sky_islands'}, {'flight'}, {'freedom'}, {'wings'}),
    'iriska': ({'garden'}, {'nature'}, {'care'}, {'seed'}),
    'radost': ({'fairy_kingdom'}, {'enter_story'}, {'delight', 'inspiration'}, {'book'}),
    'businka': ({'painted_world'}, {'animate_painting'}, {'inspiration', 'delight'}, {'brush'}),
    'almaz': ({'sky_islands', 'palace'}, {'create_kingdom'}, {'independence'}, {'scepter'}),
}
STARS = {'good': 3, 'strange': 1, 'nightmare': 0}


@dataclass(frozen=True)
class Ingredient:
    """Неизменяемые данные ингредиента."""
    id: str
    category: str
    name: str

    def __str__(self):
        return self.name


class Dream:
    """Выбирает по одному ингредиенту каждой категории и оценивает сон."""
    def __init__(self, hero):
        self.hero = hero
        self._selected = {}

    @property
    def selected(self):
        return self._selected.copy()

    @property
    def ready(self):
        return all(category in self._selected for category in CATEGORIES)

    def toggle(self, item):
        """Повторное нажатие снимает выбор; другое заменяет ингредиент."""
        if item.category not in CATEGORIES:
            raise ValueError('Неизвестная категория')
        if self._selected.get(item.category) == item:
            del self._selected[item.category]
        else:
            self._selected[item.category] = item

    def evaluate(self):
        if not self.ready:
            raise ValueError('Выберите четыре ингредиента')
        matches = 0
        for category, accepted in zip(CATEGORIES, RECIPES[self.hero.id]):
            if self._selected[category].id in accepted:
                matches += 1
        if matches == 4:
            return 'good'
        if matches >= 2:
            return 'strange'
        return 'nightmare'
