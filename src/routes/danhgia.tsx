import { createFileRoute } from "@tanstack/react-router";
import { Button } from "@/components/ui/button";
import { FeedbackHeader } from "@/components/feedback-header";
import { ResultsPage } from "@/components/results-page";
import { I18N } from "@/i18n";
import { surveySummaryOptions } from "@/lib/survey-queries";
import { RefreshCw } from "lucide-react";

const t = I18N.vi;

export const Route = createFileRoute('/danhgia')({
  loader: ({ context }) => context.queryClient.ensureQueryData(surveySummaryOptions),
  head: () => ({ meta: [
    { title: `${t.reviews.h1} — EduPlay Studio` },
    { name: 'description', content: t.reviews.intro },
    { property: 'og:title', content: `${t.reviews.h1} — EduPlay Studio` },
    { property: 'og:description', content: t.reviews.intro },
    { property: 'og:type', content: 'website' }, { name: 'twitter:card', content: 'summary_large_image' },
    { name: 'robots', content: 'noindex' },
  ],
  links: [{ rel: 'canonical', href: 'https://eduplay-studio.io.vn/vi/danhgia' }] }),
  component: () => <ResultsPage lang="vi" />,
  errorComponent: ({ reset }) => <div className="feedback-page"><FeedbackHeader /><main className="feedback-shell text-center"><h1 className="text-3xl font-bold">{t.reviews.errH}</h1><p className="text-muted-foreground my-5">{t.reviews.errP}</p><Button onClick={reset}><RefreshCw />{t.reviews.retry}</Button></main></div>,
});
