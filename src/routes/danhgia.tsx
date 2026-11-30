import { createFileRoute, Link } from "@tanstack/react-router";
import { useSuspenseQuery } from "@tanstack/react-query";
import { useState } from "react";
import { ArrowRight, BarChart3, RefreshCw } from "lucide-react";
import { Button } from "@/components/ui/button";
import { FeedbackHeader } from "@/components/feedback-header";
import { surveySummaryOptions } from "@/lib/survey-queries";
import { surveySections, type SurveyQuestion, type SurveySummary } from "@/lib/survey-schema";
import { distributionRows, getSurveyMetrics } from "@/lib/survey-results";

export const Route = createFileRoute('/danhgia')({
  loader: ({ context }) => context.queryClient.ensureQueryData(surveySummaryOptions),
  head: () => ({ meta: [
    { title: 'Đánh giá từ người dùng — EduPlay Studio' },
    { name: 'description', content: 'Kết quả khảo sát EduPlay Studio: mức độ hài lòng, điểm giới thiệu và đánh giá chi tiết theo từng phần.' },
    { property: 'og:title', content: 'Đánh giá từ người dùng — EduPlay Studio' },
    { property: 'og:description', content: 'Khám phá số liệu khảo sát công khai và đề xuất phát triển EduPlay Studio.' },
    { property: 'og:type', content: 'website' }, { name: 'twitter:card', content: 'summary_large_image' },
  ] }),
  component: ResultsPage,
  errorComponent: ({ reset }) => <div className="feedback-page"><FeedbackHeader /><main className="feedback-shell text-center"><h1 className="text-3xl font-bold">Chưa thể tải kết quả</h1><p className="text-muted-foreground my-5">Vui lòng thử lại sau ít phút.</p><Button onClick={reset}><RefreshCw />Thử lại</Button></main></div>,
});

function QuestionResults({ question, summary }: { question: SurveyQuestion; summary: SurveySummary }) {
  const rows = distributionRows(summary.distributions[question.id] ?? {}, summary.totalResponses);
  const average = summary.averages[question.id];
  return <article className="feedback-result">
    <div className="text-xs text-primary font-semibold mb-2">Câu {question.number}</div>
    <h3 className="font-semibold leading-relaxed">{question.prompt}</h3>
    {question.type === 'textarea' ? <div className="mt-5"><strong className="text-3xl text-primary">{summary.writtenResponseCounts[question.id] ?? 0}</strong><span className="text-sm text-muted-foreground ml-2">ý kiến được ghi nhận</span><p className="mt-3 text-xs text-muted-foreground">Nội dung viết tay được lưu riêng để bảo vệ thông tin người trả lời.</p></div> : <>
      {average !== undefined && <p className="mt-3 text-sm text-muted-foreground">Điểm trung bình <strong className="text-primary text-xl">{average.toFixed(1)}</strong> / {question.scale?.max}</p>}
      <div className="space-y-4 mt-5">{rows.length ? rows.map(row => <div key={row.label}>
        <div className="flex justify-between gap-4 text-sm mb-2"><span className="min-w-0 break-words">{row.label}</span><span className="text-muted-foreground whitespace-nowrap">{row.count} · {row.percentage}%</span></div>
        <meter className="feedback-meter" min={0} max={100} value={row.percentage} aria-label={`${row.label}: ${row.percentage}%`} />
      </div>) : <p className="text-sm text-muted-foreground">Chưa có câu trả lời.</p>}</div>
      {question.type === 'multiple' && <p className="mt-4 text-xs text-muted-foreground">Có thể chọn nhiều đáp án; tổng tỷ lệ có thể vượt 100%.</p>}
    </>}
  </article>;
}

