import { createFileRoute } from "@tanstack/react-router";
import { Landing } from "@/components/landing";
import { asLang, I18N, LANGS, type Lang } from "@/i18n";

const KEYWORDS: Record<Lang, string> = {
  vi: "tạo trò chơi chèn vào ppt, ứng dụng tạo trò chơi giáo dục, phần mềm tạo trò chơi giáo dục, game giáo dục, tạo quiz, trò chơi ôn tập, AI tạo câu hỏi, nhúng PowerPoint, cách tạo trò chơi trong powerpoint, công cụ tạo trò chơi cho giáo viên, trò chơi học tập, quiz trắc nghiệm trực tuyến, phần mềm thiết kế bài giảng, tạo trò chơi miễn phí, giáo cụ số, chuyển đổi số giáo dục, trò chơi tương tác trên lớp, ôn tập cuối kỳ, trắc nghiệm bằng AI, phần mềm dạy học thông minh, học mà chơi, EduPlay Studio, tạo đề thi trắc nghiệm, xuất đề thi ra word, phần mềm ra đề thi, ngân hàng câu hỏi, trắc nghiệm trực tuyến cho học sinh, trợ giảng AI, AI soạn câu hỏi, tạo câu hỏi trắc nghiệm tự động, trò chơi học sinh tiểu học, trò chơi học sinh trung học cơ sở, chơi game không cần tài khoản, link chơi game cho học sinh, giao bài tập trực tuyến, ôn thi trực tuyến, phần mềm soạn bài giảng, bài giảng điện tử, add-in powerpoint cho giáo viên, tiện ích powerpoint, phần mềm giáo dục miễn phí cho giáo viên, công cụ dạy học trực tuyến, tạo game trên máy tính, trò chơi tương tác powerpoint, hệ thống trò chơi giáo dục, chơi game qua link, quiz không cần đăng nhập, đề điền từ đúng sai tự luận, tạo đề kiểm tra nhanh, học tập số",
  en: "learning game maker, create PowerPoint games, educational quiz software, classroom game creator, AI quiz generator, embed games in PowerPoint, interactive classroom games, quiz maker for teachers, free quiz maker, online quiz builder, gamification in education, teaching with PowerPoint, e-learning game creator, student engagement tools, presentation games, homeschool learning games, edtech software, AI question generator, digital teaching tools, review game maker, play-based learning, EduPlay Studio, create online quizzes for students, export quiz to Word document, exam generator software, test maker for teachers, question bank software, AI teaching assistant, automatic question generation, multiple choice quiz creator, true false quiz maker, fill in the blank worksheet generator, essay question generator, no-login student games, share game link with students, play quiz on any device, browser games for students, homework game assignment, online review games for class, PowerPoint add-in for teachers, PowerPoint productivity add-in, interactive presentation add-in, free educational software for teachers, remote teaching tools, classroom assessment tools, formative assessment games, elementary classroom games, middle school review games, digital worksheets, teacher resources online",
  fr: "créateur de jeux éducatifs, créer des jeux PowerPoint, logiciel de quiz éducatif, créateur de jeux de classe, générateur de quiz IA, intégrer des jeux dans PowerPoint, jeux de classe interactifs, créateur de quiz pour enseignants, créateur de quiz gratuit, créer un quiz en ligne, gamification de l'apprentissage, enseigner avec PowerPoint, créateur de jeux e-learning, outils d'engagement des élèves, jeux de présentation, jeux éducatifs à la maison, logiciel edtech, générateur de questions IA, outils pédagogiques numériques, jeu de révision, apprendre en jouant, EduPlay Studio, créer un quiz pour les élèves, exporter un quiz vers Word, logiciel de génération d'examens, créateur de tests pour enseignants, banque de questions, assistant pédagogique IA, génération automatique de questions, créateur de QCM, quiz vrai ou faux, exercices à trous, questions de dissertation, jeux sans inscription pour élèves, partager un lien de jeu, jouer sur tout appareil, jeux navigateur pour élèves, devoirs ludiques en ligne, jeux de révision en classe, module PowerPoint pour enseignants, complément PowerPoint, présentation interactive, logiciel éducatif gratuit, outils d'enseignement à distance, outils d'évaluation en classe, évaluation formative ludique, jeux pour école primaire, jeux de révision collège, fiches d'exercices numériques, ressources pour enseignants",
  es: "creador de juegos educativos, crear juegos para PowerPoint, software de quiz educativo, creador de juegos para clase, generador de quiz con IA, insertar juegos en PowerPoint, juegos interactivos para clase, creador de quiz para profesores, creador de quiz gratis, crear quiz online, gamificación educativa, enseñar con PowerPoint, creador de juegos e-learning, herramientas de participación estudiantil, juegos de presentación, juegos educativos en casa, software edtech, generador de preguntas con IA, herramientas digitales para docentes, juego de repaso, aprender jugando, EduPlay Studio, crear quiz para estudiantes, exportar quiz a Word, software para generar exámenes, creador de pruebas para docentes, banco de preguntas, asistente docente con IA, generación automática de preguntas, creador de test de opción múltiple, quiz de verdadero o falso, ejercicios de completar palabras, preguntas de ensayo, juegos sin registro para estudiantes, compartir enlace de juego, jugar en cualquier dispositivo, juegos de navegador para estudiantes, tareas lúdicas en línea, juegos de repaso en clase, complemento de PowerPoint para profesores, add-in de PowerPoint, presentación interactiva, software educativo gratuito, herramientas de enseñanza remota, herramientas de evaluación en clase, evaluación formativa lúdica, juegos para primaria, juegos de repaso secundaria, fichas de trabajo digitales, recursos para docentes",
  de: "Lernspiele erstellen, Spiele für PowerPoint erstellen, Quiz-Software für Lehrkräfte, KI-Fragengenerator, Unterrichtsspiele, interaktive Lernspiele für den Unterricht, Online-Quiz erstellen, Quiz-Tool für Lehrer, kostenloses Quiz-Tool, Lernspiel-Software, Gamification im Unterricht, Unterrichten mit PowerPoint, E-Learning-Spiele erstellen, Tools für die Schülerbeteiligung, Präsentationsspiele, Lernspiele für zu Hause, EdTech-Software, Fragen mit KI erstellen, digitale Unterrichtsmaterialien, Wiederholungsspiele, spielerisch lernen, EduPlay Studio, Quiz für Schüler erstellen, Quiz als Word-Dokument exportieren, Prüfungs-Software, Test-Ersteller für Lehrkräfte, Fragenkatalog-Software, KI-Unterrichtsassistenz, automatische Fragengenerierung, Multiple-Choice-Quiz erstellen, Wahr-oder-falsch-Quiz, Lückentext-Übungen, Aufsatzfragen erstellen, Spiele ohne Anmeldung für Schüler, Spiellink mit Schülern teilen, auf jedem Gerät spielen, Browserspiele für Schüler, Hausaufgaben als Spiel, Wiederholungsspiele für die Klasse, PowerPoint-Add-in für Lehrkräfte, PowerPoint-Erweiterung, interaktive Präsentation, kostenlose Bildungssoftware, Tools für Fernunterricht, Bewertungstools für den Unterricht, spielerische Lernkontrollen, Spiele für die Grundschule, Wiederholungsspiele Sekundarstufe, digitale Arbeitsblätter, Unterrichtsressourcen online",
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
