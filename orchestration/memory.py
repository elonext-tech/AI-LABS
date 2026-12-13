"""Private event log, crash-safe locking and JSON exports."""
import json
import os
import re
import sqlite3
import tempfile
from contextlib import contextmanager, closing
from datetime import datetime, timezone
from pathlib import Path


def encode(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, allow_nan=False)


@contextmanager
def exclusive(path):
    """Advisory process lock. The OS releases it on exit, including a crash."""
    with path.open('a+b') as file:
        try:
            if os.name == 'nt':
                import msvcrt
                if file.tell() == 0:
                    file.write(b'x')
                    file.flush()
                file.seek(0)
                msvcrt.locking(file.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(file.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise RuntimeError('Task or target already locked') from exc
        yield


class Journal:
    def __init__(self, directory, task_id):
        if not re.fullmatch('[A-Za-z0-9_-]{1,64}', task_id):
            raise ValueError('Invalid task ID')
        self.directory = Path(directory).resolve() / task_id
        for parent in (self.directory, *self.directory.parents):
            if (parent/'.git').is_file() or (parent/'.git'/'HEAD').is_file() or ((parent/'HEAD').is_file() and (parent/'objects').is_dir()):
                raise ValueError('Private storage must be outside all Git repositories')
        self.db = self.directory / 'events.sqlite'
        self.task_id = task_id
        if self.directory.is_symlink():
            raise ValueError('Symlink task directory')

    def init(self, spec):
        self.directory.mkdir(mode=0o700, parents=True, exist_ok=False)
        with closing(sqlite3.connect(self.db)) as db, db:
            db.executescript("""
                CREATE TABLE mission(spec TEXT NOT NULL);
                CREATE TRIGGER locked BEFORE UPDATE ON mission
                BEGIN SELECT RAISE(ABORT,'immutable mission'); END;
                CREATE TRIGGER protected BEFORE DELETE ON mission
                BEGIN SELECT RAISE(ABORT,'immutable mission'); END;
                CREATE TABLE events(id INTEGER PRIMARY KEY, checkpoint TEXT NOT NULL);
                CREATE TABLE controls(name TEXT PRIMARY KEY, value TEXT);
            """)
            db.execute('INSERT INTO mission VALUES (?)', (encode(spec),))

    @contextmanager
    def connect(self):
        if not self.db.is_file():
            raise ValueError('Unknown task')
        with closing(sqlite3.connect(self.db, timeout=5)) as db, db:
            yield db

    def load(self):
        with self.connect() as db:
            record = db.execute('SELECT checkpoint FROM events ORDER BY id DESC LIMIT 1').fetchone()
            if not record:
                raise RuntimeError('Missing checkpoint')
            return json.loads(record[0])

    def save(self, state, event, **changes):
        state.update(changes, event=event, checkpoint=datetime.now(timezone.utc).isoformat())
        payload = encode(state)
        with self.connect() as db:
            spec = db.execute('SELECT spec FROM mission').fetchone()[0]
            if encode(state['mission']) != spec:
                raise ValueError('Mission changed')
            db.execute('INSERT INTO events(checkpoint) VALUES (?)', (payload,))
        with tempfile.NamedTemporaryFile(dir=self.directory, mode='w', encoding='utf-8', delete=False) as fp:
            fp.write(payload)
            fp.flush()
            os.fsync(fp.fileno())
        os.replace(fp.name, self.directory / 'checkpoint.json')

    def flag(self, key, *value):
        with self.connect() as db:
            if value:
                db.execute('INSERT OR REPLACE INTO controls VALUES (?,?)', (key, value[0]))
            row = db.execute('SELECT value FROM controls WHERE name=?', (key,)).fetchone()
            return row[0] if row else None
