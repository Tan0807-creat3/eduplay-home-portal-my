import { describe, expect, it } from 'vitest';
import { distributionRows, getSurveyMetrics } from '@/lib/survey-results';
import { surveySummarySchema } from '@/lib/survey-schema';

describe('Public survey aggregates', () => {
  it('computes satisfaction from ratings 4–5 and NPS from 9–10 minus 0–6', () => {
    expect(getSurveyMetrics({ totalResponses: 10, distributions: { q18: { '1': 2, '3': 1, '4': 3, '5': 4 }, q19: { '5': 2, '7': 3, '9': 3, '10': 2 } }, averages: {}, writtenResponseCounts: {} })).toEqual({ satisfaction: 70, nps: 30 });
  });
  it('does not present nonexistent results as zero ratings', () => {
    expect(getSurveyMetrics({ totalResponses: 0, distributions: {}, averages: {}, writtenResponseCounts: {} })).toEqual({ satisfaction: null, nps: null });
  });
  it('allows multiple choice totals above 100 percent using respondents as the denominator', () => {
    expect(distributionRows({ a: 2, b: 2 }, 2)).toEqual([{ label: 'a', count: 2, percentage: 100 }, { label: 'b', count: 2, percentage: 100 }]);
  });
  it('public summary strips raw responses and private written answers', () => {
    const publicData = surveySummarySchema.parse({ totalResponses: 1, distributions: {}, averages: {}, writtenResponseCounts: { q25: 1 }, answers: { q25: 'private' }, responses: [{ q25: 'private' }] });
    expect(publicData).not.toHaveProperty('answers');
    expect(publicData).not.toHaveProperty('responses');
    expect(publicData.writtenResponseCounts['q25']).toBe(1);
  });
});