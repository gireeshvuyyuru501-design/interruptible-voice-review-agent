import asyncio
import gc
import shutil
import sqlite3
import tempfile
from pathlib import Path

async def stream(spoken, first_chunk):
    for text in ['Checking your payment.', 'The lookup is still running.']:
        await asyncio.sleep(.01)
        spoken.append(text)
        print('Agent:', text)
        first_chunk.set()

def handoff(db, session):
    with sqlite3.connect(db) as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS cases(session TEXT PRIMARY KEY, reason TEXT)')
        conn.execute('INSERT OR IGNORE INTO cases VALUES (?, ?)', (session, 'ledger timeout'))

async def demo():
    emitted = []
    first = asyncio.Event()
    task = asyncio.create_task(stream(emitted, first))
    await first.wait()
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print('Caller interrupted. Pending response chunks cancelled.')
    assert emitted == ['Checking your payment.']
    tmp = tempfile.mkdtemp()
    try:
        db = Path(tmp) / 'review.sqlite'
        handoff(db, 'DEMO-CALL-001')
        handoff(db, 'DEMO-CALL-001')
        with sqlite3.connect(db) as conn:
            rows = conn.execute('SELECT session, reason FROM cases').fetchall()
        assert rows == [('DEMO-CALL-001', 'ledger timeout')]
        print('Human review queue:', rows)
    finally:
        gc.collect()
        shutil.rmtree(tmp, ignore_errors=True)
    print('PASS: interruption stopped output and repeated timeout created one review case')

if __name__ == '__main__':
    asyncio.run(demo())
