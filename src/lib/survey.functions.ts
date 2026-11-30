import { createServerFn } from "@tanstack/react-start";
import { createClient } from "@supabase/supabase-js";
import type { Database } from "@/integrations/supabase/types";

import {
  surveySubmissionSchema,
  surveySummarySchema,
  type SurveySummary,
} from "@/lib/survey-schema";

export const submitSurvey = createServerFn({ method: "POST" })
  .inputValidator((input) => surveySubmissionSchema.parse(input))
  .handler(async ({ data }) => {
    const { supabaseAdmin } = await import("@/integrations/supabase/client.server");
    const { error } = await supabaseAdmin.from("survey_responses").insert({ answers: data });

    if (error) {
      throw new Error("Không thể lưu khảo sát. Vui lòng thử lại sau.");
    }

    return { submitted: true };
  });

export const getSurveySummary = createServerFn({ method: "GET" }).handler(async (): Promise<SurveySummary> => {
  const url = process.env['SUPABASE_URL'];
  const key = process.env['SUPABASE_PUBLISHABLE_KEY'];
  if (!url || !key) throw new Error("Chưa thể tải số liệu khảo sát. Vui lòng thử lại sau.");
  const publicClient = createClient<Database>(url, key, {
    auth: { persistSession: false, autoRefreshToken: false },
    global: { fetch: (input, init) => {
      const headers = new Headers(init?.headers);
      if (key.startsWith('sb_') && headers.get('Authorization') === `Bearer ${key}`) headers.delete('Authorization');
      headers.set('apikey', key);
      return fetch(input, { ...init, headers });
    } },
  });
  const { data, error } = await publicClient.rpc("get_survey_public_summary");

  if (error || data == null) {
    throw new Error("Chưa thể tải số liệu khảo sát. Vui lòng thử lại sau.");
  }

  return surveySummarySchema.parse(data);
});