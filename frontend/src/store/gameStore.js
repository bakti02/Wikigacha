import { create } from 'zustand';

export const useGameStore = create((set) => ({
  packs: 10,
  cards: [],
  pityCounter: 0,
  adWatchedToday: 0,
  addCards: (newCards) => set((s) => ({ cards: [...newCards, ...s.cards] })),
  setPacks: (packs) => set({ packs }),
  setPityCounter: (pityCounter) => set({ pityCounter }),
  incrementAdMission: () => set((s) => ({ adWatchedToday: s.adWatchedToday + 1 })),
}));
