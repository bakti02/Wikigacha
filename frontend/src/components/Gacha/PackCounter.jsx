import { useGameStore } from '../../store/gameStore';

export function PackCounter() {
  const { packs, pityCounter } = useGameStore();
  return <div className="text-sm">Pack: {packs} | Pity: {pityCounter}/10</div>;
}
