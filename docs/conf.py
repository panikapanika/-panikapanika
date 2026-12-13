"""Конфигурация генератора документации Sphinx."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
project = 'Фабрика снов — Lite Final'
language = 'ru'
extensions = ['sphinx.ext.autodoc', 'sphinx.ext.viewcode']
html_theme = 'alabaster'
exclude_patterns = ['_build']
autodoc_member_order = 'bysource'
