export function CardDetail({ card }) { if(!card) return null; return <a href={card.article_url} target='_blank'>{card.title}</a>; }
