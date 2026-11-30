import { z } from "zod";

const userGroups = ["Giáo viên", "Học sinh", "Sinh viên", "Phụ huynh", "Người dùng khác"] as const;
const usageDurations = [
  "Đây là lần đầu tiên.",
  "Dưới 1 tuần.",
  "Từ 1 tuần đến 1 tháng.",
  "Từ 1–3 tháng.",
  "Trên 3 tháng.",
] as const;
const discoverySources = [
  "Facebook / Mạng xã hội.",
  "Bạn bè, người quen giới thiệu.",
  "Google / Công cụ tìm kiếm.",
  "Website chính thức.",
  "Khác.",
] as const;
const featureChoices = [
  "Quản lý dự án.",
  "Trình chỉnh sửa trò chơi (Visual Editor).",
  "Tạo câu hỏi và nội dung trò chơi.",
  "Xem trước trò chơi (Preview).",
  "Xuất trò chơi HTML5.",
  "Tích hợp PowerPoint.",
  "Tính năng AI hỗ trợ tạo nội dung.",
  "Khác.",
] as const;
const futureFeatures = [
  "Thêm tính năng quản lý dự án khi xuất bản.",
  "Thêm nhiều thể loại trò chơi.",
  "Thêm hiệu ứng và hoạt ảnh.",
  "Thêm thư viện hình ảnh, âm thanh.",
  "Cải thiện AI tạo nội dung.",
  "AI tạo trò chơi hoàn chỉnh từ mô tả.",
  "Hỗ trợ nhiều ngôn ngữ.",
  "Tăng khả năng tùy chỉnh giao diện trò chơi.",
  "Cải thiện tích hợp PowerPoint.",
  "Hỗ trợ chia sẻ trò chơi trực tuyến.",
  "Khác.",
] as const;

const optionalText = z.string().trim().max(1000, "Tối đa 1.000 ký tự.").default("");
export const OTHER_OPTION = "Khác.";
/** Questions with a "Khác." choice and the field holding the user's own answer. */
export const otherDetailFields = { q3: "q3Other", q9: "q9Other", q10: "q10Other", q21: "q21Other" } as const;

export const surveySubmissionSchema = z.object({
  q1: z.enum(userGroups),
  q2: z.enum(usageDurations),
  q3: z.enum(discoverySources),
  q4: z.number().int().min(1).max(5),
  q5: z.enum(["Rất dễ.", "Khá dễ.", "Bình thường.", "Khá khó.", "Rất khó."]),
  q6: z.enum(["Rất tốt.", "Tốt.", "Bình thường.", "Chậm.", "Rất chậm."]),
  q7: z.enum([
    "Không gặp lỗi.",
    "Có, nhưng không đáng kể.",
    "Có một số lỗi gây ảnh hưởng đến trải nghiệm.",
    "Thường xuyên gặp lỗi.",
  ]),
  q8: z.string().trim().max(1000, "Tối đa 1.000 ký tự.").default(""),
  q9: z.array(z.enum(featureChoices)).min(1, "Chọn ít nhất một tính năng."),
  q10: z.enum(featureChoices),
  q11: optionalText,
  q12: z.enum(["Rất dễ.", "Dễ.", "Bình thường.", "Khó.", "Rất khó.", "Chưa sử dụng."]),
  q13: z.enum(["Rất hài lòng.", "Hài lòng.", "Bình thường.", "Không hài lòng.", "Rất không hài lòng."]),
  q14: z.enum(["Rất tốt.", "Khá tốt.", "Bình thường.", "Chưa tốt.", "Chưa sử dụng."]),
  q15: z.enum([
    "Tiết kiệm rất nhiều.",
    "Có tiết kiệm.",
    "Không thay đổi nhiều.",
    "Tốn thời gian hơn.",
    "Chưa thể đánh giá.",
  ]),
  q16: z.enum(["Rất đồng ý.", "Đồng ý.", "Trung lập.", "Không đồng ý.", "Rất không đồng ý."]),
  q17: z.enum([
    "Có, hoàn toàn tự làm được.",
    "Có, nhưng cần tham khảo hướng dẫn.",
    "Cần người khác hỗ trợ.",
    "Chưa thể thực hiện.",
  ]),
  q18: z.number().int().min(1).max(5),
  q19: z.number().int().min(0).max(10),
  q20: optionalText,
  q21: z.array(z.enum(futureFeatures)).min(1, "Chọn ít nhất một đề xuất."),
  q22: optionalText,
  q23: optionalText,
  q24: optionalText,
  q25: optionalText,
  q3Other: optionalText,
  q9Other: optionalText,
  q10Other: optionalText,
  q21Other: optionalText,
}).superRefine((data, ctx) => {
  for (const [field, detail] of Object.entries(otherDetailFields) as [keyof typeof otherDetailFields, (typeof otherDetailFields)[keyof typeof otherDetailFields]][]) {
    const value = data[field];
    const picked = Array.isArray(value) ? (value as string[]).includes(OTHER_OPTION) : value === OTHER_OPTION;
    if (picked && !data[detail]?.trim()) ctx.addIssue({ code: "custom", path: [field], message: "Vui lòng ghi rõ lựa chọn “Khác” là gì." });
  }
});

