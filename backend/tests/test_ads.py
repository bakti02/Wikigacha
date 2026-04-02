from app.services.ad_manager import AdManager


class FakeRedis:
    def __init__(self):
        self.data = {}

    def get(self, key):
        return self.data.get(key)

    def setex(self, key, _exp, val):
        self.data[key] = val

    def incr(self, key):
        self.data[key] = str(int(self.data.get(key, 0)) + 1)

    def expire(self, _key, _ttl):
        return True


def test_reward_ad_daily_limit():
    manager = AdManager()
    manager.redis = FakeRedis()
    uid = 'u1'

    for _ in range(10):
        assert manager.can_show_ad(uid, 'reward')
        manager.record_ad_view(uid, 'reward')
        manager.redis.data[f'ad:last:{uid}'] = '2000-01-01T00:00:00'

    assert not manager.can_show_ad(uid, 'reward')
