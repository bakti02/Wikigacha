from __future__ import annotations

from datetime import datetime
import redis

from app.core.config import settings


class AdManager:
    def __init__(self):
        self.redis = redis.from_url(settings.redis_url, decode_responses=True)

    def can_show_ad(self, user_id: str, ad_type: str, min_interval_sec: int = 20) -> bool:
        last = self.redis.get(f'ad:last:{user_id}')
        if last:
            elapsed = (datetime.utcnow() - datetime.fromisoformat(last)).total_seconds()
            if elapsed < min_interval_sec:
                return False

        if ad_type == 'interstitial':
            shown = int(self.redis.get(f'ad:count:interstitial:{user_id}') or 0)
            if shown >= 30:
                return False
        if ad_type == 'reward':
            daily = int(self.redis.get(f'ad:count:reward:{user_id}') or 0)
            if daily >= 10:
                return False
        return True

    def record_ad_view(self, user_id: str, ad_type: str) -> None:
        self.redis.setex(f'ad:last:{user_id}', 60, datetime.utcnow().isoformat())
        bucket = f'ad:count:{ad_type}:{user_id}'
        self.redis.incr(bucket)
        self.redis.expire(bucket, 86400)
