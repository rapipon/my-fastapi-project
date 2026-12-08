import os
import secrets
import sqlite3
from contextlib import contextmanager, asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl

DB = Path(os.getenv('DATA_DIR', str(Path(__file__).parent / 'data'))) / 'shorturl.db'

@contextmanager
def connect():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    try:
        with conn:
            yield conn
    finally:
        conn.close()

@asynccontextmanager
async def lifespan(app):
    DB.parent.mkdir(parents=True, exist_ok=True)
    with connect() as db:
        db.execute('CREATE TABLE IF NOT EXISTS links (short_id TEXT PRIMARY KEY, full_url TEXT NOT NULL)')
    yield

app = FastAPI(title='Short URL Service', lifespan=lifespan)

class URLInput(BaseModel):
    url: HttpUrl

@app.post('/shorten', status_code=201)
def shorten(item: URLInput, request: Request):
    with connect() as db:
        while True:
            short_id = secrets.token_hex(4)
            cur = db.execute('INSERT OR IGNORE INTO links VALUES (?, ?)', (short_id, str(item.url)))
            if cur.rowcount:
                break
    return {'short_id': short_id, 'short_url': str(request.url_for('redirect', short_id=short_id)), 'full_url': str(item.url)}

def lookup(short_id):
    with connect() as db:
        row = db.execute('SELECT * FROM links WHERE short_id=?', (short_id,)).fetchone()
        if row is None:
            raise HTTPException(404, 'Link not found')
        return dict(row)

@app.get('/stats/{short_id}')
def stats(short_id: str):
    return lookup(short_id)

@app.get('/{short_id}')
def redirect(short_id: str):
    return RedirectResponse(lookup(short_id)['full_url'], status_code=307)
