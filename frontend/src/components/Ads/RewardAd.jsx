import { useEffect, useState } from 'react';
import { useAd } from '../../hooks/useAd';

export function RewardAd({ onReward, adType = 'reward', rewardAmount = 1, rewardType = 'pack' }) {
  const [cooldown, setCooldown] = useState(0);
  const { showRewardedAd } = useAd();

  useEffect(() => {
    const timer = setInterval(() => setCooldown((v) => Math.max(v - 1, 0)), 1000);
    return () => clearInterval(timer);
  }, []);

  const handleWatchAd = async () => {
    if (cooldown > 0) return;
    const result = await showRewardedAd();
    if (!result.viewed) return;

    await fetch('/api/ads/reward', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ad_type: adType, reward_type: rewardType, reward_amount: rewardAmount }),
    });
    setCooldown(20);
    onReward(rewardAmount);
  };

  return (
    <button onClick={handleWatchAd} disabled={cooldown > 0} className="px-3 py-2 rounded bg-yellow-500 text-white">
      {cooldown > 0 ? `Tunggu ${cooldown}s` : `🎬 +${rewardAmount} Pack`}
    </button>
  );
}
