import { Link } from "@tanstack/react-router";
import { useEffect, useState } from "react";
import { Button } from "@/components/ui/button";
// Tailwind safelist (keep classes generated for dynamic color tokens):
// bg-brand-purple bg-brand-orange bg-brand-pink bg-brand-green bg-brand-yellow
// text-brand-purple text-brand-orange text-brand-pink text-brand-green text-brand-yellow
// bg-brand-purple/10 bg-brand-orange/10 bg-brand-pink/10 bg-brand-green/10
// bg-brand-purple/15 bg-brand-orange/15 bg-brand-pink/15 bg-brand-green/15
import logo from "@/assets/eduplay-icon.png";
import { I18N, LANGS, type Lang } from "@/i18n";

const DOWNLOAD_URL =
  "https://github.com/Tan0807-creat3/EduPlay-Studio/releases/download/v1.0.1-release/EduPlay-Studio-1.0.0-Official-Setup.exe";
const GITHUB_URL = "https://github.com/Tan0807-creat3/EduPlay-Studio/";
const WIKI_URL = "https://github.com/Tan0807-creat3/EduPlay-Studio/wiki";

const LANG_NAMES: Record<Lang, string> = {
  vi: "Tiếng Việt",
  en: "English",
  fr: "Français",
  es: "Español",
  de: "Deutsch",
};

function TetRibbon({ lang }: { lang: Lang }) {
  // Event Tết Đinh Mùi 2027: dải trang trí trên cùng landing (15/12/2026 -
  // 28/02/2027, Tết 06/02/2027). Kiểm tra ngày ở CLIENT để SSR không lệch.
  const [active, setActive] = useState(false);
  useEffect(() => {
    try {
      const now = new Date();
      const start = new Date(2026, 11, 15);
      const end = new Date(2027, 1, 28, 23, 59, 59);
      setActive(now >= start && now <= end);
    } catch { setActive(false); }
  }, []);
  if (!active) return null;
  const t = I18N[lang].tet;
  return (
    <div className="relative overflow-hidden bg-gradient-to-r from-[#5c0d18] via-[#b3243c] to-[#5c0d18] text-[#FFF7E0]">
      <div className="absolute inset-x-0 top-0 h-[3px] bg-gradient-to-r from-transparent via-[#f5c451] to-transparent" />
      <div className="absolute inset-x-0 bottom-0 h-[3px] bg-gradient-to-r from-transparent via-[#f5c451] to-transparent" />
      <div className="mx-auto max-w-7xl px-6 py-2.5 flex items-center justify-center gap-3 text-sm sm:text-base font-semibold">
        <span aria-hidden className="text-lg">🏮</span>
        <span>{t}</span>
        <span aria-hidden className="text-lg">🏮</span>
      </div>
    </div>
  );
}

export function Landing({ lang }: { lang: Lang }) {
  return (
    <div className="min-h-screen bg-gradient-hero">
      <TetRibbon lang={lang} />
      <Nav lang={lang} />
      <Hero lang={lang} />
      <Trusted lang={lang} />
      <Showcase lang={lang} />
      <Features lang={lang} />
      <FormulaFeature lang={lang} />
      <GameTypes lang={lang} />
      <QuestionTypes lang={lang} />
      <ExportModes lang={lang} />
      <PlayModes lang={lang} />
      <Edubot lang={lang} />
      <SystemReq lang={lang} />
      <SecurityNote lang={lang} />
      <DownloadCTA lang={lang} />
      <Footer lang={lang} />
    </div>
  );
}

function Nav({ lang }: { lang: Lang }) {
  const t = I18N[lang];
  return (
    <header className="sticky top-0 z-50 backdrop-blur-xl bg-background/70 border-b border-border/60">
      <div className="mx-auto max-w-7xl px-6 h-16 flex items-center justify-between">
        <a href="#top" className="flex items-center gap-2.5">
          <img src={logo} alt="EduPlay Studio" className="h-9 w-9" />
          <span className="font-display font-bold tracking-tight">EDUPLAY STUDIO</span>
        </a>
        <nav className="hidden xl:flex items-center gap-4 text-sm text-muted-foreground">
          <a href="#features" className="hover:text-foreground transition">{t.nav.features}</a>
          <a href="#games" className="hover:text-foreground transition">{t.nav.games}</a>
          <a href="#modes" className="hover:text-foreground transition">{t.nav.modes}</a>
          <a href="#edubot" className="hover:text-foreground transition">{t.nav.edubot}</a>
          <a href="#requirements" className="hover:text-foreground transition">{t.nav.requirements}</a>
          <a href={GITHUB_URL} target="_blank" rel="noreferrer" className="hover:text-foreground transition">GitHub</a>
          <a href={WIKI_URL} target="_blank" rel="noreferrer" className="hover:text-foreground transition">Wiki</a>
        </nav>
        <div className="flex items-center gap-2">
          <LangSwitcher lang={lang} />
          <a
            href={DOWNLOAD_URL}
            className="inline-flex items-center gap-2 rounded-full bg-gradient-brand text-primary-foreground px-4 py-2 text-sm font-semibold shadow-glow hover:opacity-95 transition"
          >
            {t.nav.download}
          </a>
        </div>
      </div>
      <nav aria-label="Phản hồi người dùng" className="mx-auto max-w-7xl px-6 pb-2 flex gap-2">
        <Button asChild size="sm" variant="ghost"><Link to={`/${lang}/khaosat`}>{t.nav.survey}</Link></Button>
        <Button asChild size="sm" variant="ghost"><Link to={`/${lang}/danhgia`}>{t.nav.reviews}</Link></Button>
      </nav>
    </header>
  );
}

