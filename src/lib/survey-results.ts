import type { SurveySummary } from "@/lib/survey-schema";

export function getSurveyMetrics(summary: SurveySummary) {
  const ratings = summary.distributions['q18'] ?? {};
  const recommendations = summary.distributions['q19'] ?? {};
  const ratingTotal = Object.values(ratings).reduce((sum, count) => sum + count, 0);
  const recommendationTotal = Object.values(recommendations).reduce((sum, count) => sum + count, 0);
  const satisfied = (ratings['4'] ?? 0) + (ratings['5'] ?? 0);
  let promoters = 0;
  let detractors = 0;
  for (const [score, count] of Object.entries(recommendations)) {
    if (Number(score) >= 9) promoters += count;
    if (Number(score) <= 6) detractors += count;
  }
  return {
    satisfaction: ratingTotal ? Math.round(satisfied / ratingTotal * 100) : null,
    nps: recommendationTotal ? Math.round((promoters - detractors) / recommendationTotal * 100) : null,
  };
}

export function distributionRows(distribution: Record<string, number>, totalResponses: number) {
  return Object.entries(distribution).sort((a, b) => b[1] - a[1]).map(([label, count]) => ({
    label, count, percentage: totalResponses ? Math.round(count / totalResponses * 100) : 0,
  }));
}