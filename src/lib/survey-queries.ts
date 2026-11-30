import { queryOptions } from "@tanstack/react-query";
import { getSurveySummary } from "@/lib/survey.functions";

export const surveySummaryOptions = queryOptions({
  queryKey: ['survey', 'public-summary'],
  queryFn: () => getSurveySummary(),
  staleTime: 0,
});