function LangSwitcher({ lang }: { lang: Lang }) {
  const t = I18N[lang];
  return (
    <div className="relative group">
      <button className="inline-flex items-center gap-1.5 rounded-full border border-border bg-card px-3 py-2 text-sm font-medium hover:bg-secondary transition" aria-label={t.langLabel}>
        🌐 <span className="hidden sm:inline uppercase">{lang}</span>
      </button>
      <div className="absolute right-0 top-full pt-2 hidden group-hover:block group-focus-within:block z-50">
        <div className="rounded-2xl border border-border bg-card shadow-float p-1.5 min-w-44">
          {LANGS.map((l) => (
            <Link
              key={l}
              to={`/${l}`}
              className={`block rounded-xl px-3 py-2 text-sm hover:bg-secondary transition ${l === lang ? "font-semibold text-brand-purple" : ""}`}
            >
              {LANG_NAMES[l]}
            </Link>
          ))}
        </div>
      </div>
    </div>
  );
}

function Hero({ lang }: { lang: Lang }) {
  const t = I18N[lang].hero;
  return (
    <section id="top" className="relative overflow-hidden">
      <div className="pointer-events-none absolute inset-0 -z-10">
        <div className="absolute -top-24 -left-24 h-96 w-96 rounded-full bg-brand-purple/20 blur-3xl animate-blob" />
        <div className="absolute top-40 -right-24 h-96 w-96 rounded-full bg-brand-orange/20 blur-3xl animate-blob" style={{ animationDelay: "3s" }} />
      </div>
      <div className="mx-auto max-w-7xl px-6 pt-20 pb-24 grid lg:grid-cols-2 gap-14 items-center">
        <div>
          <div className="inline-flex items-center gap-2 rounded-full border border-border bg-card/70 backdrop-blur px-3 py-1.5 text-xs font-medium text-muted-foreground">
            <span className="h-2 w-2 rounded-full bg-brand-green animate-pulse" />
            {t.badge}
          </div>
          <h1 className="mt-6 text-4xl sm:text-5xl lg:text-6xl font-bold leading-[1.05]">
            <span className="text-gradient-brand">{t.h1a}</span><br />
            <span className="text-gradient-brand">{t.h1b}</span><br />
            <span className="text-3xl sm:text-4xl lg:text-5xl text-muted-foreground">{t.h1c}</span>
          </h1>
          <p className="mt-6 text-lg text-muted-foreground max-w-xl">
            {t.sub}
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <a
              href={DOWNLOAD_URL}
              className="group inline-flex items-center gap-3 rounded-full bg-gradient-brand text-primary-foreground px-6 py-3.5 font-semibold shadow-glow hover:scale-[1.02] transition"
            >
              <DownloadIcon className="h-5 w-5" />
              {t.cta}
              <span className="text-xs opacity-80 font-normal border-l border-card/30 pl-3">{t.ctaNote}</span>
            </a>
            <a
              href={GITHUB_URL}
              target="_blank" rel="noreferrer"
              className="inline-flex items-center gap-2 rounded-full border border-border bg-card px-6 py-3.5 font-semibold hover:bg-secondary transition"
            >
              <GithubIcon className="h-5 w-5" />
              {t.ctaGitHub}
            </a>
          </div>
            <p className="mt-4 text-xs text-muted-foreground">
              {t.freeNote}
            </p>
        </div>

        <div className="relative">
          <div className="absolute -inset-6 bg-gradient-brand opacity-20 blur-3xl rounded-[3rem]" />
          <div className="relative rounded-[2rem] bg-gradient-card shadow-float border border-border overflow-hidden">
            <div className="flex items-center gap-1.5 px-4 py-3 border-b border-border bg-background/60">
              <span className="h-3 w-3 rounded-full bg-destructive/70" />
              <span className="h-3 w-3 rounded-full bg-brand-yellow" />
              <span className="h-3 w-3 rounded-full bg-brand-green" />
              <span className="ml-3 text-xs text-muted-foreground">EduPlay Studio</span>
            </div>
            <div className="p-8">
                <div className="text-center">
                  <div className="inline-flex items-center gap-3 mb-3">
                    <img src={logo} alt="" className="h-14 w-14" />
                    <span className="font-display font-bold text-2xl">EduPlay Studio</span>
                  </div>
                  <p className="text-xs text-muted-foreground mt-1">Learn. Create. Play.</p>
                </div>
              <div className="mt-8 grid grid-cols-3 gap-3">
                <MockTile color="purple" label="CREATE" cta={t.mock.create} icon="+" />
                <MockTile color="green" label="EDIT" cta={t.mock.open} icon="✎" />
                <MockTile color="orange" label="PLAY" cta={t.mock.play} icon="▶" />
              </div>
              <div className="mt-6 flex justify-between text-[10px] text-muted-foreground">
                <span>v1.0.1</span>
                <span>Build 2026.08</span>
              </div>
            </div>
          </div>
          <FloatingBadge className="absolute -top-4 -left-4 animate-float-slow" emoji="⭐" label={t.badges.points} />
          <FloatingBadge className="absolute -top-6 right-8 animate-float-slower" emoji="📘" label={t.badges.book} />
          <FloatingBadge className="absolute bottom-8 -right-6 animate-float-slow" emoji="🏆" label={t.badges.trophy} />
          <FloatingBadge className="absolute -bottom-4 left-10 animate-float-slower" emoji="⏱" label={t.badges.timer} />
        </div>
      </div>
    </section>
  );
}

