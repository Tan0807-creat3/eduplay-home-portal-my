import { createFileRoute, Link } from "@tanstack/react-router";
import { useServerFn } from "@tanstack/react-start";
import { useQueryClient } from "@tanstack/react-query";
import { useRef, useState, type FormEvent } from "react";
import { ArrowLeft, ArrowRight, Check, CheckCircle2, LoaderCircle, Send } from "lucide-react";
import { Button } from "@/components/ui/button";
import { FeedbackHeader } from "@/components/feedback-header";
import { submitSurvey } from "@/lib/survey.functions";
import { OTHER_OPTION, otherDetailFields, surveySections, surveySubmissionSchema, type SurveyAnswerValue, type SurveyField, type SurveyQuestion } from "@/lib/survey-schema";

export const Route = createFileRoute('/khaosat')({
  head: () => ({ meta: [
    { title: 'Khảo sát trải nghiệm — EduPlay Studio' },
    { name: 'description', content: 'Chia sẻ trải nghiệm, mức độ hài lòng và đề xuất cải tiến EduPlay Studio qua khảo sát 25 câu hỏi.' },
    { property: 'og:title', content: 'Khảo sát trải nghiệm — EduPlay Studio' },
    { property: 'og:description', content: 'Ý kiến của bạn giúp EduPlay Studio mang đến trải nghiệm dạy và học tốt hơn.' },
    { property: 'og:type', content: 'website' }, { name: 'twitter:card', content: 'summary_large_image' },
  ] }),
  component: SurveyPage,
});

function QuestionInput({ question, value, onChange, error, otherValue, onOtherChange }: { question: SurveyQuestion; value: SurveyAnswerValue; onChange: (value: SurveyAnswerValue) => void; error?: string; otherValue?: string; onOtherChange?: (value: string) => void }) {
  const otherPicked = Array.isArray(value) ? value.includes(OTHER_OPTION) : value === OTHER_OPTION;
  const q = question;
  return <fieldset id={q.id} className="feedback-question" aria-describedby={error ? `${q.id}-error` : undefined}>
    <legend className="sr-only">{q.number}. {q.prompt}</legend>
    <div className="flex gap-3 items-start mb-4">
      <span className="text-primary text-sm font-bold pt-1 shrink-0">{String(q.number).padStart(2, '0')}</span>
      <div><h3 className="font-semibold leading-relaxed">{q.prompt}</h3><p className="text-xs text-muted-foreground mt-1">{q.type === 'textarea' ? 'Không bắt buộc' : q.type === 'multiple' ? 'Chọn nhiều đáp án' : 'Chọn một đáp án'}</p></div>
    </div>
    {q.type === 'textarea' ? <>
      <textarea aria-label={q.prompt} className="feedback-textarea" value={typeof value === 'string' ? value : ''} onChange={e => onChange(e.target.value)} maxLength={1000} aria-invalid={Boolean(error)} />
      <p className="text-xs text-muted-foreground text-right mt-1">{typeof value === 'string' ? value.length : 0}/1.000</p>
    </> : q.type === 'scale' && q.scale ? <>
      <div className="feedback-scale" data-five={q.scale.max === 5}>
        {Array.from({ length: q.scale.max - q.scale.min + 1 }, (_, i) => i + (q.scale?.min ?? 0)).map(score => <label key={score} className="feedback-option font-bold">
          <input type="radio" name={q.id} value={score} checked={value === score} onChange={() => onChange(score)} aria-label={`${score}`} />{score}
        </label>)}
      </div>
      <div className="flex justify-between gap-6 text-xs text-muted-foreground mt-3"><span>{q.scale.leftLabel}</span><span className="text-right">{q.scale.rightLabel}</span></div>
    </> : <div className="grid sm:grid-cols-2 gap-3">
      {q.options?.map(option => <label key={option} className="feedback-option text-sm">
        <input type={q.type === 'multiple' ? 'checkbox' : 'radio'} name={q.id} value={option} checked={q.type === 'multiple' ? Array.isArray(value) && value.includes(option) : value === option} onChange={() => {
          if (q.type === 'multiple') {
            const current = Array.isArray(value) ? value : [];
            onChange(current.includes(option) ? current.filter(v => v !== option) : [...current, option]);
          } else onChange(option);
        }} />
        <span>{option}</span>
      </label>)}
      {onOtherChange && otherPicked && <input type="text" aria-label={`Ghi rõ lựa chọn khác cho câu ${q.number}`} placeholder="Vui lòng ghi rõ “Khác” là gì…" className="feedback-textarea sm:col-span-2 min-h-0 py-2" maxLength={1000} value={otherValue ?? ''} onChange={e => onOtherChange(e.target.value)} />}
    </div>}
    {error && <p id={`${q.id}-error`} role="alert" className="text-sm text-destructive mt-3">{error}</p>}
  </fieldset>;
}

