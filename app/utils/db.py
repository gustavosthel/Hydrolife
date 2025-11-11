import asyncpg
import os
from typing import Optional

_pool: Optional[asyncpg.pool.Pool] = None

async def init_pool():
    global _pool
    dsn = os.getenv('DATABASE_URL', 'postgresql://postgres:postgres@localhost:5432/hydrolife')
    _pool = await asyncpg.create_pool(dsn=dsn, min_size=1, max_size=5)
    return _pool

async def get_pool():
    global _pool
    if _pool is None:
        await init_pool()
    return _pool

async def fetch(query: str, *args):
    pool = await get_pool()
    async with pool.acquire() as conn:
        return await conn.fetch(query, *args)

async def fetchrow(query: str, *args):
    pool = await get_pool()
    async with pool.acquire() as conn:
        return await conn.fetchrow(query, *args)

async def execute(query: str, *args):
    pool = await get_pool()
    async with pool.acquire() as conn:
        return await conn.execute(query, *args)