function MockTile({ color, label, cta, icon }: { color: "purple" | "green" | "orange"; label: string; cta: string; icon: string }) {
  const bg = color === "purple" ? "bg-brand-purple" : color === "green" ? "bg-brand-green" : "bg-brand-orange";
  return (
    <div className="rounded-2xl bg-card border border-border p-4 text-center shadow-card-soft">
      <div className={`mx-auto h-10 w-10 rounded-xl ${bg} text-primary-foreground grid place-items-center text-xl font-bold`}>{icon}</div>
      <div className="mt-2 text-xs font-bold">{label}</div>
      <div className={`mt-3 rounded-lg ${bg} text-primary-foreground text-[10px] font-semibold py-1.5`}>{cta}</div>
    </div>
  );
}

function FloatingBadge({ className, emoji, label }: { className?: string; emoji: string; label: string }) {
  return (
    <div className={`hidden sm:flex items-center gap-2 rounded-full bg-card border border-border px-3 py-1.5 text-xs font-semibold shadow-card-soft ${className}`}>
      <span className="text-base">{emoji}</span>{label}
    </div>
  );
}

function Trusted({ lang }: { lang: Lang }) {
  const t = I18N[lang].trusted;
  const stats = [
    { k: "3", v: t.games },
    { k: "5", v: t.questions },
    { k: "2", v: t.exports },
    { k: "AI", v: t.edubot },
  ];
  return (
    <section className="border-y border-border/60 bg-card/40 backdrop-blur">
      <div className="mx-auto max-w-7xl px-6 py-10 grid grid-cols-2 md:grid-cols-4 gap-6">
        {stats.map((s) => (
          <div key={s.v} className="text-center">
            <div className="text-3xl font-display font-bold text-gradient-brand">{s.k}</div>
            <div className="text-sm text-muted-foreground mt-1">{s.v}</div>
          </div>
        ))}
      </div>
    </section>
  );
}

function Showcase({ lang }: { lang: Lang }) {
  const t = I18N[lang].showcase;
  return (
    <section className="relative overflow-hidden py-20">
      <div className="mx-auto max-w-7xl px-6 text-center mb-12">
        <span className="inline-block rounded-full border border-border bg-card/70 px-3 py-1 text-xs font-medium text-muted-foreground">{t.badge}</span>
        <h2 className="mt-4 text-3xl sm:text-4xl font-bold">{t.title}<span className="text-gradient-brand">{t.titleGrad}</span></h2>
        <p className="mt-3 text-muted-foreground max-w-2xl mx-auto">{t.p}</p>
      </div>

      <div className="mx-auto max-w-7xl px-6">
        <div className="relative rounded-3xl border border-border bg-card overflow-hidden shadow-float">
          <iframe
            src="https://eduplaypage.ai.studio/"
            title={t.iframeTitle}
            loading="eager"
            className="block w-full h-[560px] sm:h-[640px] md:h-[720px] border-0"
          />
        </div>
      </div>
    </section>
  );
}

