import { createFileRoute } from "@tanstack/react-router";
import { RefreshCw } from "lucide-react";
import { Button } from "@/components/ui/button";
import { FeedbackHeader } from "@/components/feedback-header";
import { ResultsPage } from "@/components/results-page";
import { asLang, I18N, LANGS, type Lang } from "@/i18n";
import { langState } from "@/lang-state";
import { surveySummaryOptions } from "@/lib/survey-queries";

const SITE = "https://eduplay-studio.io.vn";

export const Route = createFileRoute("/$lang/danhgia")({
  loader: ({ context }) => context.queryClient.ensureQueryData(surveySummaryOptions),
  head: (ctx) => {
    const lang = asLang((ctx.params as { lang?: Lang } | undefined)?.lang, "vi");
    const t = I18N[lang];
    return {
      meta: [
        { title: `${t.reviews.h1} — EduPlay Studio` },
        { name: "description", content: t.reviews.intro },
        { property: "og:title", content: `${t.reviews.h1} — EduPlay Studio` },
        { property: "og:description", content: t.reviews.intro },
        { property: "og:type", content: "website" },
        { property: "og:url", content: `${SITE}/${lang}/danhgia` },
        { property: "og:image", content: `${SITE}/favicon.png` },
        { name: "twitter:card", content: "summary_large_image" },
        { name: "robots", content: "index, follow" },
      ],
      links: [
        { rel: "canonical", href: `${SITE}/${lang}/danhgia` },
        ...LANGS.map(
          (l) =>
            ({ rel: "alternate", href: `${SITE}/${l}/danhgia`, hreflang: l }) as Record<
              string,
              string
            >,
        ),
        { rel: "alternate", href: `${SITE}/en/danhgia`, hreflang: "x-default" } as Record<
          string,
          string
        >,
      ],
    };
  },
  component: LangResults,
  errorComponent: (ctx) => {
    const lang = asLang(langState.current, "vi");
    const t = I18N[lang];
    return (
      <div className="feedback-page">
        <FeedbackHeader lang={lang} />
        <main className="feedback-shell text-center">
          <h1 className="text-3xl font-bold">{t.reviews.errH}</h1>
          <p className="text-muted-foreground my-5">{t.reviews.errP}</p>
          <Button onClick={ctx.reset}><RefreshCw />{t.reviews.retry}</Button>
        </main>
      </div>
    );
  },
});

function LangResults() {
  const { lang } = Route.useParams();
  return <ResultsPage lang={asLang(lang, "vi")} />;
}
