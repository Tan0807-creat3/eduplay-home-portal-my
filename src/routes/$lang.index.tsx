import { createFileRoute } from "@tanstack/react-router";
import { Landing } from "@/components/landing";
import { asLang, I18N, LANGS, type Lang } from "@/i18n";

const SITE = "https://eduplay-studio.io.vn";

export const Route = createFileRoute("/$lang/")({
  head: (ctx) => {
    const lang = asLang((ctx.params as { lang?: Lang } | undefined)?.lang, "en");
    const t = I18N[lang];
    return {
      meta: [
        { title: t.meta.title },
        { name: "description", content: t.meta.desc },
        { property: "og:title", content: t.meta.title },
        { property: "og:description", content: t.meta.desc },
        { property: "og:type", content: "website" },
        { property: "og:url", content: `${SITE}/${lang}/` },
        { property: "og:site_name", content: "EduPlay Studio" },
        { name: "twitter:card", content: "summary_large_image" },
      ],
      links: [
        { rel: "canonical", href: `${SITE}/${lang}/` },
        ...LANGS.filter((l) => l !== lang).map((l) => ({
          rel: "alternate" as const,
          href: `${SITE}/${l}/`,
          hrefLang: l,
        })),
        { rel: "alternate", href: SITE + "/", hrefLang: "x-default" },
      ],
      scripts: [
        {
          type: "application/ld+json",
          children: JSON.stringify({
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            name: "EduPlay Studio",
            applicationCategory: "EducationalApplication",
            operatingSystem: "Windows 10/11",
            softwareVersion: "1.0.0",
            offers: {
              "@type": "Offer",
              price: "0",
              priceCurrency: "VND",
            },
            description: t.meta.desc,
            url: `${SITE}/${lang}/`,
            downloadUrl:
              "https://github.com/Tan0807-creat3/EduPlay-Studio/releases/download/v1.0.0-release/EduPlay-Studio-1.0.0-Official-Setup.exe",
          }),
        },
      ],
    };
  },
  component: LangIndex,
});

function LangIndex() {
  const { lang } = Route.useParams();
  return <Landing lang={asLang(lang, "en")} />;
}
