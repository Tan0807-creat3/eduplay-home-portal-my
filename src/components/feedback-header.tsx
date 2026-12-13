import { Link } from "@tanstack/react-router";
import { ArrowLeft } from "lucide-react";
import { Button } from "@/components/ui/button";
import logo from "@/assets/eduplay-icon.png";
import { I18N, isLang, type Lang } from "@/i18n";

export function FeedbackHeader({ lang = "vi" }: { lang?: Lang }) {
  const t = I18N[lang];
  const l = isLang(lang) ? lang : "vi";
  return <header className="border-b border-border bg-card sticky top-0 z-40">
    <div className="mx-auto max-w-6xl px-5 py-4 flex flex-wrap items-center justify-between gap-3">
      <Link to={`/${l}`} className="flex items-center gap-2 font-display font-bold"><img src={logo} alt="" className="h-8 w-8" />EduPlay Studio</Link>
      <nav aria-label="Khảo sát và đánh giá" className="feedback-nav flex items-center gap-2">
        <Button asChild variant="ghost" size="sm"><Link to={`/${l}/khaosat`} activeProps={{ 'aria-current': 'page' }}>{t.navShort.survey}</Link></Button>
        <Button asChild variant="ghost" size="sm"><Link to={`/${l}/danhgia`} activeProps={{ 'aria-current': 'page' }}>{t.navShort.reviews}</Link></Button>
        <Button asChild variant="ghost" size="icon"><Link to={`/${l}`} aria-label={t.navShort.home} title={t.navShort.home}><ArrowLeft /></Link></Button>
      </nav>
    </div>
  </header>;
}
