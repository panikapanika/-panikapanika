"""Кристина: журнал результатов JSON."""
import json
from datetime import datetime
from pathlib import Path


def append_session(path, session):
    """Добавляет сессию в журнал, не перезаписывая прежние записи."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = json.loads(path.read_text(encoding='utf-8')) if path.exists() else []
    if not isinstance(rows, list):
        raise ValueError('Журнал должен быть списком')
    rows.append(session)
    temporary = path.with_suffix('.tmp')
    temporary.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding='utf-8')
    temporary.replace(path)


def timestamp():
    """Текущая дата и время в строковом формате ISO."""
    return datetime.now().astimezone().isoformat(timespec='seconds')


def save_session(folder, player, started, progress):
    """Собирает данные сессии и записывает их в общий журнал."""
    session = {
        'player': player,
        'started': started,
        'finished': timestamp(),
        'attempt_count': len(progress.attempts),
        'attempts': progress.attempts,
        'total_stars': progress.total_stars,
        'complete': progress.complete,
    }
    append_session(Path(folder) / 'results/sessions.json', session)
