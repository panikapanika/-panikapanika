"""Марина: запуск через командную строку."""
import argparse
from pathlib import Path
from game.marina import Game


def arguments(argv=None):
    parser = argparse.ArgumentParser(description='Фабрика снов Lite')
    parser.add_argument('--player', default='Игрок')
    parser.add_argument('--save-dir', type=Path, default=Path(__file__).resolve().parent)
    return parser.parse_args(argv)


def main():
    args = arguments()
    game = Game(args.player, args.save_dir)
    game.open_window()
    game.run()


if __name__ == '__main__':
    main()
