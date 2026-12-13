import { Link } from "@tanstack/react-router";
import { useServerFn } from "@tanstack/react-start";
import { useQueryClient } from "@tanstack/react-query";
import { useRef, useState, type FormEvent } from "react";
import { ArrowLeft, ArrowRight, Check, CheckCircle2, LoaderCircle, Send } from "lucide-react";
import { Button } from "@/components/ui/button";
import { FeedbackHeader } from "@/components/feedback-header";
import { submitSurvey } from "@/lib/survey.functions";
import { OTHER_OPTION, otherDetailFields, surveySections, surveySubmissionSchema, type SurveyAnswerValue, type SurveyField, type SurveyQuestion } from "@/lib/survey-schema";
import { I18N, type Lang } from "@/i18n";

const SECTION_PREFIX_RE = /^\s*(?:Phần|Part|Partie|Parte|Abschnitt)\s*\d+\.\s*/;

function QuestionInput({ lang, question, value, onChange, error, otherValue, onOtherChange }: { lang: Lang; question: SurveyQuestion; value: SurveyAnswerValue; onChange: (value: SurveyAnswerValue) => void; error?: string; otherValue?: string; onOtherChange?: (value: string) => void }) {
  const t = I18N[lang].survey;
  const otherPicked = Array.isArray(value) ? value.includes(OTHER_OPTION) : value === OTHER_OPTION;
  const q = question;
  return <fieldset id={q.id} className="feedback-question" aria-describedby={error ? `${q.id}-error` : undefined}>
    <legend className="sr-only">{q.number}. {q.prompt}</legend>
    <div className="flex gap-3 items-start mb-4">
      <span className="text-primary text-sm font-bold pt-1 shrink-0">{String(q.number).padStart(2, '0')}</span>
      <div><h3 className="font-semibold leading-relaxed">{q.prompt}</h3><p className="text-xs text-muted-foreground mt-1">{q.type === 'textarea' ? t.notReq : q.type === 'multiple' ? t.multi : t.one}</p></div>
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
      {onOtherChange && otherPicked && <input type="text" aria-label={`${t.otherAria} ${q.number}`} placeholder={t.other} className="feedback-textarea sm:col-span-2 min-h-0 py-2" maxLength={1000} value={otherValue ?? ''} onChange={e => onOtherChange(e.target.value)} />}
    </div>}
    {error && <p id={`${q.id}-error`} role="alert" className="text-sm text-destructive mt-3">{error}</p>}
  </fieldset>;
}

export function SurveyPage({ lang = "vi" }: { lang?: Lang }) {
  const t = I18N[lang].survey;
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
      if (question) nextErrors[question.id] = issue.code === 'custom' ? issue.message : t.errorOne;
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
      setMessage(t.missing);
      return;
    }
    sending.current = true; setBusy(true); setMessage('');
    try {
      await submit({ data: result.data });
      await queryClient.invalidateQueries({ queryKey: ['survey', 'public-summary'] });
      setDone(true); window.scrollTo({ top: 0, behavior: 'instant' });
    } catch { setMessage(t.sendFail); }
    finally { sending.current = false; setBusy(false); }
  }
  if (done) return <div className="feedback-page"><FeedbackHeader lang={lang} /><main className="feedback-shell py-20 max-w-2xl text-center">
    <CheckCircle2 className="size-14 text-brand-green mx-auto mb-6" />
    <h1 className="text-3xl font-bold">{t.ok}</h1>
    <p className="text-muted-foreground mt-4 mb-8">{t.okP}</p>
    <Button asChild><Link to={`/${lang}/danhgia`}>{t.see} <ArrowRight /></Link></Button>
  </main></div>;
  if (!section) return null;
  const sectionTitle = t.sections[step] ?? section.title;
  return <div className="feedback-page"><FeedbackHeader lang={lang} />
    <section className="feedback-intro"><div className="feedback-shell pb-8">
      <span className="text-xs uppercase font-semibold text-primary">EduPlay Studio · User Feedback</span>
      <h1 className="text-3xl sm:text-4xl font-bold mt-3">{t.h1}</h1>
      <p className="mt-4 text-muted-foreground max-w-3xl leading-relaxed">{t.intro}</p>
      <div className="flex flex-wrap gap-x-6 gap-y-2 text-sm mt-5"><span>{t.time}</span><span>{t.count}</span><Link to={`/${lang}/danhgia`} className="text-primary underline underline-offset-4">{t.results}</Link></div>
      <p className="text-xs text-muted-foreground mt-3">{t.note}</p>
      {lang !== 'vi' && <p className="text-xs text-muted-foreground mt-1">{t.viOnly}</p>}
    </div></section>
    <main className="feedback-shell grid lg:grid-cols-[240px_minmax(0,1fr)] gap-8 lg:gap-12">
      <aside className="lg:sticky lg:top-28 self-start">
        <div className="flex justify-between text-xs mb-3"><span>{t.answered}</span><span>{completed}/25 {t.of}</span></div>
        <progress className="feedback-progress" value={completed} max={25} aria-label="Số câu đã trả lời" />
        <div className="mt-5 hidden lg:flex flex-col gap-1" aria-label="Các phần khảo sát">
          {t.sections.map((title, i) => <Button key={title} variant="ghost" className="feedback-step" disabled={busy} aria-current={i === step ? 'step' : undefined} onClick={() => goTo(i)}><span className="shrink-0 text-primary">{i < step ? <Check className="size-4" /> : String(i + 1).padStart(2, '0')}</span>{title.replace(SECTION_PREFIX_RE, '')}</Button>)}
        </div>
        <p className="mt-3 text-sm text-muted-foreground lg:hidden">{t.part} {step + 1}/7</p>
      </aside>
      <form noValidate onSubmit={handleSubmit} aria-busy={busy} className="min-w-0">
        <h2 ref={heading} tabIndex={-1} className="text-2xl font-bold scroll-mt-28 outline-none">{sectionTitle}</h2>
        <div className="mt-4">{section.questions.map(question => { const detail = otherDetailFields[question.id as keyof typeof otherDetailFields]; return <QuestionInput key={question.id} lang={lang} question={question} value={answers[question.id]} {...(detail ? { otherValue: typeof answers[detail] === 'string' ? answers[detail] as string : '', onOtherChange: (v: string) => { setAnswers(prev => ({ ...prev, [detail]: v })); setErrors(prev => ({ ...prev, [question.id]: '' })); } } : {})} {...(errors[question.id] ? { error: errors[question.id] } : {})} onChange={value => { setAnswers(prev => ({ ...prev, [question.id]: value })); setErrors(prev => ({ ...prev, [question.id]: '' })); }} />; })}</div>
        {message && <p role="alert" className="text-destructive mt-5 text-sm">{message}</p>}
        <div className="flex justify-between gap-3 mt-8">
          <Button type="button" variant="outline" disabled={step === 0 || busy} onClick={() => goTo(step - 1)}><ArrowLeft />{t.back}</Button>
          <Button type="submit" disabled={busy}>{busy ? <LoaderCircle className="animate-spin" /> : step === 6 ? <Send /> : <ArrowRight />}{busy ? t.sending : step === 6 ? t.send : t.next}</Button>
        </div>
      </form>
    </main>
  </div>;
}
