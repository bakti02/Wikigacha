export function CardGrid({ items }) { return <div className='grid grid-cols-2 gap-2'>{items.map((i)=> <div key={i.card_id}>{i.title} ({i.rarity})</div>)}</div>; }
