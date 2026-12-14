import { createFileRoute } from "@tanstack/react-router";
import { Landing } from "@/components/landing";
import { asLang, I18N, LANGS, type Lang } from "@/i18n";

const KEYWORDS: Record<Lang, string> = {
  vi: "tạo trò chơi chèn vào ppt, ứng dụng tạo trò chơi giáo dục, phần mềm tạo trò chơi giáo dục, game giáo dục, tạo quiz, trò chơi ôn tập, AI tạo câu hỏi, nhúng PowerPoint, EduPlay Studio",
  en: "learning game maker, create PowerPoint games, educational quiz software, classroom game creator, AI quiz generator, embed games in PowerPoint, EduPlay Studio",
  fr: "créateur de jeux éducatifs, créer des quiz PowerPoint, logiciel quiz salle de classe, générateur de quiz IA, jeu pédagogique, EduPlay Studio",
  es: "creador de juegos educativos, crear juegos para PowerPoint, software de quiz para clase, generador de quiz con IA, juego pedagógico, EduPlay Studio",
  de: "Lernspiele erstellen, Quiz für PowerPoint, Quiz-Software für Lehrkräfte, KI-Fragengenerator, Unterrichtsspiele, EduPlay Studio",
};

const SITE = "https://eduplay-studio.io.vn";

export const Route = createFileRoute("/$lang/")({
  head: (ctx) => {
    const lang = asLang((ctx.params as { lang?: Lang } | undefined)?.lang, "en");
    const t = I18N[lang];
    return {
      meta: [
        { title: t.meta.title },
        { name: "description", content: t.meta.desc },
        { name: "keywords", content: KEYWORDS[lang] },
        { property: "og:title", content: t.meta.title },
        { property: "og:description", content: t.meta.desc },
        { property: "og:type", content: "website" },
        { property: "og:url", content: `${SITE}/${lang}/` },
        { property: "og:site_name", content: "EduPlay Studio" },
        { property: "og:image", content: `${SITE}/favicon.png` },
        { name: "twitter:card", content: "summary_large_image" },
        { name: "twitter:image", content: `${SITE}/favicon.png` },
        { name: "robots", content: "index, follow, max-image-preview:large" },
      ],
      links: [
        { rel: "canonical", href: `${SITE}/${lang}/` },
        // hreflang phai la chu thuong trong HTML (hrefLang cua React khong duoc
        // doi ten khi SSR, Google se bo qua -> dung key "hreflang").
        ...LANGS.map(
          (l) =>
            ({
              rel: "alternate",
              href: `${SITE}/${l}/`,
              hreflang: l,
            }) as Record<string, string>,
        ),
        { rel: "alternate", href: `${SITE}/en/`, hreflang: "x-default" } as Record<
          string,
          string
        >,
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
