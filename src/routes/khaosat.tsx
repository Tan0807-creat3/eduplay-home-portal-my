import { createFileRoute } from "@tanstack/react-router";
import { FeedbackHeader } from "@/components/feedback-header";
import { SurveyPage } from "@/components/survey-page";
import { I18N } from "@/i18n";

const t = I18N.vi;

export const Route = createFileRoute('/khaosat')({
  head: () => ({ meta: [
    { title: `${t.survey.h1} — EduPlay Studio` },
    { name: 'description', content: t.survey.intro },
    { property: 'og:title', content: `${t.survey.h1} — EduPlay Studio` },
    { property: 'og:description', content: t.survey.intro },
    { property: 'og:type', content: 'website' }, { name: 'twitter:card', content: 'summary_large_image' },
    { name: 'robots', content: 'noindex' },
  ],
  links: [{ rel: 'canonical', href: 'https://eduplay-studio.io.vn/vi/khaosat' }] }),
  component: () => <SurveyPage lang="vi" />,
  errorComponent: () => <div className="feedback-page"><FeedbackHeader /><main className="feedback-shell text-center"><p className="text-muted-foreground my-5">Vui lòng thử lại sau ít phút.</p></main></div>,
});
