import { motion } from 'framer-motion';

export function CardFlip({ card }) {
  return (
    <motion.div
      className="rounded-xl border p-4 bg-white shadow"
      initial={{ rotateY: 90, opacity: 0 }}
      animate={{ rotateY: 0, opacity: 1 }}
      transition={{ duration: 0.35 }}
    >
      <h4 className="font-bold">{card.article_title}</h4>
      <p>{card.rarity} · ATK {card.atk} · DEF {card.defense}</p>
    </motion.div>
  );
}
