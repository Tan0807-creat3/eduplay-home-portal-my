import { Link } from "@tanstack/react-router";
import { ArrowLeft } from "lucide-react";
import { Button } from "@/components/ui/button";
import logo from "@/assets/eduplay-icon.png";

export function FeedbackHeader() {
  return <header className="border-b border-border bg-card sticky top-0 z-40">
    <div className="mx-auto max-w-6xl px-5 py-4 flex flex-wrap items-center justify-between gap-3">
      <Link to="/" className="flex items-center gap-2 font-display font-bold"><img src={logo.url} alt="" className="h-8 w-8" />EduPlay Studio</Link>
      <nav aria-label="Khảo sát và đánh giá" className="feedback-nav flex items-center gap-2">
        <Button asChild variant="ghost" size="sm"><Link to="/khaosat" activeProps={{ 'aria-current': 'page' }}>Khảo sát</Link></Button>
        <Button asChild variant="ghost" size="sm"><Link to="/danhgia" activeProps={{ 'aria-current': 'page' }}>Đánh giá</Link></Button>
        <Button asChild variant="ghost" size="icon"><Link to="/" aria-label="Về trang chủ" title="Về trang chủ"><ArrowLeft /></Link></Button>
      </nav>
    </div>
  </header>;
}