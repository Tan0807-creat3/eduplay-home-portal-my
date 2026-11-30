import { describe, expect, it } from "vitest";

import { surveySections, surveySubmissionSchema, type SurveySubmission } from "@/lib/survey-schema";

function validSurvey(): SurveySubmission {
  return {
    q1: "Giáo viên",
    q2: "Đây là lần đầu tiên.",
    q3: "Website chính thức.",
    q4: 3,
    q5: "Bình thường.",
    q6: "Tốt.",
    q7: "Không gặp lỗi.",
    q8: "",
    q9: ["Quản lý dự án."],
    q10: "Quản lý dự án.",
    q11: "Tiết kiệm thời gian soạn trò chơi.",
    q12: "Dễ.",
    q13: "Hài lòng.",
    q14: "Khá tốt.",
    q15: "Có tiết kiệm.",
    q16: "Đồng ý.",
    q17: "Có, nhưng cần tham khảo hướng dẫn.",
    q18: 4,
    q19: 8,
    q20: "Dễ dùng cho giờ học.",
    q21: ["Thêm nhiều thể loại trò chơi."],
    q22: "Mong có thêm mẫu trò chơi.",
    q23: "Cải thiện tốc độ tải.",
    q24: "Các trò chơi hữu ích.",
    q25: "Cảm ơn đội ngũ phát triển.",
  };
}

describe("EduPlay Studio survey validation", () => {
  it("has the requested 25 distinct questions across seven sections", () => {
    expect(surveySections).toHaveLength(7);
    const questions = surveySections.flatMap(s => s.questions);
    expect(questions).toHaveLength(25);
    expect(new Set(questions.map(q => q.id)).size).toBe(25);
  });
  it("requires at least one used feature for the multiple-choice feature question", () => {
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q9: [] }).success).toBe(false);
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q9: ['Quản lý dự án.', 'Tích hợp PowerPoint.'] }).success).toBe(true);
  });
  it("requires at least one future feature proposal", () => {
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q21: [] }).success).toBe(false);
  });
  it("keeps the interface rating on the requested 1–5 scale", () => {
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q4: 1 }).success).toBe(true);
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q4: 5 }).success).toBe(true);
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q4: 0 }).success).toBe(false);
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q4: 6 }).success).toBe(false);
  });

  it("keeps the overall satisfaction rating on the requested 1–5 scale", () => {
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q18: 1 }).success).toBe(true);
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q18: 5 }).success).toBe(true);
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q18: 0 }).success).toBe(false);
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q18: 6 }).success).toBe(false);
  });

  it("accepts recommendation scores from 0 through 10 and rejects outside values", () => {
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q19: 0 }).success).toBe(true);
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q19: 10 }).success).toBe(true);
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q19: -1 }).success).toBe(false);
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q19: 11 }).success).toBe(false);
  });

  it("lets written answers be left empty", () => {
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q11: "", q20: "", q22: "", q23: "", q24: "", q25: "" }).success).toBe(true);
  });
  it("requires a description when 'Khác.' is chosen", () => {
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q3: "Khác." }).success).toBe(false);
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q3: "Khác.", q3Other: "Zalo" }).success).toBe(true);
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q21: ["Khác."] }).success).toBe(false);
    expect(surveySubmissionSchema.safeParse({ ...validSurvey(), q10: "Khác.", q10Other: "Xuất video" }).success).toBe(true);
  });
  it("allows the optional error description to be omitted", () => {
    const answers = validSurvey();
    const { q8: _optionalErrorDetails, ...withoutOptionalDetails } = answers;

    expect(surveySubmissionSchema.safeParse(withoutOptionalDetails).success).toBe(true);
  });
});