import { useEffect, useState } from 'react';
import { CardGrid } from '../components/Collection/CardGrid';
import { FilterBar } from '../components/Collection/FilterBar';

export function CollectionPage(){
  const [items, setItems] = useState([]); const [rarity, setRarity] = useState('');
  useEffect(()=>{ fetch(`/api/collection${rarity ? `?rarity=${rarity}`:''}`).then(r=>r.json()).then(d=>setItems(d.items||[])); },[rarity]);
  return <div className='p-4'><FilterBar rarity={rarity} onChange={setRarity} /><CardGrid items={items} /></div>;
}
