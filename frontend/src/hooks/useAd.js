import { useState } from 'react';

export function useAd() {
  const [lastAdAt, setLastAdAt] = useState(0);

  const canShowAd = () => Date.now() - lastAdAt >= 20_000;

  const showRewardedAd = async () => {
    if (!canShowAd()) return { viewed: false, reason: 'cooldown' };
    await new Promise((r) => setTimeout(r, 1500));
    setLastAdAt(Date.now());
    return { viewed: true };
  };

  return { canShowAd, showRewardedAd };
}
