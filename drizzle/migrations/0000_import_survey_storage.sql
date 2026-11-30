CREATE TABLE public.survey_responses (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  answers jsonb NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT survey_responses_answers_object CHECK (jsonb_typeof(answers) = 'object')
);
GRANT ALL ON public.survey_responses TO service_role;
ALTER TABLE public.survey_responses ENABLE ROW LEVEL SECURITY;
CREATE OR REPLACE FUNCTION public.get_survey_public_summary()
RETURNS jsonb LANGUAGE sql STABLE SECURITY DEFINER SET search_path = '' AS $$
  WITH response_answers AS (
    SELECT entry.key AS question_id, entry.value AS answer
    FROM public.survey_responses AS response
    CROSS JOIN LATERAL jsonb_each(response.answers) AS entry
  ), answer_items AS (
    SELECT response_answers.question_id, item.value #>> '{}' AS answer_label
    FROM response_answers
    CROSS JOIN LATERAL jsonb_array_elements(
      CASE WHEN jsonb_typeof(response_answers.answer) = 'array' THEN response_answers.answer ELSE jsonb_build_array(response_answers.answer) END
    ) AS item(value)
    WHERE response_answers.question_id NOT IN ('q8', 'q11', 'q20', 'q22', 'q23', 'q24', 'q25') AND item.value <> '""'::jsonb
  ), grouped_options AS (
    SELECT question_id, answer_label, count(*)::integer AS answer_count FROM answer_items GROUP BY question_id, answer_label
  ), question_distributions AS (
    SELECT question_id, jsonb_object_agg(answer_label, answer_count) AS options FROM grouped_options GROUP BY question_id
  ), question_averages AS (
    SELECT question_id, round(avg((answer #>> '{}')::numeric), 1) AS score FROM response_answers
    WHERE question_id IN ('q4', 'q18', 'q19') AND jsonb_typeof(answer) = 'number' GROUP BY question_id
  ), written_counts AS (
    SELECT question_id, count(*)::integer AS response_count FROM response_answers
    WHERE question_id IN ('q8', 'q11', 'q20', 'q22', 'q23', 'q24', 'q25') AND jsonb_typeof(answer) = 'string' AND btrim(answer #>> '{}') <> '' GROUP BY question_id
  )
  SELECT jsonb_build_object(
    'totalResponses', (SELECT count(*) FROM public.survey_responses),
    'distributions', COALESCE((SELECT jsonb_object_agg(question_id, options) FROM question_distributions), '{}'::jsonb),
    'averages', COALESCE((SELECT jsonb_object_agg(question_id, score) FROM question_averages), '{}'::jsonb),
    'writtenResponseCounts', COALESCE((SELECT jsonb_object_agg(question_id, response_count) FROM written_counts), '{}'::jsonb)
  );
$$;
REVOKE ALL ON FUNCTION public.get_survey_public_summary() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.get_survey_public_summary() TO anon, authenticated, service_role;