function ResultsPage() {
  const { data, refetch, isFetching, isError } = useSuspenseQuery(surveySummaryOptions);
  const [view, setView] = useState<'overview' | 'detail'>('overview');
  const [sectionIndex, setSectionIndex] = useState(0);
  const metrics = getSurveyMetrics(data);
  const section = surveySections[sectionIndex];
  const overview = ['q1', 'q18', 'q19', 'q10', 'q21', 'q7'];
  const questions = view === 'overview' ? surveySections.flatMap(s => s.questions).filter(q => overview.includes(q.id)) : section?.questions ?? [];
  return <div className="feedback-page"><FeedbackHeader />
    <section className="feedback-intro"><div className="feedback-shell pb-8">
      <span className="text-primary text-xs uppercase font-semibold">EduPlay Studio · Tiếng nói người dùng</span>
      <h1 className="text-3xl sm:text-4xl font-bold mt-3">Đánh giá & đề xuất</h1>
      <p className="text-muted-foreground mt-4 max-w-2xl">Trải nghiệm thực tế, mức độ hài lòng và mong muốn phát triển từ cộng đồng EduPlay Studio.</p>
      <div className="flex flex-wrap gap-3 mt-6"><Button asChild><Link to="/khaosat">Góp ý của bạn <ArrowRight /></Link></Button><Button variant="outline" onClick={() => void refetch()} disabled={isFetching}><RefreshCw className={isFetching ? 'animate-spin' : ''} />{isFetching ? 'Đang cập nhật…' : 'Cập nhật'}</Button></div>
      {isError && <p role="alert" className="text-destructive text-sm mt-4">Chưa thể cập nhật. Đang hiển thị kết quả đã tải trước đó.</p>}
    </div></section>
    <main className="feedback-shell">
      <div className="feedback-stats" aria-label="Số liệu tổng quan">
        <div className="feedback-stat"><strong data-testid="response-count">{data.totalResponses}</strong><span className="text-sm text-muted-foreground">Lượt khảo sát</span></div>
        <div className="feedback-stat"><strong>{data.averages['q18']?.toFixed(1) ?? '—'}<span className="text-sm text-muted-foreground"> / 5</span></strong><span className="text-sm text-muted-foreground">Hài lòng trung bình</span></div>
        <div className="feedback-stat"><strong>{metrics.satisfaction === null ? '—' : `${metrics.satisfaction}%`}</strong><span className="text-sm text-muted-foreground">Hài lòng (4–5 điểm)</span></div>
        <div className="feedback-stat"><strong>{metrics.nps ?? '—'}</strong><span className="text-sm text-muted-foreground">Chỉ số giới thiệu NPS</span></div>
      </div>
      <p className="text-xs text-muted-foreground mt-4">NPS = % chấm 9–10 trừ % chấm 0–6, từ −100 đến 100. Số liệu tự nguyện, không đại diện cho toàn bộ người dùng.</p>
      <div className="flex gap-2 border-b border-border py-5 mt-4" role="tablist" aria-label="Chế độ xem kết quả">
        <Button role="tab" id="overview-tab" aria-selected={view === 'overview'} aria-controls="results-panel" variant={view === 'overview' ? 'default' : 'ghost'} onClick={() => setView('overview')}>Tổng quan</Button>
        <Button role="tab" id="detail-tab" aria-selected={view === 'detail'} aria-controls="results-panel" variant={view === 'detail' ? 'default' : 'ghost'} onClick={() => setView('detail')}>Chi tiết</Button>
      </div>
      <section role="tabpanel" id="results-panel" aria-labelledby={view === 'overview' ? 'overview-tab' : 'detail-tab'} className="mt-6">
        {view === 'detail' && <div className="mb-8"><label className="text-sm font-semibold block mb-3" htmlFor="result-section">Phần khảo sát</label><select id="result-section" className="feedback-textarea min-h-0 h-12" value={sectionIndex} onChange={e => setSectionIndex(Number(e.target.value))}>{surveySections.map((s, i) => <option key={s.id} value={i}>{s.title}</option>)}</select></div>}
        {data.totalResponses === 0 ? <div className="text-center py-16"><BarChart3 className="size-12 text-primary mx-auto mb-5" /><h2 className="text-2xl font-bold">Chưa có đánh giá nào</h2><p className="text-muted-foreground mt-3 mb-6">Hãy trở thành người đầu tiên chia sẻ trải nghiệm của bạn.</p><Button asChild><Link to="/khaosat">Tham gia khảo sát <ArrowRight /></Link></Button></div> : <>
          <h2 className="text-2xl font-bold mb-6">{view === 'overview' ? 'Bức tranh tổng quan' : section?.title}</h2>
          <div className="grid md:grid-cols-2 gap-5">{questions.map(q => <QuestionResults key={q.id} question={q} summary={data} />)}</div>
        </>}
      </section>
    </main>
  </div>;
}