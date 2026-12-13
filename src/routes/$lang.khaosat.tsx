import { createFileRoute } from "@tanstack/react-router";
import { FeedbackHeader } from "@/components/feedback-header";
import { SurveyPage } from "@/components/survey-page";
import { asLang, I18N, type Lang } from "@/i18n";

export const Route = createFileRoute("/$lang/khaosat")({
  head: (ctx) => {
    const lang = asLang((ctx.params as { lang?: Lang } | undefined)?.lang, "vi");
    const t = I18N[lang];
    return {
      meta: [
        { title: `${t.survey.h1} — EduPlay Studio` },
        { name: "description", content: t.survey.intro },
        { property: "og:title", content: `${t.survey.h1} — EduPlay Studio` },
        { property: "og:description", content: t.survey.intro },
        { property: "og:type", content: "website" },
        { name: "twitter:card", content: "summary_large_image" },
      ],
      links: [{ rel: "canonical", href: `https://eduplay-studio.io.vn/${lang}/khaosat` }],
    };
  },
  component: LangSurvey,
});

function LangSurvey() {
  const { lang } = Route.useParams();
  return <SurveyPage lang={asLang(lang, "vi")} />;
}
