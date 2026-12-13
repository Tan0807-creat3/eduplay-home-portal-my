import { Link } from "@tanstack/react-router";
import { useSuspenseQuery } from "@tanstack/react-query";
import { useState } from "react";
import { ArrowRight, BarChart3, RefreshCw } from "lucide-react";
import { Button } from "@/components/ui/button";
import { FeedbackHeader } from "@/components/feedback-header";
import { surveySummaryOptions } from "@/lib/survey-queries";
import { surveySections, type SurveyQuestion, type SurveySummary } from "@/lib/survey-schema";
import { distributionRows, getSurveyMetrics } from "@/lib/survey-results";
import { I18N, type Lang } from "@/i18n";

function QuestionResults({ lang, question, summary }: { lang: Lang; question: SurveyQuestion; summary: SurveySummary }) {
  const t = I18N[lang].reviews;
  const rows = distributionRows(summary.distributions[question.id] ?? {}, summary.totalResponses);
  const average = summary.averages[question.id];
  return <article className="feedback-result">
    <div className="text-xs text-primary font-semibold mb-2">{t.question} {question.number}</div>
    <h3 className="font-semibold leading-relaxed">{question.prompt}</h3>
    {question.type === 'textarea' ? <div className="mt-5"><strong className="text-3xl text-primary">{summary.writtenResponseCounts[question.id] ?? 0}</strong><span className="text-sm text-muted-foreground ml-2">{t.opinions}</span><p className="mt-3 text-xs text-muted-foreground">{t.privacy}</p></div> : <>
      {average !== undefined && <p className="mt-3 text-sm text-muted-foreground">{t.avgScore} <strong className="text-primary text-xl">{average.toFixed(1)}</strong> / {question.scale?.max}</p>}
      <div className="space-y-4 mt-5">{rows.length ? rows.map(row => <div key={row.label}>
        <div className="flex justify-between gap-4 text-sm mb-2"><span className="min-w-0 break-words">{row.label}</span><span className="text-muted-foreground whitespace-nowrap">{row.count} · {row.percentage}%</span></div>
        <meter className="feedback-meter" min={0} max={100} value={row.percentage} aria-label={`${row.label}: ${row.percentage}%`} />
      </div>) : <p className="text-sm text-muted-foreground">{t.noAns}</p>}</div>
      {question.type === 'multiple' && <p className="mt-4 text-xs text-muted-foreground">{t.multiNote}</p>}
    </>}
  </article>;
}

export function ResultsPage({ lang = "vi" }: { lang?: Lang }) {
  const t = I18N[lang].reviews;
  const { data, refetch, isFetching, isError } = useSuspenseQuery(surveySummaryOptions);
  const [view, setView] = useState<'overview' | 'detail'>('overview');
  const [sectionIndex, setSectionIndex] = useState(0);
  const metrics = getSurveyMetrics(data);
  const section = surveySections[sectionIndex];
  const overview = ['q1', 'q18', 'q19', 'q10', 'q21', 'q7'];
  const questions = view === 'overview' ? surveySections.flatMap(s => s.questions).filter(q => overview.includes(q.id)) : section?.questions ?? [];
  return <div className="feedback-page"><FeedbackHeader lang={lang} />
    <section className="feedback-intro"><div className="feedback-shell pb-8">
      <span className="text-primary text-xs uppercase font-semibold">EduPlay Studio · Tiếng nói người dùng</span>
      <h1 className="text-3xl sm:text-4xl font-bold mt-3">{t.h1}</h1>
      <p className="text-muted-foreground mt-4 max-w-2xl">{t.intro}</p>
      <div className="flex flex-wrap gap-3 mt-6"><Button asChild><Link to={`/${lang}/khaosat`}>{t.yours} <ArrowRight /></Link></Button><Button variant="outline" onClick={() => void refetch()} disabled={isFetching}><RefreshCw className={isFetching ? 'animate-spin' : ''} />{isFetching ? t.updating : t.update}</Button></div>
      {isError && <p role="alert" className="text-destructive text-sm mt-4">{t.fail}</p>}
      {lang !== 'vi' && <p className="text-xs text-muted-foreground mt-3">{t.viOnly}</p>}
    </div></section>
    <main className="feedback-shell">
      <div className="feedback-stats" aria-label="Số liệu tổng quan">
        <div className="feedback-stat"><strong data-testid="response-count">{data.totalResponses}</strong><span className="text-sm text-muted-foreground">{t.stats.count}</span></div>
        <div className="feedback-stat"><strong>{data.averages['q18']?.toFixed(1) ?? '—'}<span className="text-sm text-muted-foreground"> / 5</span></strong><span className="text-sm text-muted-foreground">{t.stats.avg}</span></div>
        <div className="feedback-stat"><strong>{metrics.satisfaction === null ? '—' : `${metrics.satisfaction}%`}</strong><span className="text-sm text-muted-foreground">{t.stats.happy}</span></div>
        <div className="feedback-stat"><strong>{metrics.nps ?? '—'}</strong><span className="text-sm text-muted-foreground">{t.stats.nps}</span></div>
      </div>
      <p className="text-xs text-muted-foreground mt-4">{t.npsNote}</p>
      <div className="flex gap-2 border-b border-border py-5 mt-4" role="tablist" aria-label="Chế độ xem kết quả">
        <Button role="tab" id="overview-tab" aria-selected={view === 'overview'} aria-controls="results-panel" variant={view === 'overview' ? 'default' : 'ghost'} onClick={() => setView('overview')}>{t.tabs.overview}</Button>
        <Button role="tab" id="detail-tab" aria-selected={view === 'detail'} aria-controls="results-panel" variant={view === 'detail' ? 'default' : 'ghost'} onClick={() => setView('detail')}>{t.tabs.detail}</Button>
      </div>
      <section role="tabpanel" id="results-panel" aria-labelledby={view === 'overview' ? 'overview-tab' : 'detail-tab'} className="mt-6">
        {view === 'detail' && <div className="mb-8"><label className="text-sm font-semibold block mb-3" htmlFor="result-section">{t.tabs.section}</label><select id="result-section" className="feedback-textarea min-h-0 h-12" value={sectionIndex} onChange={e => setSectionIndex(Number(e.target.value))}>{surveySections.map((s, i) => <option key={s.id} value={i}>{I18N[lang].survey.sections[i] ?? s.title}</option>)}</select></div>}
        {data.totalResponses === 0 ? <div className="text-center py-16"><BarChart3 className="size-12 text-primary mx-auto mb-5" /><h2 className="text-2xl font-bold">{t.emptyH}</h2><p className="text-muted-foreground mt-3 mb-6">{t.emptyP}</p><Button asChild><Link to={`/${lang}/khaosat`}>{t.join} <ArrowRight /></Link></Button></div> : <>
          <h2 className="text-2xl font-bold mb-6">{view === 'overview' ? t.overviewTitle : (I18N[lang].survey.sections[sectionIndex] ?? section?.title)}</h2>
          <div className="grid md:grid-cols-2 gap-5">{questions.map(q => <QuestionResults key={q.id} lang={lang} question={q} summary={data} />)}</div>
        </>}
      </section>
    </main>
  </div>;
}