function SurveyPage() {
  const [step, setStep] = useState(0);
  const [answers, setAnswers] = useState<Partial<Record<SurveyField, SurveyAnswerValue>>>({});
  const [errors, setErrors] = useState<Partial<Record<SurveyField, string>>>({});
  const [message, setMessage] = useState('');
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState(false);
  const sending = useRef(false);
  const heading = useRef<HTMLHeadingElement>(null);
  const submit = useServerFn(submitSurvey);
  const queryClient = useQueryClient();
  const section = surveySections[step];
  const completed = surveySections.flatMap(s => s.questions).filter(q => {
    const value = answers[q.id];
    return Array.isArray(value) ? value.length > 0 : typeof value === 'number' || (typeof value === 'string' && value.trim().length > 0);
  }).length;
  const goTo = (next: number) => {
    setStep(next); setMessage('');
    requestAnimationFrame(() => { heading.current?.scrollIntoView({ block: 'start' }); heading.current?.focus({ preventScroll: true }); });
  };
  const validateStep = () => {
    if (!section) return false;
    const result = surveySubmissionSchema.safeParse(answers);
    const nextErrors: Partial<Record<SurveyField, string>> = {};
    if (!result.success) for (const issue of result.error.issues) {
      const field = issue.path[0];
      const question = section.questions.find(q => q.id === field);
      if (question) nextErrors[question.id] = issue.code === 'custom' ? issue.message : 'Vui lòng trả lời câu hỏi này.';
    }
    setErrors(nextErrors);
    const first = section.questions.find(q => nextErrors[q.id]);
    if (first) { document.getElementById(first.id)?.scrollIntoView({ block: 'center' }); return false; }
    return true;
  };
  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    if (sending.current || !validateStep()) return;
    if (step < surveySections.length - 1) { goTo(step + 1); return; }
    const result = surveySubmissionSchema.safeParse(answers);
    if (!result.success) {
      const field = result.error.issues[0]?.path[0];
      const missingStep = surveySections.findIndex(s => s.questions.some(q => q.id === field));
      if (missingStep >= 0) goTo(missingStep);
      setMessage('Vui lòng hoàn tất các câu hỏi còn thiếu trước khi gửi.');
      return;
    }
    sending.current = true; setBusy(true); setMessage('');
    try {
      await submit({ data: result.data });
      await queryClient.invalidateQueries({ queryKey: ['survey', 'public-summary'] });
      setDone(true); window.scrollTo({ top: 0, behavior: 'instant' });
    } catch { setMessage('Chưa thể gửi khảo sát. Câu trả lời vẫn được giữ trên trang, bạn có thể thử lại.'); }
    finally { sending.current = false; setBusy(false); }
  }
  if (done) return <div className="feedback-page"><FeedbackHeader /><main className="feedback-shell py-20 max-w-2xl text-center">
    <CheckCircle2 className="size-14 text-brand-green mx-auto mb-6" />
    <h1 className="text-3xl font-bold">Cảm ơn bạn đã góp ý!</h1>
    <p className="text-muted-foreground mt-4 mb-8">Khảo sát đã được lưu. Ý kiến của bạn giúp EduPlay Studio phát triển tốt hơn.</p>
    <Button asChild><Link to="/danhgia">Xem kết quả khảo sát <ArrowRight /></Link></Button>
  </main></div>;
  if (!section) return null;
  return <div className="feedback-page"><FeedbackHeader />
    <section className="feedback-intro"><div className="feedback-shell pb-8">
      <span className="text-xs uppercase font-semibold text-primary">EduPlay Studio · User Feedback</span>
      <h1 className="text-3xl sm:text-4xl font-bold mt-3">Khảo sát trải nghiệm</h1>
      <p className="mt-4 text-muted-foreground max-w-3xl leading-relaxed">Cảm ơn bạn đã trải nghiệm EduPlay Studio! Ý kiến của bạn sẽ giúp chúng tôi cải thiện phần mềm, phát triển thêm các tính năng mới và mang đến trải nghiệm học tập thú vị hơn.</p>
      <div className="flex flex-wrap gap-x-6 gap-y-2 text-sm mt-5"><span>Thời gian dự kiến: 3–5 phút</span><span>25 câu hỏi · 7 phần</span><Link to="/danhgia" className="text-primary underline underline-offset-4">Kết quả công khai</Link></div>
      <p className="text-xs text-muted-foreground mt-3">Kết quả lựa chọn được công khai dưới dạng tổng hợp. Câu trả lời viết tay được lưu riêng; vui lòng không nhập thông tin cá nhân.</p>
    </div></section>
    <main className="feedback-shell grid lg:grid-cols-[240px_minmax(0,1fr)] gap-8 lg:gap-12">
      <aside className="lg:sticky lg:top-28 self-start">
        <div className="flex justify-between text-xs mb-3"><span>Đã trả lời</span><span>{completed}/25 câu</span></div>
        <progress className="feedback-progress" value={completed} max={25} aria-label="Số câu đã trả lời" />
        <div className="mt-5 hidden lg:flex flex-col gap-1" aria-label="Các phần khảo sát">
          {surveySections.map((s, i) => <Button key={s.id} variant="ghost" className="feedback-step" disabled={busy} aria-current={i === step ? 'step' : undefined} onClick={() => goTo(i)}><span className="shrink-0 text-primary">{i < step ? <Check className="size-4" /> : String(i + 1).padStart(2, '0')}</span>{s.title.replace(/^Phần \d\. /, '')}</Button>)}
        </div>
        <p className="mt-3 text-sm text-muted-foreground lg:hidden">Phần {step + 1}/7</p>
      </aside>
      <form noValidate onSubmit={handleSubmit} aria-busy={busy} className="min-w-0">
        <h2 ref={heading} tabIndex={-1} className="text-2xl font-bold scroll-mt-28 outline-none">{section.title}</h2>
        <div className="mt-4">{section.questions.map(question => { const detail = otherDetailFields[question.id as keyof typeof otherDetailFields]; return <QuestionInput key={question.id} question={question} value={answers[question.id]} {...(detail ? { otherValue: typeof answers[detail] === 'string' ? answers[detail] as string : '', onOtherChange: (v: string) => { setAnswers(prev => ({ ...prev, [detail]: v })); setErrors(prev => ({ ...prev, [question.id]: '' })); } } : {})} {...(errors[question.id] ? { error: errors[question.id] } : {})} onChange={value => { setAnswers(prev => ({ ...prev, [question.id]: value })); setErrors(prev => ({ ...prev, [question.id]: '' })); }} />; })}</div>
        {message && <p role="alert" className="text-destructive mt-5 text-sm">{message}</p>}
        <div className="flex justify-between gap-3 mt-8">
          <Button type="button" variant="outline" disabled={step === 0 || busy} onClick={() => goTo(step - 1)}><ArrowLeft />Quay lại</Button>
          <Button type="submit" disabled={busy}>{busy ? <LoaderCircle className="animate-spin" /> : step === 6 ? <Send /> : <ArrowRight />}{busy ? 'Đang gửi…' : step === 6 ? 'Gửi khảo sát' : 'Tiếp tục'}</Button>
        </div>
      </form>
    </main>
  </div>;
}