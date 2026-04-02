from __future__ import annotations

from datetime import datetime, timedelta
import json
import random
import urllib.parse

import httpx
import redis

from app.core.config import settings


class WikipediaService:
    def __init__(self):
        self.client = httpx.AsyncClient(timeout=20)
        self.redis = redis.from_url(settings.redis_url, decode_responses=True)

    async def random_article(self) -> dict:
        lang = settings.wiki_language
        cache_key = f'wiki:random:{lang}'
        cached = self.redis.get(cache_key)
        if cached:
            pool = json.loads(cached)
            return random.choice(pool)

        params = {
            'action': 'query',
            'format': 'json',
            'generator': 'random',
            'grnnamespace': 0,
            'grnlimit': 20,
            'prop': 'info',
            'inprop': 'url',
        }
        res = await self.client.get(settings.wikipedia_api_url, params=params)
        res.raise_for_status()
        pages = list(res.json().get('query', {}).get('pages', {}).values())
        article_pool = [
            {
                'title': p['title'],
                'fullurl': p.get('fullurl') or f"https://{lang}.wikipedia.org/wiki/{urllib.parse.quote(p['title'].replace(' ', '_'))}",
                'length': p.get('length', 1000),
            }
            for p in pages
        ]
        self.redis.setex(cache_key, 600, json.dumps(article_pool))
        return random.choice(article_pool)

    async def last_30d_pageviews(self, title: str) -> int:
        project = f"{settings.wiki_language}.wikipedia"
        encoded_title = urllib.parse.quote(title, safe='')
        end = datetime.utcnow().date() - timedelta(days=1)
        start = end - timedelta(days=29)
        path = f"/metrics/pageviews/per-article/{project}/all-access/user/{encoded_title}/daily/{start.strftime('%Y%m%d')}/{end.strftime('%Y%m%d')}"
        cache_key = f'wiki:views:{project}:{encoded_title}:{start}:{end}'
        cached = self.redis.get(cache_key)
        if cached:
            return int(cached)

        res = await self.client.get(f"{settings.wikimedia_api_url}{path}")
        if res.status_code != 200:
            return 100
        total = sum(x.get('views', 0) for x in res.json().get('items', []))
        self.redis.setex(cache_key, 21600, total)
        return max(total, 1)
