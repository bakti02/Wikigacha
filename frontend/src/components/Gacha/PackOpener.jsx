import { useState } from 'react';
import { useGacha } from '../../hooks/useGacha';
import { CardFlip } from './CardFlip';
import { PackCounter } from './PackCounter';
import { RewardAd } from '../Ads/RewardAd';
import { useGameStore } from '../../store/gameStore';

export function PackOpener() {
  const [cards, setCards] = useState([]);
  const { openPack } = useGacha();
  const { packs, setPacks } = useGameStore();

  const onOpen = async () => {
    const data = await openPack();
    setCards(data.cards);
  };

  return (
    <div className="space-y-4">
      <PackCounter />
      <button className="px-4 py-2 bg-indigo-600 text-white rounded" onClick={onOpen}>Open Pack (5 cards)</button>
      <RewardAd onReward={(amount) => setPacks(packs + amount)} />
      <div className="grid grid-cols-1 md:grid-cols-3 gap-3">{cards.map((c) => <CardFlip key={c.id} card={c} />)}</div>
    </div>
  );
}
