import { createFileRoute, Outlet } from "@tanstack/react-router";
import { LANGS, type Lang } from "@/i18n";
import { langState } from "@/lang-state";

export const Route = createFileRoute("/$lang")({
  beforeLoad: ({ params }) => {
    const lang = params.lang as string | undefined;
    if (lang && (LANGS as readonly string[]).includes(lang)) {
      langState.current = lang as Lang;
    }
  },
  component: LangLayout,
});

function LangLayout() {
  const lang = Route.useParams().lang as string | undefined;
  if (!lang || !(LANGS as readonly string[]).includes(lang)) {
    return <InvalidLangRedirect />;
  }
  return <Outlet />;
}

function InvalidLangRedirect() {
  return (
    <div
      style={{
        minHeight: "100vh",
        display: "grid",
        placeItems: "center",
        fontFamily: "system-ui, sans-serif",
        background: "#0b0b12",
        color: "#e6e6f0",
      }}
    >
      <noscript>
        <p>
          <a href="/en/" style={{ color: "#a78bfa" }}>
            EduPlay Studio
          </a>
        </p>
      </noscript>
      <script
        dangerouslySetInnerHTML={{
          __html: `(function(){var sub=location.pathname.replace(/^\\/+[^\\/]+\\/?/,'');
location.replace('/en'+(sub?'/'+sub:'')+location.search);})();`,
        }}
      />
    </div>
  );
}
