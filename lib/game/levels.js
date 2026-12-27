// How hard it is. The enemy always has its real count. The player has it too on the hardest level, and more units on the others: `more` is the
// share that comes on top, taken evenly from the battle's own list, so that the army keeps its make-up. Experience and strength stay as they were.
// A battle or campaign without a level was begun before there were any, with the real count.
export const LEVELS = {
  easy: { name: 'Easy', more: 0.5, text: 'You have half as many units again as there really were.' },
  normal: { name: 'Normal', more: 0.25, text: 'You have a quarter more units than there really were.' },
  hard: { name: 'Hard', more: 0, text: 'You have what was really there, and so has the enemy.' },
};
export const levelOf = (q) => (Object.hasOwn(LEVELS, q?.level ?? '') ? q.level : 'hard');

// which entries of a list of units come twice
export function doubled(list, level, may = () => true) {
  const can = list.filter(may), n = Math.round(can.length * LEVELS[level].more);
  return Array.from({ length: n }, (_, i) => can[Math.floor((i + 0.5) * can.length / n)]);
}
