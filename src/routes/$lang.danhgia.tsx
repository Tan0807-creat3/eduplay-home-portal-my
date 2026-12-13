import { createFileRoute } from "@tanstack/react-router";
import { RefreshCw } from "lucide-react";
import { Button } from "@/components/ui/button";
import { FeedbackHeader } from "@/components/feedback-header";
import { ResultsPage } from "@/components/results-page";
import { asLang, I18N, type Lang } from "@/i18n";
import { langState } from "@/lang-state";
import { surveySummaryOptions } from "@/lib/survey-queries";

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
        { name: "twitter:card", content: "summary_large_image" },
      ],
      links: [{ rel: "canonical", href: `https://eduplay-studio.io.vn/${lang}/danhgia` }],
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
