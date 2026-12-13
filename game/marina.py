"""Марина: запуск, переходы между экранами и игровой цикл."""
from pathlib import Path
from game.kristina import Catalog, Progress
from game.files import timestamp, save_session


class Game:
    """Связывает готовые модули игры и управляет текущим экраном."""
    def __init__(self, player, save_dir):
        self.player = player
        self.folder = Path(save_dir)
        self.started = timestamp()
        self.catalog = Catalog()
        self.progress = Progress(len(self.catalog.heroes))
        self.running = True

    def open_window(self):
        """Подготавливает окно и показывает меню."""
        import pygame
        from game.diana import Art, start_music
        pygame.init()
        self.art = Art()
        self.window = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption('Фабрика снов')
        self.clock = pygame.time.Clock()
        self.menu()
        start_music()

    def show(self, name, hero=None, outcome=None):
        from game.diana import InfoScreen
        self.screen = InfoScreen(self, name, hero, outcome)

    def menu(self):
        self.show('menu')

    def about(self):
        self.show('about')

    def start(self):
        if self.progress.attempts:
            self.save_session()  # Сохраняем и незавершённую кампанию перед новой.
        self.started = timestamp()
        self.progress = Progress(len(self.catalog.heroes))
        self.advance()

    def advance(self):
        if self.progress.complete:
            self.show('victory')
        else:
            self.hero = self.catalog.heroes[self.progress.level - 1]
            self.show('hero', self.hero)

    def workshop(self):
        from game.workshop import WorkshopScreen
        self.screen = WorkshopScreen(self, self.hero)

    def finish(self, dream):
        outcome = dream.evaluate()
        self.progress.record_attempt(dream.hero, outcome)
        self.show('result', dream.hero, outcome)

    def stop(self):
        self.running = False

    def save_session(self):
        save_session(self.folder, self.player, self.started, self.progress)

    def run(self):
        """Получает события, рисует текущий экран и завершает игру."""
        import pygame
        try:
            while self.running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.stop()
                    else:
                        self.screen.handle(event)
                    if not self.running:
                        break
                if self.running:
                    self.screen.draw(self.window)
                    pygame.display.flip()
                    self.clock.tick(30)
        finally:
            pygame.quit()
        self.save_session()
