import { useGameStore } from '../store/gameStore';

export function useGacha() {
  const { addCards, setPacks, setPityCounter } = useGameStore();

  async function openPack() {
    const res = await fetch('/api/gacha/open', { method: 'POST' });
    const data = await res.json();
    addCards(data.cards);
    setPacks(data.packs_remaining);
    setPityCounter(data.pity_counter);
    return data;
  }

  return { openPack };
}