export type SurveySubmission = z.input<typeof surveySubmissionSchema>;
export type SurveyField = keyof SurveySubmission;
export type SurveyAnswerValue = string | number | string[] | undefined;

export interface SurveyScale {
  min: number;
  max: number;
  leftLabel: string;
  rightLabel: string;
}

export interface SurveyQuestion {
  id: SurveyField;
  number: number;
  prompt: string;
  type: "single" | "multiple" | "textarea" | "scale";
  options?: readonly string[];
  optional?: boolean;
  scale?: SurveyScale;
}

export interface SurveySection {
  id: string;
  title: string;
  questions: SurveyQuestion[];
}

export const surveySections: SurveySection[] = [
  {
    id: "user-info",
    title: "Phần 1. Thông tin người dùng",
    questions: [
      { id: "q1", number: 1, prompt: "Bạn thuộc nhóm người dùng nào?", type: "single", options: userGroups },
      { id: "q2", number: 2, prompt: "Bạn đã sử dụng EduPlay Studio trong bao lâu?", type: "single", options: usageDurations },
      { id: "q3", number: 3, prompt: "Bạn biết đến EduPlay Studio thông qua đâu?", type: "single", options: discoverySources },
    ],
  },
  {
    id: "experience",
    title: "Phần 2. Trải nghiệm sử dụng",
    questions: [
      { id: "q4", number: 4, prompt: "Bạn đánh giá giao diện của EduPlay Studio như thế nào?", type: "scale", scale: { min: 1, max: 5, leftLabel: "Rất không hài lòng", rightLabel: "Rất hài lòng" } },
      { id: "q5", number: 5, prompt: "Bạn có dễ dàng làm quen và sử dụng các chức năng của phần mềm không?", type: "single", options: ["Rất dễ.", "Khá dễ.", "Bình thường.", "Khá khó.", "Rất khó."] },
      { id: "q6", number: 6, prompt: "Tốc độ hoạt động của phần mềm có đáp ứng mong đợi của bạn không?", type: "single", options: ["Rất tốt.", "Tốt.", "Bình thường.", "Chậm.", "Rất chậm."] },
      { id: "q7", number: 7, prompt: "Bạn có gặp lỗi hoặc sự cố trong quá trình sử dụng không?", type: "single", options: ["Không gặp lỗi.", "Có, nhưng không đáng kể.", "Có một số lỗi gây ảnh hưởng đến trải nghiệm.", "Thường xuyên gặp lỗi."] },
      { id: "q8", number: 8, prompt: "Nếu có lỗi, vui lòng mô tả lỗi bạn gặp phải.", type: "textarea", optional: true },
    ],
  },
  {
    id: "features",
    title: "Phần 3. Đánh giá tính năng",
    questions: [
      { id: "q9", number: 9, prompt: "Bạn đã sử dụng những tính năng nào của EduPlay Studio?", type: "multiple", options: featureChoices },
      { id: "q10", number: 10, prompt: "Tính năng nào bạn yêu thích nhất?", type: "single", options: featureChoices },
      { id: "q11", number: 11, prompt: "Tính năng nào bạn cảm thấy hữu ích nhất trong công việc hoặc học tập?", type: "textarea" },
      { id: "q12", number: 12, prompt: "Bạn đánh giá mức độ dễ sử dụng của trình chỉnh sửa trò chơi như thế nào?", type: "single", options: ["Rất dễ.", "Dễ.", "Bình thường.", "Khó.", "Rất khó.", "Chưa sử dụng."] },
      { id: "q13", number: 13, prompt: "Bạn có hài lòng với các trò chơi có sẵn trong EduPlay Studio không?", type: "single", options: ["Rất hài lòng.", "Hài lòng.", "Bình thường.", "Không hài lòng.", "Rất không hài lòng."] },
      { id: "q14", number: 14, prompt: "Tính năng AI có đáp ứng được nhu cầu của bạn không?", type: "single", options: ["Rất tốt.", "Khá tốt.", "Bình thường.", "Chưa tốt.", "Chưa sử dụng."] },
    ],
  },
  {
    id: "effectiveness",
    title: "Phần 4. Hiệu quả sử dụng",
    questions: [
      { id: "q15", number: 15, prompt: "EduPlay Studio có giúp bạn tiết kiệm thời gian tạo trò chơi giáo dục không?", type: "single", options: ["Tiết kiệm rất nhiều.", "Có tiết kiệm.", "Không thay đổi nhiều.", "Tốn thời gian hơn.", "Chưa thể đánh giá."] },
      { id: "q16", number: 16, prompt: "Bạn có cảm thấy trò chơi được tạo bằng EduPlay Studio giúp việc học tập hoặc giảng dạy trở nên thú vị hơn không?", type: "single", options: ["Rất đồng ý.", "Đồng ý.", "Trung lập.", "Không đồng ý.", "Rất không đồng ý."] },
      { id: "q17", number: 17, prompt: "Bạn có thể tự tạo một trò chơi hoàn chỉnh bằng EduPlay Studio mà không cần nhiều sự trợ giúp không?", type: "single", options: ["Có, hoàn toàn tự làm được.", "Có, nhưng cần tham khảo hướng dẫn.", "Cần người khác hỗ trợ.", "Chưa thể thực hiện."] },
    ],
  },
  {
    id: "satisfaction",
    title: "Phần 5. Mức độ hài lòng",
    questions: [
      { id: "q18", number: 18, prompt: "Nhìn chung, bạn hài lòng với EduPlay Studio ở mức độ nào?", type: "scale", scale: { min: 1, max: 5, leftLabel: "Rất không hài lòng", rightLabel: "Rất hài lòng" } },
      { id: "q19", number: 19, prompt: "Bạn có sẵn sàng giới thiệu EduPlay Studio cho bạn bè, đồng nghiệp hoặc giáo viên khác không?", type: "scale", scale: { min: 0, max: 10, leftLabel: "Không bao giờ", rightLabel: "Chắc chắn sẽ giới thiệu" } },
      { id: "q20", number: 20, prompt: "Theo bạn, EduPlay Studio có điểm mạnh nổi bật nào so với những công cụ tạo trò chơi giáo dục khác?", type: "textarea" },
    ],
  },
  {
    id: "suggestions",
    title: "Phần 6. Đề xuất phát triển",
    questions: [
      { id: "q21", number: 21, prompt: "Bạn mong muốn EduPlay Studio bổ sung tính năng nào trong tương lai?", type: "multiple", options: futureFeatures },
      { id: "q22", number: 22, prompt: "Có tính năng nào bạn mong muốn nhưng hiện tại EduPlay Studio chưa hỗ trợ không?", type: "textarea" },
      { id: "q23", number: 23, prompt: "Bạn muốn thay đổi hoặc cải thiện điều gì nhất trong phần mềm?", type: "textarea" },
    ],
  },
  {
    id: "final-thoughts",
    title: "Phần 7. Ý kiến cuối cùng",
    questions: [
      { id: "q24", number: 24, prompt: "Điều gì khiến bạn muốn tiếp tục sử dụng EduPlay Studio?", type: "textarea" },
      { id: "q25", number: 25, prompt: "Bạn có góp ý nào khác dành cho đội ngũ phát triển EduPlay Studio không?", type: "textarea" },
    ],
  },
];

export const openResponseFields: SurveyField[] = ["q8", "q11", "q20", "q22", "q23", "q24", "q25"];

export interface SurveySummary {
  totalResponses: number;
  distributions: Record<string, Record<string, number>>;
  averages: Record<string, number>;
  writtenResponseCounts: Record<string, number>;
}

export const surveySummarySchema: z.ZodType<SurveySummary> = z.object({
  totalResponses: z.number().int().nonnegative(),
  distributions: z.record(z.string(), z.record(z.string(), z.number().int().nonnegative())),
  averages: z.record(z.string(), z.number()),
  writtenResponseCounts: z.record(z.string(), z.number().int().nonnegative()),
});