function Features({ lang }: { lang: Lang }) {
  const t = I18N[lang].features;
  return (
    <section id="features" className="mx-auto max-w-7xl px-6 py-24">
      <SectionHead eyebrow={t.eyebrow} title={<>{t.title}<span className="text-gradient-brand">{t.titleGrad}</span></>} sub={t.sub} />
      <div className="mt-14 grid md:grid-cols-2 lg:grid-cols-3 gap-5">
        {t.items.map((f) => (
          <div key={f.t} className="group relative rounded-2xl bg-gradient-card border border-border p-6 shadow-card-soft hover:shadow-float hover:-translate-y-1 transition">
            <div className={`h-12 w-12 rounded-xl bg-${f.c}/15 text-2xl grid place-items-center`}>{f.icon}</div>
            <h3 className="mt-5 text-lg font-bold">{f.t}</h3>
            <p className="mt-2 text-sm text-muted-foreground leading-relaxed">{f.d}</p>
          </div>
        ))}
      </div>
    </section>
  );
}

function FormulaFeature({ lang }: { lang: Lang }) {
  const t = I18N[lang].formula;
  const demos: { label: string; formula: React.ReactNode }[] = [
    { label: t.math, formula: <>x<sup>2</sup> + 2x + 1 = (x + 1)<sup>2</sup></> },
    { label: t.chem, formula: <>2H<sub>2</sub> + O<sub>2</sub> → 2H<sub>2</sub>O</> },
    { label: t.math, formula: <>√(a<sup>2</sup> + b<sup>2</sup>) = c</> },
    { label: t.chem, formula: <>CH<sub>4</sub> + 2O<sub>2</sub> → CO<sub>2</sub> + 2H<sub>2</sub>O</> },
    { label: t.math, formula: <>a<sup>2</sup> + b<sup>2</sup> = c<sup>2</sup></> },
    { label: t.chem, formula: <>Fe<sub>2</sub>O<sub>3</sub> + 3CO → 2Fe + 3CO<sub>2</sub></> },
  ];
  return <section id="formulas" className="border-y border-border bg-secondary/50">
    <div className="mx-auto max-w-7xl px-6 py-16 grid md:grid-cols-2 gap-10 items-center">
      <div>
        <span className="text-xs font-semibold text-primary uppercase">{t.eyebrow}</span>
        <h2 className="mt-4 text-3xl sm:text-4xl font-bold">{t.title}<span className="text-gradient-brand">{t.titleGrad}</span></h2>
        <p className="mt-4 text-muted-foreground leading-relaxed">{t.p}</p>
      </div>
      <div className="min-w-0">
        <div className="formula-marquee" aria-label={t.aria}>
          <div className="formula-marquee-track">
            {[0, 1].map((half) => (
              <div className="formula-marquee-half" key={half} aria-hidden={half === 1}>
                {demos.map((d, i) => (
                  <div className="formula-card" key={i}>
                    <p className="text-[11px] font-semibold uppercase tracking-wider text-muted-foreground">{d.label}</p>
                    <p className="feedback-formula break-words">{d.formula}</p>
                  </div>
                ))}
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  </section>;
}

function SectionHead({ eyebrow, title, sub }: { eyebrow: string; title: React.ReactNode; sub: string }) {
  return (
    <div className="max-w-3xl">
      <div className="inline-flex rounded-full border border-border bg-card px-3 py-1 text-xs font-semibold text-brand-purple uppercase tracking-wider">{eyebrow}</div>
      <h2 className="mt-4 text-4xl sm:text-5xl font-bold leading-tight">{title}</h2>
      <p className="mt-4 text-lg text-muted-foreground">{sub}</p>
    </div>
  );
}

function GameTypes({ lang }: { lang: Lang }) {
  const t = I18N[lang].games;
  const games = [
    { ...t.items[0], color: "from-brand-purple to-brand-pink" },
    { ...t.items[1], color: "from-brand-green to-brand-purple" },
    { ...t.items[2], color: "from-brand-orange to-brand-pink" },
  ];
  return (
    <section id="games" className="relative py-24 bg-gradient-to-b from-transparent via-secondary/40 to-transparent">
      <div className="mx-auto max-w-7xl px-6">
        <SectionHead eyebrow={t.eyebrow} title={<>{t.title}<span className="text-gradient-brand">{t.titleGrad}</span></>} sub={t.sub} />
        <div className="mt-14 grid md:grid-cols-3 gap-6">
          {games.map((g) => (
            <div key={g.name} className="group relative rounded-3xl overflow-hidden border border-border bg-card shadow-card-soft hover:shadow-float transition">
              <div className={`h-40 bg-gradient-to-br ${g.color} relative grid place-items-center`}>
                <span className="text-7xl drop-shadow-lg group-hover:scale-110 transition-transform">{g.icon}</span>
                <div className="absolute inset-0 bg-highlight-soft opacity-30" />
              </div>
              <div className="p-6">
                <div className="text-xs font-semibold text-brand-purple">{g.tag}</div>
                <h3 className="mt-1 text-2xl font-bold">{g.name}</h3>
                <p className="mt-3 text-sm text-muted-foreground leading-relaxed">{g.desc}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

function QuestionTypes({ lang }: { lang: Lang }) {
  const t = I18N[lang].qtypes;
  const types = [
    { ...t.items[0], c: "brand-purple" },
    { ...t.items[1], c: "brand-green" },
    { ...t.items[2], c: "brand-orange" },
    { ...t.items[3], c: "brand-pink" },
    { ...t.items[4], c: "brand-purple" },
  ];
  return (
    <section className="mx-auto max-w-7xl px-6 py-24">
      <SectionHead eyebrow={t.eyebrow} title={<>{t.title}<span className="text-gradient-brand">{t.titleGrad}</span></>} sub={t.sub} />
      <div className="mt-14 grid grid-cols-2 md:grid-cols-5 gap-4">
        {types.map((x) => (
          <div key={x.n} className="rounded-2xl bg-gradient-card border border-border p-6 text-center shadow-card-soft hover:-translate-y-1 transition">
            <div className={`mx-auto h-14 w-14 rounded-2xl bg-${x.c}/15 text-${x.c} grid place-items-center text-2xl font-bold`}>{x.icon}</div>
            <h4 className="mt-4 font-bold">{x.n}</h4>
            <p className="text-xs text-muted-foreground mt-1">{x.d}</p>
          </div>
        ))}
      </div>
    </section>
  );
}

function ExportModes({ lang }: { lang: Lang }) {
  const t = I18N[lang].export;
  return (
    <section className="relative py-24">
      <div className="mx-auto max-w-7xl px-6">
        <SectionHead eyebrow={t.eyebrow} title={<>{t.title}<span className="text-gradient-brand">{t.titleGrad}</span></>} sub={t.sub} />
        <div className="mt-14 grid md:grid-cols-2 gap-6">
          <ExportCard
            badge={t.web.badge}
            title={t.web.title}
            desc={t.web.desc}
            icon="🌐"
            gradient="from-brand-purple to-brand-pink"
          />
          <ExportCard
            badge={t.html.badge}
            title={t.html.title}
            desc={t.html.desc}
            icon="📎"
            gradient="from-brand-orange to-brand-yellow"
          />
        </div>
      </div>
    </section>
  );
}

function PlayModes({ lang }: { lang: Lang }) {
  const t = I18N[lang].modes;
  return (
    <section id="modes" className="relative py-24 bg-gradient-to-b from-transparent via-brand-orange/5 to-transparent">
      <div className="mx-auto max-w-7xl px-6">
        <SectionHead eyebrow={t.eyebrow} title={<>{t.title}<span className="text-gradient-brand">{t.titleGrad}</span></>} sub={t.sub} />
        <div className="mt-14 grid md:grid-cols-2 gap-6">
          <ModeCard
            title={t.teach.title}
            desc={t.teach.desc}
            color="brand-purple"
            tag={t.teach.tag}
          />
          <ModeCard
            title={t.student.title}
            desc={t.student.desc}
            color="brand-orange"
            tag={t.student.tag}
          />
        </div>
      </div>
    </section>
  );
}

function ExportCard({ badge, title, desc, icon, gradient }: { badge: string; title: string; desc: string; icon: string; gradient: string }) {
  return (
    <div className="relative rounded-3xl overflow-hidden border border-border bg-card shadow-card-soft">
      <div className={`h-32 bg-gradient-to-br ${gradient} grid place-items-center text-6xl`}>{icon}</div>
      <div className="p-7">
        <div className="text-xs font-semibold text-brand-purple">{badge}</div>
        <h3 className="mt-1 text-2xl font-bold">{title}</h3>
        <p className="mt-3 text-sm text-muted-foreground leading-relaxed">{desc}</p>
      </div>
    </div>
  );
}

function ModeCard({ title, desc, color, tag }: { title: string; desc: string; color: string; tag: string }) {
  return (
    <div className="rounded-3xl border border-border bg-gradient-card p-7 shadow-card-soft">
      <div className={`inline-flex text-xs font-semibold text-${color} bg-${color}/10 px-2.5 py-1 rounded-full`}>{tag}</div>
      <h3 className="mt-3 text-2xl font-bold">{title}</h3>
      <p className="mt-3 text-sm text-muted-foreground leading-relaxed">{desc}</p>
    </div>
  );
}

function Edubot({ lang }: { lang: Lang }) {
  const t = I18N[lang].edubot;
  return (
    <section id="edubot" className="relative overflow-hidden py-24 bg-gradient-to-b from-transparent via-brand-purple/5 to-transparent">
      <div className="mx-auto max-w-7xl px-6 grid lg:grid-cols-2 gap-14 items-center">
        <div>
          <div className="inline-flex rounded-full border border-border bg-card px-3 py-1 text-xs font-semibold text-brand-purple uppercase tracking-wider">{t.eyebrow}</div>
          <h2 className="mt-4 text-4xl sm:text-5xl font-bold leading-tight">
            {t.h1a}<span className="text-gradient-brand">{t.h1grad}</span>{t.h1b}
          </h2>
          <p className="mt-4 text-lg text-muted-foreground">
            {t.p}
          </p>
          <div className="mt-8 space-y-3">
            {t.skills.map((s) => (
              <div key={s.t} className="flex gap-4 rounded-2xl border border-border bg-card p-4 shadow-card-soft">
                <div className="h-10 w-10 shrink-0 rounded-xl bg-gradient-brand text-primary-foreground grid place-items-center font-bold">E</div>
                <div>
                  <div className="font-semibold">{s.t}</div>
                  <div className="text-sm text-muted-foreground">{s.d}</div>
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="relative">
          <div className="absolute -inset-8 bg-gradient-brand opacity-20 blur-3xl rounded-[3rem]" />
          <div className="relative rounded-3xl bg-card border border-border shadow-float overflow-hidden">
            <div className="flex items-center justify-between px-5 py-4 border-b border-border bg-gradient-to-r from-brand-purple/10 to-brand-pink/10">
              <div className="flex items-center gap-3">
                <div className="h-9 w-9 rounded-xl bg-gradient-brand grid place-items-center text-primary-foreground font-bold">E</div>
                <div>
                  <div className="font-display font-bold">EDUBOT</div>
                  <div className="text-[10px] text-brand-green">● Online</div>
                </div>
              </div>
              <div className="flex gap-1">
                <span className="h-6 w-6 rounded-full bg-secondary" />
                <span className="h-6 w-6 rounded-full bg-secondary" />
                <span className="h-6 w-6 rounded-full bg-destructive/70" />
              </div>
            </div>
            <div className="p-6 space-y-3 min-h-[280px]">
              <div className="max-w-[85%] rounded-2xl rounded-tl-sm bg-secondary p-4 text-sm">
                {t.chat.hi}
              </div>
              <div className="ml-auto max-w-[75%] rounded-2xl rounded-tr-sm bg-gradient-brand text-primary-foreground p-4 text-sm">
                {t.chat.user}
              </div>
              <div className="max-w-[85%] rounded-2xl rounded-tl-sm bg-secondary p-4 text-sm">
                {t.chat.bot1}<b>{t.chat.bot1a}</b>{t.chat.bot1b}<b>{t.chat.bot1c}</b>{t.chat.bot1d}
              </div>
            </div>
            <div className="p-4 border-t border-border">
              <div className="flex items-center gap-2 rounded-full bg-secondary px-4 py-3 text-sm text-muted-foreground">
                <span>📎</span>
                <span className="flex-1">{t.chat.placeholder}</span>
                <span className="h-8 w-8 rounded-full bg-gradient-brand grid place-items-center text-primary-foreground">→</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

function SystemReq({ lang }: { lang: Lang }) {
  const t = I18N[lang].sysreq;
  const min = [
    [t.rows.os, t.minValues[0]],
    [t.rows.disk, t.minValues[1]],
    [t.rows.ram, t.minValues[2]],
    [t.rows.cpu, t.minValues[3]],
    [t.rows.gpu, t.minValues[4]],
  ];
  const rec = [
    [t.rows.os, t.recValues[0]],
    [t.rows.disk, t.recValues[1]],
    [t.rows.ram, t.recValues[2]],
    [t.rows.cpu, t.recValues[3]],
    [t.rows.gpu, t.recValues[4]],
  ];
  return (
    <section id="requirements" className="mx-auto max-w-7xl px-6 py-24">
      <SectionHead eyebrow={t.eyebrow} title={<>{t.title}<span className="text-gradient-brand">{t.titleGrad}</span></>} sub={t.sub} />
      <div className="mt-14 grid md:grid-cols-2 gap-6">
        <ReqCard title={t.minTitle} rows={min} accent="brand-orange" />
        <ReqCard title={t.recTitle} rows={rec} accent="brand-purple" featured />
      </div>
      <p className="mt-6 text-sm text-muted-foreground">
        {t.foot}
      </p>
    </section>
  );
}

function ReqCard({ title, rows, accent, featured }: { title: string; rows: string[][]; accent: string; featured?: boolean }) {
  return (
    <div className={`relative rounded-3xl border p-8 shadow-card-soft ${featured ? "border-transparent bg-gradient-brand text-primary-foreground" : "border-border bg-card"}`}>
      <div className={`inline-flex text-xs font-semibold uppercase tracking-wider px-3 py-1 rounded-full ${featured ? "bg-card/20" : `text-${accent} bg-${accent}/10`}`}>{title}</div>
      <div className="mt-6 divide-y divide-card/15">
        {rows.map(([k, v]) => (
          <div key={k} className={`py-4 grid grid-cols-3 gap-4 text-sm ${featured ? "divide-card/15" : ""}`}>
            <div className={`font-semibold ${featured ? "opacity-90" : ""}`}>{k}</div>
            <div className={`col-span-2 ${featured ? "opacity-95" : "text-muted-foreground"}`}>{v}</div>
          </div>
        ))}
      </div>
    </div>
  );
}

function SecurityNote({ lang }: { lang: Lang }) {
  const t = I18N[lang].security;
  return (
    <section id="security-note" className="mx-auto max-w-7xl px-6 pb-12">
      <div className="rounded-3xl border border-border/80 bg-card/80 backdrop-blur p-8 md:p-10 shadow-card-soft">
        <div className="flex flex-col md:flex-row gap-6 md:items-start">
          <div className="shrink-0 h-12 w-12 rounded-2xl bg-brand-yellow/15 text-brand-yellow grid place-items-center text-2xl">
            🛡️
          </div>
          <div className="flex-1">
            <h3 className="text-xl md:text-2xl font-bold">{t.h3}</h3>
            <p className="mt-3 text-sm md:text-base text-muted-foreground leading-relaxed">
              {t.p1a}<code className="rounded bg-secondary px-1.5 py-0.5 text-xs font-semibold">EduPlay-Studio-1.0.0-Official-Setup.exe</code>{t.p1b}
            </p>

            <div className="mt-5 rounded-2xl border border-border bg-gradient-card p-5">
              <div className="font-semibold text-sm">{t.box}</div>
              <ol className="mt-3 space-y-2 text-sm text-muted-foreground list-decimal list-inside">
                <li>{t.steps[0]}<b>EduPlay-Studio-1.0.0-Official-Setup.exe</b>{t.steps[1]}</li>
                <li>{t.steps[2]}<b>More info</b>{t.steps[3]}</li>
                <li>{t.steps[4]}<b>Run anyway</b>{t.steps[5]}</li>
              </ol>
            </div>

            <p className="mt-5 text-sm text-muted-foreground leading-relaxed">
              {t.p2a}<a href={GITHUB_URL} target="_blank" rel="noreferrer" className="text-brand-purple hover:underline">{t.p2b}</a>{t.p2c}
            </p>
          </div>
        </div>
      </div>
    </section>
  );
}

function DownloadCTA({ lang }: { lang: Lang }) {
  const t = I18N[lang].cta;
  return (
    <section className="mx-auto max-w-7xl px-6 pb-24">
      <div className="relative overflow-hidden rounded-[2.5rem] bg-gradient-brand p-10 sm:p-14 text-primary-foreground shadow-glow">
        <div className="absolute inset-0 opacity-30 bg-highlight-soft" />
        <div className="relative grid lg:grid-cols-2 gap-10 items-center">
          <div>
            <div className="inline-flex rounded-full bg-card/20 backdrop-blur px-3 py-1 text-xs font-semibold uppercase tracking-wider">{t.badge}</div>
            <h2 className="mt-4 text-4xl sm:text-5xl font-bold leading-tight">
              {t.h2}
            </h2>
            <p className="mt-4 text-primary-foreground/90 max-w-xl">
              {t.p}
            </p>
            <div className="mt-8 flex flex-wrap gap-3">
              <a href={DOWNLOAD_URL} className="inline-flex items-center gap-2 rounded-full bg-card text-brand-purple px-6 py-3.5 font-semibold hover:scale-[1.02] transition">
                <DownloadIcon className="h-5 w-5" /> {t.btn}
              </a>
              <a href={GITHUB_URL} target="_blank" rel="noreferrer" className="inline-flex items-center gap-2 rounded-full border border-card/40 px-6 py-3.5 font-semibold hover:bg-card/10 transition">
                <GithubIcon className="h-5 w-5" /> {t.all}
              </a>
            </div>
          </div>
          <div className="relative hidden lg:block">
            <div className="rounded-3xl bg-card/10 backdrop-blur-xl border border-card/20 p-6">
              <div className="flex items-center gap-3">
                <img src={logo} alt="" className="h-12 w-12 rounded-xl bg-card/90 p-1.5" />
                <div>
                  <div className="font-display font-bold text-lg">EduPlay-Studio-1.0.0-Official-Setup.exe</div>
                  <div className="text-sm text-primary-foreground/80">{t.size}</div>
                </div>
              </div>
              <div className="mt-6 space-y-2 text-sm text-primary-foreground/90">
                <div className="flex justify-between"><span>{t.rows.ver}</span><span className="font-semibold">v1.0.1</span></div>
                <div className="flex justify-between"><span>{t.rows.platform}</span><span className="font-semibold">Windows 10/11</span></div>
                <div className="flex justify-between"><span>{t.rows.license}</span><span className="font-semibold">PolyForm NC 1.0</span></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

function Footer({ lang }: { lang: Lang }) {
  const t = I18N[lang].footer;
  return (
    <footer className="border-t border-border bg-card/50">
      <div className="mx-auto max-w-7xl px-6 py-14 grid md:grid-cols-4 gap-10">
        <div className="md:col-span-2">
          <div className="flex items-center gap-2.5">
            <img src={logo} alt="" className="h-9 w-9" />
            <span className="font-display font-bold tracking-tight">EDUPLAY STUDIO</span>
          </div>
          <p className="mt-4 text-sm text-muted-foreground max-w-md">
            {t.desc}
          </p>
          <div className="mt-4 flex flex-wrap gap-2 text-xs">
            <a href="https://polyformproject.org/licenses/noncommercial/1.0.0" target="_blank" rel="noreferrer" className="rounded-full border border-border px-3 py-1 hover:bg-secondary">PolyForm NC 1.0</a>
            <a href="https://game.eduplay-studio.io.vn/privacy" target="_blank" rel="noreferrer" className="rounded-full border border-border px-3 py-1 hover:bg-secondary">{t.privacy}</a>
            <a href="https://game.eduplay-studio.io.vn/terms" target="_blank" rel="noreferrer" className="rounded-full border border-border px-3 py-1 hover:bg-secondary">{t.terms}</a>
          </div>
        </div>

        <div>
          <div className="font-semibold text-sm">{t.supportTitle}</div>
          <ul className="mt-4 space-y-2 text-sm text-muted-foreground">
            <li><a href="mailto:Support@eduplay-studio.io.vn" className="hover:text-foreground">Support@eduplay-studio.io.vn</a></li>
          </ul>
        </div>

        <div>
          <div className="font-semibold text-sm">{t.community}</div>
          <ul className="mt-4 space-y-2 text-sm text-muted-foreground">
            <li><a href={GITHUB_URL} target="_blank" rel="noreferrer" className="hover:text-foreground">GitHub Releases</a></li>
            <li><a href="https://www.reddit.com/user/Mindless_Town_8994" target="_blank" rel="noreferrer" className="hover:text-foreground">Reddit — u/Mindless_Town_8994</a></li>
            <li><a href="https://www.instagram.com/tannguyenthanh498" target="_blank" rel="noreferrer" className="hover:text-foreground">Instagram / Threads</a></li>
          </ul>
        </div>
      </div>
      <div className="border-t border-border">
        <div className="mx-auto max-w-7xl px-6 py-5 text-xs text-muted-foreground flex flex-wrap justify-between gap-2">
          <span>© {new Date().getFullYear()} EduPlay Studio — VinCat. All rights reserved.</span>
          <span>{t.made}</span>
        </div>
      </div>
    </footer>
  );
}

function DownloadIcon({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" className={className}>
      <path d="M12 3v12" /><path d="m7 10 5 5 5-5" /><path d="M5 21h14" />
    </svg>
  );
}
function GithubIcon({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 24 24" fill="currentColor" className={className}>
      <path d="M12 .5C5.7.5.5 5.7.5 12c0 5.1 3.3 9.4 7.9 10.9.6.1.8-.3.8-.6v-2c-3.2.7-3.9-1.5-3.9-1.5-.5-1.3-1.3-1.7-1.3-1.7-1.1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.7-1.6-2.6-.3-5.3-1.3-5.3-5.8 0-1.3.5-2.3 1.2-3.1-.1-.3-.5-1.6.1-3.3 0 0 1-.3 3.3 1.2 1-.3 2-.4 3-.4s2 .1 3 .4c2.3-1.5 3.3-1.2 3.3-1.2.6 1.7.2 3 .1 3.3.8.8 1.2 1.9 1.2 3.1 0 4.5-2.7 5.5-5.3 5.8.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6 4.6-1.5 7.9-5.8 7.9-10.9C23.5 5.7 18.3.5 12 .5Z"/>
    </svg>
  );
}
