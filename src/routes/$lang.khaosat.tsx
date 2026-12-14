import { createFileRoute } from "@tanstack/react-router";
import { FeedbackHeader } from "@/components/feedback-header";
import { SurveyPage } from "@/components/survey-page";
import { asLang, I18N, LANGS, type Lang } from "@/i18n";

const SITE = "https://eduplay-studio.io.vn";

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
        { property: "og:url", content: `${SITE}/${lang}/khaosat` },
        { property: "og:image", content: `${SITE}/favicon.png` },
        { name: "twitter:card", content: "summary_large_image" },
        { name: "robots", content: "index, follow" },
      ],
      links: [
        { rel: "canonical", href: `${SITE}/${lang}/khaosat` },
        ...LANGS.map(
          (l) =>
            ({ rel: "alternate", href: `${SITE}/${l}/khaosat`, hreflang: l }) as Record<
              string,
              string
            >,
        ),
        { rel: "alternate", href: `${SITE}/en/khaosat`, hreflang: "x-default" } as Record<
          string,
          string
        >,
      ],
    };
  },
  component: LangSurvey,
});

function LangSurvey() {
  const { lang } = Route.useParams();
  return <SurveyPage lang={asLang(lang, "vi")} />;
}
