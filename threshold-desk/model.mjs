export function evaluate(samples, threshold) {
  const counts = { hits: 0, misses: 0, falseAlarms: 0, correctRejects: 0 };
  for (const [score, defect] of samples) {
    if (!Number.isFinite(score) || score < 0 || score > 1) throw Error("Invalid score");
    const predicted = score >= threshold;
    const key = defect ? (predicted ? "hits" : "misses")
                       : (predicted ? "falseAlarms" : "correctRejects");
    counts[key]++;
  }
  return counts;
}
