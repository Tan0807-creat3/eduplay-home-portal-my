# -*- coding: utf-8 -*-
"""Generate multi-language static pages for game.eduplay-studio.io.vn.

Output (inside eduplay_studio/eduplay/resources/firebase_hosting):
  /{vi,en,fr,es,de}/index.html support.html support-app.html support-addin.html privacy.html terms.html
  /index.html, /privacy.html, ... -> geo/language redirect stubs
Run from repo root:  python tools/gen_game_site.py
"""
import json
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "eduplay_studio" / "eduplay" / "resources" / "firebase_hosting"
LANGS = ["vi", "en", "fr", "es", "de"]
DOWNLOAD_URL = "https://github.com/Tan0807-creat3/EduPlay-Studio/releases/download/v1.0.1-release/EduPlay-Studio-1.0.0-Official-Setup.exe"

# ---------------------------------------------------------------- CSS
CSS = """<style>
.tet-ribbon{position:relative;overflow:hidden;background:linear-gradient(90deg,#5c0d18,#b3243c 50%,#5c0d18);color:#FFF7E0;text-align:center;padding:10px 16px;font-size:14px;font-weight:600;border-bottom:2px solid #f5c451}
.tet-ribbon::after{content:"";position:absolute;left:0;right:0;bottom:0;height:2px;background:linear-gradient(90deg,transparent,#f5c451,transparent)}
:root{--bg:#0f1222;--card:rgba(255,255,255,.05);--border:rgba(148,163,184,.22);--text:#e5e7eb;--muted:#9aa6b5;--brand:#7F56D9;--brand-2:#9f7ae8;--brand-soft:rgba(127,86,217,.22)}
*{box-sizing:border-box}
body{margin:0;font-family:"Segoe UI",system-ui,sans-serif;background:radial-gradient(900px 480px at 15% -10%,rgba(127,86,217,.35),transparent 60%),var(--bg);color:var(--text);min-height:100vh}
.wrap{max-width:1000px;margin:0 auto;padding:22px 18px 44px}
.top{display:flex;align-items:center;justify-content:space-between;margin-bottom:24px;flex-wrap:wrap;gap:10px}
.brand{display:flex;align-items:center;gap:10px;font-weight:800;font-size:17px}
.brand-badge{width:38px;height:38px;border-radius:11px;background:#fff;padding:2px;box-shadow:0 6px 18px rgba(127,86,217,.45);overflow:hidden}
.brand-badge img{width:100%;height:100%;object-fit:contain;display:block}
.nav{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.nav a{text-decoration:none;color:var(--text);border:1px solid var(--border);padding:8px 14px;border-radius:999px;background:rgba(15,18,34,.5);font-weight:600;font-size:13px}
.nav a:hover{border-color:rgba(127,86,217,.75);color:#fff}
.head{border:1px solid var(--border);border-radius:20px;padding:26px;margin-bottom:18px;background:linear-gradient(135deg,rgba(127,86,217,.22),rgba(15,18,34,.65));text-align:center}
h1{margin:0 0 10px;font-size:clamp(24px,3.6vw,34px);letter-spacing:-.02em;line-height:1.25}
.head p{margin:0 auto;color:var(--muted);line-height:1.7;font-size:14px;max-width:660px}
.kicker{display:inline-block;margin-bottom:12px;padding:5px 14px;border-radius:999px;background:var(--brand-soft);border:1px solid rgba(127,86,217,.5);color:#d9c8ff;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}
.grid{display:grid;grid-template-columns:repeat(12,1fr);gap:14px}
.card{grid-column:span 12;border:1px solid var(--border);background:var(--card);border-radius:18px;padding:20px}
@media(min-width:860px){.card.half{grid-column:span 6}}
.card .icon{width:42px;height:42px;border-radius:12px;margin-bottom:12px;display:grid;place-items:center;font-size:20px;background:var(--brand-soft);border:1px solid rgba(127,86,217,.4)}
.card-title{margin:0 0 8px;font-size:16px;font-weight:800}
.card p,.card li,.section p,.section li{color:var(--muted);line-height:1.75;font-size:13.5px}
.card p{margin:0 0 12px}
ol,ul{margin:6px 0 10px;padding-left:22px}
b,strong{color:var(--text)}
a{color:var(--brand-2)}
.btnrow{display:flex;gap:10px;flex-wrap:wrap;justify-content:center}
.btnrow.left{justify-content:flex-start;margin-top:4px}
.btn{display:inline-flex;align-items:center;gap:8px;text-decoration:none;padding:11px 20px;border-radius:999px;font-weight:700;font-size:14px;background:linear-gradient(135deg,#7F56D9,#9f7ae8);color:#fff;border:1px solid rgba(127,86,217,.6);box-shadow:0 8px 22px rgba(127,86,217,.35)}
.btn.secondary{background:rgba(255,255,255,.07);border:1px solid var(--border);color:var(--text);box-shadow:none;font-size:13px;padding:10px 18px}
.btn.ghost{background:transparent;border:1px solid var(--border);color:var(--text);box-shadow:none;font-size:13px;padding:10px 18px}
.btn:hover{filter:brightness(1.08)}
.section{border:1px solid var(--border);background:var(--card);border-radius:16px;padding:20px 22px;margin-bottom:12px}
.section h2{margin:0 0 10px;font-size:17px;color:#d9c8ff}
details{border:1px solid var(--border);border-radius:12px;padding:12px 16px;margin:10px 0;background:rgba(2,6,23,.35)}
summary{cursor:pointer;font-weight:700;color:var(--text);font-size:13.5px}
details p,details li{margin:8px 0 0}
.mono{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:12px;color:#cbd5e1;background:rgba(2,6,23,.55);border:1px solid rgba(148,163,184,.18);border-radius:10px;padding:10px 12px;word-break:break-all}
.note{margin-top:12px;padding:12px 16px;border-radius:12px;font-size:12.5px;line-height:1.7;background:rgba(59,130,246,.09);border:1px solid rgba(59,130,246,.35);color:#b8ccf5;text-align:left}
table{width:100%;border-collapse:collapse;font-size:13px;color:var(--muted)}
th,td{border:1px solid var(--border);padding:8px 10px;text-align:left;line-height:1.6}
th{color:var(--text);background:rgba(127,86,217,.14)}
.footer{grid-column:1/-1;justify-self:center;max-width:820px;margin-top:26px;padding-top:18px;border-top:1px solid var(--border);color:var(--muted);font-size:12.5px;line-height:1.8;text-align:center}
.footer a{color:var(--brand-2);margin:0 6px;text-decoration:none}
.footer a:hover{text-decoration:underline}
.langbar{font-size:11px;color:var(--muted)}
.langbar a{text-decoration:none;margin:0 3px;color:var(--muted);font-weight:700}
.langbar a.cur{color:#d9c8ff;border-bottom:1px solid var(--brand-2)}
</style>"""

# ---------------------------------------------------------------- keywords per lang
KEYWORDS = {
 "vi": "tạo trò chơi chèn vào ppt, ứng dụng tạo trò chơi giáo dục, phần mềm tạo trò chơi giáo dục, game giáo dục, tạo quiz, trò chơi ôn tập, AI tạo câu hỏi, nhúng PowerPoint, cách tạo trò chơi trong powerpoint, công cụ tạo trò chơi cho giáo viên, trò chơi học tập, quiz trắc nghiệm trực tuyến, phần mềm thiết kế bài giảng, tạo trò chơi miễn phí, giáo cụ số, chuyển đổi số giáo dục, trò chơi tương tác trên lớp, ôn tập cuối kỳ, trắc nghiệm bằng AI, phần mềm dạy học thông minh, học mà chơi, EduPlay Studio, tạo đề thi trắc nghiệm, xuất đề thi ra word, phần mềm ra đề thi, ngân hàng câu hỏi, trắc nghiệm trực tuyến cho học sinh, trợ giảng AI, AI soạn câu hỏi, tạo câu hỏi trắc nghiệm tự động, trò chơi học sinh tiểu học, trò chơi học sinh trung học cơ sở, chơi game không cần tài khoản, link chơi game cho học sinh, giao bài tập trực tuyến, ôn thi trực tuyến, phần mềm soạn bài giảng, bài giảng điện tử, add-in powerpoint cho giáo viên, tiện ích powerpoint, phần mềm giáo dục miễn phí cho giáo viên, công cụ dạy học trực tuyến, tạo game trên máy tính, trò chơi tương tác powerpoint, hệ thống trò chơi giáo dục, chơi game qua link, quiz không cần đăng nhập, đề điền từ đúng sai tự luận, tạo đề kiểm tra nhanh, học tập số",
 "en": "learning game maker, create PowerPoint games, educational quiz software, classroom game creator, AI quiz generator, embed games in PowerPoint, interactive classroom games, quiz maker for teachers, free quiz maker, online quiz builder, gamification in education, teaching with PowerPoint, e-learning game creator, student engagement tools, presentation games, homeschool learning games, edtech software, AI question generator, digital teaching tools, review game maker, play-based learning, EduPlay Studio, create online quizzes for students, export quiz to Word document, exam generator software, test maker for teachers, question bank software, AI teaching assistant, automatic question generation, multiple choice quiz creator, true false quiz maker, fill in the blank worksheet generator, essay question generator, no-login student games, share game link with students, play quiz on any device, browser games for students, homework game assignment, online review games for class, PowerPoint add-in for teachers, PowerPoint productivity add-in, interactive presentation add-in, free educational software for teachers, remote teaching tools, classroom assessment tools, formative assessment games, elementary classroom games, middle school review games, digital worksheets, teacher resources online",
 "fr": "créateur de jeux éducatifs, créer des jeux PowerPoint, logiciel de quiz éducatif, créateur de jeux de classe, générateur de quiz IA, intégrer des jeux dans PowerPoint, jeux de classe interactifs, créateur de quiz pour enseignants, créateur de quiz gratuit, créer un quiz en ligne, gamification de l'apprentissage, enseigner avec PowerPoint, créateur de jeux e-learning, outils d'engagement des élèves, jeux de présentation, jeux éducatifs à la maison, logiciel edtech, générateur de questions IA, outils pédagogiques numériques, jeu de révision, apprendre en jouant, EduPlay Studio, créer un quiz pour les élèves, exporter un quiz vers Word, logiciel de génération d'examens, créateur de tests pour enseignants, banque de questions, assistant pédagogique IA, génération automatique de questions, créateur de QCM, quiz vrai ou faux, exercices à trous, questions de dissertation, jeux sans inscription pour élèves, partager un lien de jeu, jouer sur tout appareil, jeux navigateur pour élèves, devoirs ludiques en ligne, jeux de révision en classe, module PowerPoint pour enseignants, complément PowerPoint, présentation interactive, logiciel éducatif gratuit, outils d'enseignement à distance, outils d'évaluation en classe, évaluation formative ludique, jeux pour école primaire, jeux de révision collège, fiches d'exercices numériques, ressources pour enseignants",
 "es": "creador de juegos educativos, crear juegos para PowerPoint, software de quiz educativo, creador de juegos para clase, generador de quiz con IA, insertar juegos en PowerPoint, juegos interactivos para clase, creador de quiz para profesores, creador de quiz gratis, crear quiz online, gamificación educativa, enseñar con PowerPoint, creador de juegos e-learning, herramientas de participación estudiantil, juegos de presentación, juegos educativos en casa, software edtech, generador de preguntas con IA, herramientas digitales para docentes, juego de repaso, aprender jugando, EduPlay Studio, crear quiz para estudiantes, exportar quiz a Word, software para generar exámenes, creador de pruebas para docentes, banco de preguntas, asistente docente con IA, generación automática de preguntas, creador de test de opción múltiple, quiz de verdadero o falso, ejercicios de completar palabras, preguntas de ensayo, juegos sin registro para estudiantes, compartir enlace de juego, jugar en cualquier dispositivo, juegos de navegador para estudiantes, tareas lúdicas en línea, juegos de repaso en clase, complemento de PowerPoint para profesores, add-in de PowerPoint, presentación interactiva, software educativo gratuito, herramientas de enseñanza remota, herramientas de evaluación en clase, evaluación formativa lúdica, juegos para primaria, juegos de repaso secundaria, fichas de trabajo digitales, recursos para docentes",
 "de": "Lernspiele erstellen, Spiele für PowerPoint erstellen, Quiz-Software für Lehrkräfte, KI-Fragengenerator, Unterrichtsspiele, interaktive Lernspiele für den Unterricht, Online-Quiz erstellen, Quiz-Tool für Lehrer, kostenloses Quiz-Tool, Lernspiel-Software, Gamification im Unterricht, Unterrichten mit PowerPoint, E-Learning-Spiele erstellen, Tools für die Schülerbeteiligung, Präsentationsspiele, Lernspiele für zu Hause, EdTech-Software, Fragen mit KI erstellen, digitale Unterrichtsmaterialien, Wiederholungsspiele, spielerisch lernen, EduPlay Studio, Quiz für Schüler erstellen, Quiz als Word-Dokument exportieren, Prüfungs-Software, Test-Ersteller für Lehrkräfte, Fragenkatalog-Software, KI-Unterrichtsassistenz, automatische Fragengenerierung, Multiple-Choice-Quiz erstellen, Wahr-oder-falsch-Quiz, Lückentext-Übungen, Aufsatzfragen erstellen, Spiele ohne Anmeldung für Schüler, Spiellink mit Schülern teilen, auf jedem Gerät spielen, Browserspiele für Schüler, Hausaufgaben als Spiel, Wiederholungsspiele für die Klasse, PowerPoint-Add-in für Lehrkräfte, PowerPoint-Erweiterung, interaktive Präsentation, kostenlose Bildungssoftware, Tools für Fernunterricht, Bewertungstools für den Unterricht, spielerische Lernkontrollen, Spiele für die Grundschule, Wiederholungsspiele Sekundarstufe, digitale Arbeitsblätter, Unterrichtsressourcen online",
}

FAVICON = '<link rel="icon" type="image/png" href="/favicon.png">'

def head(lang, title, desc, path=""):
    base = "https://game.eduplay-studio.io.vn"
    url = f"{base}/{lang}/{path}" if path else f"{base}/{lang}/"
    alts = "\n".join(
        f'  <link rel="alternate" hreflang="{l}" href="{base}/{l}/{path}">' if path
        else f'  <link rel="alternate" hreflang="{l}" href="{base}/{l}/">'
        for l in LANGS
    ) + f'  \n  <link rel="alternate" hreflang="x-default" href="{base}/">'
    og = (
        f'  <meta property="og:title" content="{title}">\n'
        f'  <meta property="og:description" content="{desc}">\n'
        f'  <meta property="og:type" content="website">\n'
        f'  <meta property="og:url" content="{url}">\n'
        f'  <meta property="og:site_name" content="EduPlay Studio">\n'
        f'  <meta property="og:image" content="{base}/logo.png">\n'
        f'  <meta name="twitter:card" content="summary_large_image">'
    )
    jsonld = json.dumps({
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": title,
        "description": desc,
        "url": url,
        "inLanguage": lang,
        "isPartOf": {"@type": "WebSite", "name": "EduPlay Studio", "url": base},
        "publisher": {"@type": "Organization", "name": "EduPlay Studio - VinCat"},
    }, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="keywords" content="{KEYWORDS[lang]}">
  <link rel="canonical" href="{url}">
{alts}
{og}
  <script type="application/ld+json">{jsonld}</script>
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebSite","name":"EduPlay Studio","alternateName":"EduPlay Studio — Chơi game giáo dục trên web","url":"{base}/","inLanguage":"{lang}"}}</script>
  {FAVICON}
  {CSS}
</head>
<body>"""

def top(lang, t, cur=""):
    lb = " · ".join(
        f'<a href="/{l}/{cur}" {"class=\"cur\"" if l == lang else ""}>{l.upper()}</a>' if cur else f'<a href="/{l}/" {"class=\"cur\"" if l == lang else ""}>{l.upper()}</a>'
        for l in LANGS
    )
    return f"""  <div class="wrap">
    <div class="top">
      <div class="brand"><div class="brand-badge"><img src="/logo.png" alt="EduPlay"></div> EduPlay Studio</div>
      <div class="nav">
        <a href="/{lang}/">{t["home"]}</a>
        <a href="/{lang}/support">{t["support"]}</a>
        <a href="/{lang}/privacy">{t["privacy"]}</a>
        <a href="/{lang}/terms">{t["terms"]}</a>
      </div>
    </div>
    <div class="langbar">{t["language"]}: {lb}</div>"""

def foot(lang, t):
    return f"""
    <div class="footer">
      © 2026 EduPlay Studio — VinCat. All rights reserved.<br>
      <a href="/{lang}/support">{t["support"]}</a> · <a href="/{lang}/privacy">{t["privacy"]}</a> · <a href="/{lang}/terms">{t["terms"]}</a>
    </div>
  </div>
</body>
</html>"""

# ---------------------------------------------------------------- UI strings
T = {
 "vi": {"home":"Trang chủ","support":"Hỗ trợ","privacy":"Chính sách bảo mật","terms":"Điều khoản sử dụng","language":"Ngôn ngữ"},
 "en": {"home":"Home","support":"Support","privacy":"Privacy Policy","terms":"Terms of Use","language":"Language"},
 "fr": {"home":"Accueil","support":"Assistance","privacy":"Confidentialité","terms":"Conditions","language":"Langue"},
 "es": {"home":"Inicio","support":"Soporte","privacy":"Privacidad","terms":"Términos","language":"Idioma"},
 "de": {"home":"Startseite","support":"Hilfe","privacy":"Datenschutz","terms":"Nutzungsbedingungen","language":"Sprache"},
}

# ---------------------------------------------------------------- INDEX content per lang
INDEX = {
"vi": {
 "title":"EduPlay Studio — Chơi game giáo dục trên web",
 "desc":"Chơi trò chơi giáo dục EduPlay trên web, tải EduPlay Studio, cài Add-in PowerPoint và xem tài liệu hỗ trợ.",
 "kicker":"Chơi ngay trên web · Không cần cài đặt",
 "h1":'Trò chơi giáo dục EduPlay — <span class="grad">chơi trên web, đưa vào PowerPoint</span>',
 "p":"Mỗi trò chơi EduPlay sau khi giáo viên xuất bản sẽ có một link công khai — mở trực tiếp trên mọi thiết bị, không cần cài app. Giáo viên muốn tự soạn bài chơi thì tải EduPlay Studio về máy.",
 "note":"Bản cài đặt: <b>EduPlay-Studio-1.0.0-Official-Setup.exe</b> (bản chính thức v1.0.1). Nếu trình duyệt/Windows chặn file lần đầu — chọn <i>Keep / Vẫn chạy</i>; file sạch, có chữ ký số.",
 "cards":[
  ("🔌","PowerPoint Add-in (HTTPS)","Dùng manifest đã host trên domain này để triển khai qua Microsoft 365 (Centralized Deployment) hoặc cài trực tiếp trong PowerPoint.",
   '<a class="btn secondary" href="/ppt-addin/manifest-taskpane.xml">Manifest Taskpane (XML)</a> <a class="btn ghost" href="/ppt-addin/manifest-content.xml">Manifest Viewer (XML)</a> <a class="btn ghost" href="/{lang}/support/addin">Hướng dẫn cài Add-in</a>'),
  ("🎮","Chơi game trên web","Mỗi trò chơi sau khi giáo viên xuất bản có một link riêng. Học sinh mở link để chơi — không cần đăng nhập, không cài thêm gì.",
   '<p class="mono">https://game.eduplay-studio.io.vn/&lt;mã-game&gt;</p>'),
  ("📝","Xuất đề thi Word","EduPlay Studio xuất đề kiểm tra ra file Word (.docx) theo mẫu chuẩn: trắc nghiệm, điền từ, Đúng/Sai nhiều ý, tự luận — kèm phần đáp án và hướng dẫn chấm.", ""),
  ("🤖","Trợ giảng AI Edubot","Soạn câu hỏi, tạo đề, tìm ảnh minh họa bằng chat — không cần API key. Máy chưa kết nối được máy chủ AI thì app tự thử chuỗi máy chủ dự phòng.", ""),
  ("📘","Tài liệu nhanh","1) Cài EduPlay Studio → 2) Soạn bài &amp; xem trước → 3) Xuất bản web (link công khai ~15 ngày) hoặc Export HTML single-file → 4) Chèn vào PowerPoint qua Add-in để chơi trực tiếp trên slide.",
   '<a class="btn" href="/{lang}/support">Trang hỗ trợ</a> <a class="btn ghost" href="mailto:support@eduplay-studio.io.vn">Email hỗ trợ</a> <a class="btn ghost" href="https://github.com/Tan0807-creat3/EduPlay-Studio/issues">Báo lỗi / góp ý</a>'),
 ],
},
"en": {
 "title":"EduPlay Studio — Play learning games on the web",
 "desc":"Play EduPlay learning games on the web, download EduPlay Studio, install the PowerPoint add-in and read the support docs.",
 "kicker":"Play instantly on the web · No installation",
 "h1":'EduPlay learning games — <span class="grad">play on the web, drop into PowerPoint</span>',
 "p":"Every EduPlay game a teacher publishes gets a public link — it opens directly on any device, no app needed. Teachers who want to author their own games download EduPlay Studio.",
 "note":"Installer: <b>EduPlay-Studio-1.0.0-Official-Setup.exe</b> (official v1.0.1). If your browser/Windows flags the file on first run — choose <i>Keep / Run anyway</i>; the file is clean and digitally signed.",
 "cards":[
  ("🔌","PowerPoint add-in (HTTPS)","Use the manifest hosted on this domain to deploy via Microsoft 365 (Centralized Deployment) or install it directly in PowerPoint.",
   '<a class="btn secondary" href="/ppt-addin/manifest-taskpane.xml">Taskpane manifest (XML)</a> <a class="btn ghost" href="/ppt-addin/manifest-content.xml">Viewer manifest (XML)</a> <a class="btn ghost" href="/{lang}/support/addin">Add-in setup guide</a>'),
  ("🎮","Play games on the web","Every published game has its own link. Students just open the link to play — no sign-in, nothing to install.",
   '<p class="mono">https://game.eduplay-studio.io.vn/&lt;game-code&gt;</p>'),
  ("📝","Word exam export","EduPlay Studio exports exams to Word (.docx) from a standard template: multiple choice, fill in the blank, multi-part True/False, essay — with the answer key and marking guide.", ""),
  ("🤖","Edubot AI assistant","Write questions, build quizzes and find illustration images by chat — no API key needed. If the AI server is unreachable, the app tries its fallback servers automatically.", ""),
  ("📘","Quick docs","1) Install EduPlay Studio → 2) Author &amp; preview → 3) Publish to web (public link ~15 days) or export single-file HTML → 4) Insert into PowerPoint via the add-in to play right on the slide.",
   '<a class="btn" href="/{lang}/support">Support page</a> <a class="btn ghost" href="mailto:support@eduplay-studio.io.vn">Email support</a> <a class="btn ghost" href="https://github.com/Tan0807-creat3/EduPlay-Studio/issues">Report an issue</a>'),
 ],
},
"fr": {
 "title":"EduPlay Studio — Jouez aux jeux éducatifs sur le web",
 "desc":"Jouez aux jeux éducatifs EduPlay sur le web, téléchargez EduPlay Studio, installez le module PowerPoint et consultez l'assistance.",
 "kicker":"Jouez instantanément sur le web · Sans installation",
 "h1":'Jeux éducatifs EduPlay — <span class="grad">jouez sur le web, insérez dans PowerPoint</span>',
 "p":"Chaque jeu EduPlay publié par un enseignant reçoit un lien public — il s'ouvre directement sur n'importe quel appareil, sans application. Les enseignants qui veulent créer leurs jeux téléchargent EduPlay Studio.",
 "note":"Programme d'installation : <b>EduPlay-Studio-1.0.0-Official-Setup.exe</b> (version officielle 1.0.0). Si le navigateur/Windows bloque le fichier au premier lancement — choisissez <i>Conserver / Exécuter</i> ; le fichier est sain et signé.",
 "cards":[
  ("🔌","Module PowerPoint (HTTPS)","Utilisez le manifeste hébergé sur ce domaine pour un déploiement via Microsoft 365 (déploiement centralisé) ou installez-le directement dans PowerPoint.",
   '<a class="btn secondary" href="/ppt-addin/manifest-taskpane.xml">Manifeste Taskpane (XML)</a> <a class="btn ghost" href="/ppt-addin/manifest-content.xml">Manifeste Viewer (XML)</a> <a class="btn ghost" href="/{lang}/support/addin">Guide d\'installation</a>'),
  ("🎮","Jouer sur le web","Chaque jeu publié a son propre lien. Les élèves ouvrent le lien pour jouer — sans compte, sans installation.",
   '<p class="mono">https://game.eduplay-studio.io.vn/&lt;code-du-jeu&gt;</p>'),
  ("📝","Export d'examen Word","EduPlay Studio exporte les contrôles en Word (.docx) selon un modèle standard : QCM, texte à trous, Vrai/Faux multi-parties, rédaction — avec corrigé et barème.", ""),
  ("🤖","Assistant IA Edubot","Rédigez des questions, créez des quiz et trouvez des images par chat — sans clé API. Si le serveur IA est injoignable, l'application essaie ses serveurs de secours.", ""),
  ("📘","Docs rapides","1) Installez EduPlay Studio → 2) Créez &amp; prévisualisez → 3) Publiez sur le web (lien public ~15 jours) ou exportez un HTML autonome → 4) Insérez dans PowerPoint via le module.",
   '<a class="btn" href="/{lang}/support">Page d\'assistance</a> <a class="btn ghost" href="mailto:support@eduplay-studio.io.vn">E-mail d\'assistance</a> <a class="btn ghost" href="https://github.com/Tan0807-creat3/EduPlay-Studio/issues">Signaler un problème</a>'),
 ],
},
"es": {
 "title":"EduPlay Studio — Juega juegos educativos en la web",
 "desc":"Juega a los juegos educativos de EduPlay en la web, descarga EduPlay Studio, instala el complemento de PowerPoint y consulta el soporte.",
 "kicker":"Juega al instante en la web · Sin instalación",
 "h1":'Juegos educativos EduPlay — <span class="grad">juega en la web, úsalos en PowerPoint</span>',
 "p":"Cada juego de EduPlay que publica un docente recibe un enlace público — se abre directamente en cualquier dispositivo, sin instalar nada. Los docentes que quieran crear sus juegos descargan EduPlay Studio.",
 "note":"Instalador: <b>EduPlay-Studio-1.0.0-Official-Setup.exe</b> (versión oficial 1.0.0). Si el navegador/Windows bloquea el archivo la primera vez — elige <i>Conservar / Ejecutar</i>; el archivo está limpio y firmado.",
 "cards":[
  ("🔌","Complemento de PowerPoint (HTTPS)","Usa el manifiesto alojado en este dominio para implementar vía Microsoft 365 (implementación centralizada) o instálalo directamente en PowerPoint.",
   '<a class="btn secondary" href="/ppt-addin/manifest-taskpane.xml">Manifiesto Taskpane (XML)</a> <a class="btn ghost" href="/ppt-addin/manifest-content.xml">Manifiesto Viewer (XML)</a> <a class="btn ghost" href="/{lang}/support/addin">Guía del complemento</a>'),
  ("🎮","Jugar en la web","Cada juego publicado tiene su propio enlace. Los estudiantes abren el enlace para jugar — sin registro, sin instalar nada.",
   '<p class="mono">https://game.eduplay-studio.io.vn/&lt;código-del-juego&gt;</p>'),
  ("📝","Exportar examen a Word","EduPlay Studio exporta exámenes a Word (.docx) con una plantilla estándar: opción múltiple, completar, Verdadero/Falso de varias partes, ensayo — con respuestas y guía de corrección.", ""),
  ("🤖","Asistente IA Edubot","Crea preguntas, genera cuestionarios y busca imágenes por chat — sin clave API. Si el servidor de IA no responde, la app prueba sus servidores de respaldo.", ""),
  ("📘","Guía rápida","1) Instala EduPlay Studio → 2) Crea y previsualiza → 3) Publica en la web (enlace público ~15 días) o exporta HTML de un solo archivo → 4) Insértalo en PowerPoint con el complemento.",
   '<a class="btn" href="/{lang}/support">Página de soporte</a> <a class="btn ghost" href="mailto:support@eduplay-studio.io.vn">Correo de soporte</a> <a class="btn ghost" href="https://github.com/Tan0807-creat3/EduPlay-Studio/issues">Reportar un problema</a>'),
 ],
},
"de": {
 "title":"EduPlay Studio — Lernspiele im Web spielen",
 "desc":"EduPlay-Lernspiele im Web spielen, EduPlay Studio herunterladen, das PowerPoint-Add-in installieren und die Support-Dokumentation lesen.",
 "kicker":"Sofort im Web spielen · Keine Installation",
 "h1":'EduPlay-Lernspiele — <span class="grad">im Web spielen, in PowerPoint einfügen</span>',
 "p":"Jedes von einer Lehrkraft veröffentlichte EduPlay-Spiel erhält einen öffentlichen Link — er öffnet sich direkt auf jedem Gerät, ohne App. Lehrkräfte, die eigene Spiele erstellen möchten, laden EduPlay Studio herunter.",
 "note":"Installer: <b>EduPlay-Studio-1.0.0-Official-Setup.exe</b> (offizielle Version 1.0.0). Wenn Browser/Windows die Datei beim ersten Start blockieren — <i>Behalten / Trotzdem ausführen</i> wählen; die Datei ist sauber und digital signiert.",
 "cards":[
  ("🔌","PowerPoint-Add-in (HTTPS)","Verwenden Sie das auf dieser Domain gehostete Manifest für die Bereitstellung über Microsoft 365 (zentrale Bereitstellung) oder installieren Sie es direkt in PowerPoint.",
   '<a class="btn secondary" href="/ppt-addin/manifest-taskpane.xml">Taskpane-Manifest (XML)</a> <a class="btn ghost" href="/ppt-addin/manifest-content.xml">Viewer-Manifest (XML)</a> <a class="btn ghost" href="/{lang}/support/addin">Add-in-Anleitung</a>'),
  ("🎮","Spiele im Web","Jedes veröffentlichte Spiel hat seinen eigenen Link. Schüler öffnen einfach den Link zum Spielen — keine Anmeldung, nichts zu installieren.",
   '<p class="mono">https://game.eduplay-studio.io.vn/&lt;spielcode&gt;</p>'),
  ("📝","Word-Klausurexport","EduPlay Studio exportiert Prüfungen als Word-Datei (.docx) nach einer Standardvorlage: Multiple Choice, Lückentext, Mehrteiliges Richtig/Falsch, Aufsatz — mit Lösungen und Bewertungsleitfaden.", ""),
  ("🤖","KI-Assistent Edubot","Fragen schreiben, Quiz erstellen und Bilder per Chat finden — ohne API-Schlüssel. Ist der KI-Server nicht erreichbar, probiert die App automatisch Fallback-Server.", ""),
  ("📘","Kurzanleitung","1) EduPlay Studio installieren → 2) Erstellen &amp; Vorschau → 3) Im Web veröffentlichen (öffentlicher Link ~15 Tage) oder eigenständige HTML exportieren → 4) Über das Add-in in PowerPoint einfügen.",
   '<a class="btn" href="/{lang}/support">Hilfeseite</a> <a class="btn ghost" href="mailto:support@eduplay-studio.io.vn">Support-E-Mail</a> <a class="btn ghost" href="https://github.com/Tan0807-creat3/EduPlay-Studio/issues">Problem melden</a>'),
 ],
},
}

def page_index(lang):
    c = INDEX[lang]; t = T[lang]
    hero = f"""  <div class="wrap">
    <div class="top">
      <div class="brand"><div class="brand-badge"><img src="/logo.png" alt="EduPlay"></div> EduPlay Studio</div>
      <div class="nav">
        <a href="#tai">{t["home"]}</a>
        <a href="/{lang}/support">{t["support"]}</a>
        <a href="/{lang}/privacy">{t["privacy"]}</a>
        <a href="/{lang}/terms">{t["terms"]}</a>
      </div>
    </div>
    <div class="head" id="tai">
      <span class="kicker">{c["kicker"]}</span>
      <h1>{c["h1"]}</h1>
      <p>{c["p"]}</p>
      <div class="btnrow">
        <a class="btn" href="{DOWNLOAD_URL}">⬇ EduPlay Studio (Windows)</a>
        <a class="btn secondary" href="/{lang}/support">{t["support"]}</a>
      </div>
      <div class="note">{c["note"]}</div>
    </div>
    <div class="grid">"""
    cards = []
    for icon, title, text, actions in c["cards"]:
        actions = actions.replace("{lang}", lang)
        cards.append(f"""      <div class="card half">
        <div class="icon">{icon}</div>
        <div class="card-title">{title}</div>
        <p>{text}</p>
        {'<div class="btnrow left">'+actions+'</div>' if actions else ''}
      </div>""")
    return head(lang, c["title"], c["desc"], "") + hero + "\n" + "\n".join(cards) + foot(lang, t)

# ---------------------------------------------------------------- SUPPORT hub
SUPPORT = {
"vi": {
 "title":"Hỗ trợ — EduPlay Studio",
 "h1":"🎧 Hỗ trợ EduPlay Studio",
 "p":"Chọn đúng mục bạn cần: cài đặt app, hoặc cài Add-in PowerPoint. Còn vướng mắc thì email — hỗ trợ bằng tiếng Việt.",
 "c1_title":"Cài đặt &amp; sử dụng app","c1_p":"Tải bản cài đặt chính thức, yêu cầu hệ thống, kết nối AI Edubot, lưu trữ &amp; backup dự án, xử lý lỗi thường gặp.","c1_btn":"Hướng dẫn app →",
 "c2_title":"Add-in PowerPoint","c2_p":"Cài Add-in qua EduPlay Studio hoặc MSI, yêu cầu Office kích hoạt, WebView2, các lỗi không thấy tab EduPlay trên Ribbon.","c2_btn":"Hướng dẫn Add-in →",
 "c3_title":"⚡ 4 bước nhanh",
 "steps":["<b>Tải &amp; cài</b> EduPlay Studio (Windows 10/11).","<b>Soạn bài</b> — tạo câu hỏi, chèn ảnh &amp; công thức, xem trước trong app.","<b>Xuất bản</b> — web (link công khai ~15 ngày) hoặc HTML single-file, hoặc xuất đề thi Word.","<b>Chơi &amp; chèn</b> — học sinh mở link chơi; hoặc cài Add-in để chơi ngay trên slide PowerPoint."],
 "c4_title":"✉️ Liên hệ trực tiếp",
 "c4_p":"Email: <b>support@eduplay-studio.io.vn</b> — mô tả rõ vấn đề + phiên bản app (xem trong app: ⚙️ Cài đặt → Thông tin) + ảnh chụp màn hình lỗi nếu có.",
 "b_download":"⬇ Tải EduPlay Studio","b_email":"Gửi email","b_github":"Báo lỗi trên GitHub",
},
"en": {
 "title":"Support — EduPlay Studio",
 "h1":"🎧 EduPlay Studio Support",
 "p":"Pick what you need: installing the app, or the PowerPoint add-in. Anything else — email us; support is available in Vietnamese and English.",
 "c1_title":"Install &amp; use the app","c1_p":"Download the official installer, system requirements, connecting the Edubot AI, project storage &amp; backups, common troubleshooting.","c1_btn":"App guide →",
 "c2_title":"PowerPoint add-in","c2_p":"Install the add-in via EduPlay Studio or the MSI, activated Office requirement, WebView2, fixing a missing EduPlay tab on the Ribbon.","c2_btn":"Add-in guide →",
 "c3_title":"⚡ Quick 4 steps",
 "steps":["<b>Download &amp; install</b> EduPlay Studio (Windows 10/11).","<b>Author</b> — create questions, insert images &amp; formulas, preview in the app.","<b>Publish</b> — to the web (public link ~15 days) or single-file HTML, or export a Word exam.","<b>Play &amp; insert</b> — students open the link; or install the add-in to play right on a slide."],
 "c4_title":"✉️ Contact directly",
 "c4_p":"Email: <b>support@eduplay-studio.io.vn</b> — describe the issue clearly + app version (in app: ⚙️ Settings → About) + a screenshot of the error if possible.",
 "b_download":"⬇ Download EduPlay Studio","b_email":"Send email","b_github":"Report on GitHub",
},
"fr": {
 "title":"Assistance — EduPlay Studio",
 "h1":"🎧 Assistance EduPlay Studio",
 "p":"Choisissez ce dont vous avez besoin : installer l'application ou le module PowerPoint. Pour le reste, écrivez-nous — assistance en français, vietnamien et anglais.",
 "c1_title":"Installer &amp; utiliser l'application","c1_p":"Télécharger le programme officiel, configuration requise, connexion à l'IA Edubot, stockage &amp; sauvegardes, dépannage courant.","c1_btn":"Guide application →",
 "c2_title":"Module PowerPoint","c2_p":"Installer le module via EduPlay Studio ou le MSI, Office activé requis, WebView2, onglet EduPlay manquant sur le Ruban.","c2_btn":"Guide module →",
 "c3_title":"⚡ 4 étapes rapides",
 "steps":["<b>Téléchargez &amp; installez</b> EduPlay Studio (Windows 10/11).","<b>Créez</b> — rédigez des questions, insérez images &amp; formules, prévisualisez dans l'application.","<b>Publiez</b> — sur le web (lien public ~15 jours) ou HTML autonome, ou exportez un examen Word.","<b>Jouez &amp; insérez</b> — les élèves ouvrent le lien ; ou installez le module pour jouer sur la diapositive."],
 "c4_title":"✉️ Contact direct",
 "c4_p":"E-mail : <b>support@eduplay-studio.io.vn</b> — décrivez clairement le problème + version de l'application (⚙️ Paramètres → À propos) + une capture d'écran si possible.",
 "b_download":"⬇ Télécharger EduPlay Studio","b_email":"Envoyer un e-mail","b_github":"Signaler sur GitHub",
},
"es": {
 "title":"Soporte — EduPlay Studio",
 "h1":"🎧 Soporte de EduPlay Studio",
 "p":"Elige lo que necesitas: instalar la aplicación o el complemento de PowerPoint. Para lo demás, escríbenos — soporte en español, vietnamita e inglés.",
 "c1_title":"Instalar y usar la app","c1_p":"Descarga el instalador oficial, requisitos del sistema, conexión con la IA Edubot, almacenamiento y copias de seguridad, solución de problemas comunes.","c1_btn":"Guía de la app →",
 "c2_title":"Complemento de PowerPoint","c2_p":"Instala el complemento con EduPlay Studio o el MSI, Office activado, WebView2, y cómo corregir la pestaña EduPlay ausente en la cinta.","c2_btn":"Guía del complemento →",
 "c3_title":"⚡ 4 pasos rápidos",
 "steps":["<b>Descarga e instala</b> EduPlay Studio (Windows 10/11).","<b>Crea</b> — redacta preguntas, inserta imágenes y fórmulas, previsualiza en la app.","<b>Publica</b> — en la web (enlace público ~15 días) o HTML de un solo archivo, o exporta un examen de Word.","<b>Juega e inserta</b> — los estudiantes abren el enlace; o instala el complemento para jugar en la diapositiva."],
 "c4_title":"✉️ Contacto directo",
 "c4_p":"Correo: <b>support@eduplay-studio.io.vn</b> — describe el problema con claridad + versión de la app (⚙️ Configuración → Acerca de) + una captura del error si es posible.",
 "b_download":"⬇ Descargar EduPlay Studio","b_email":"Enviar correo","b_github":"Reportar en GitHub",
},
"de": {
 "title":"Hilfe — EduPlay Studio",
 "h1":"🎧 EduPlay Studio Hilfe",
 "p":"Wählen Sie, was Sie brauchen: die App installieren oder das PowerPoint-Add-in. Alles Weitere per E-Mail — Support auf Deutsch, Vietnamesisch und Englisch.",
 "c1_title":"App installieren &amp; verwenden","c1_p":"Offizielles Installationsprogramm herunterladen, Systemanforderungen, Edubot-KI verbinden, Projektspeicher &amp; Backups, häufige Probleme.","c1_btn":"App-Anleitung →",
 "c2_title":"PowerPoint-Add-in","c2_p":"Add-in über EduPlay Studio oder das MSI installieren, aktivierte Office-Anforderung, WebView2, fehlender EduPlay-Tab im Menüband.","c2_btn":"Add-in-Anleitung →",
 "c3_title":"⚡ 4 schnelle Schritte",
 "steps":["<b>EduPlay Studio herunterladen &amp; installieren</b> (Windows 10/11).","<b>Erstellen</b> — Fragen anlegen, Bilder &amp; Formeln einfügen, in der App voranschauen.","<b>Veröffentlichen</b> — im Web (öffentlicher Link ~15 Tage) oder eigenständiges HTML, oder Word-Klausur exportieren.","<b>Spielen &amp; einfügen</b> — Schüler öffnen den Link; oder das Add-in installieren und direkt auf der Folie spielen."],
 "c4_title":"✉️ Direkter Kontakt",
 "c4_p":"E-Mail: <b>support@eduplay-studio.io.vn</b> — Problem klar beschreiben + App-Version (in der App: ⚙️ Einstellungen → Info) + ggf. Screenshot des Fehlers.",
 "b_download":"⬇ EduPlay Studio herunterladen","b_email":"E-Mail senden","b_github":"Auf GitHub melden",
},
}

def page_support(lang):
    c = SUPPORT[lang]; t = T[lang]
    steps = "".join(f"<li>{s}</li>" for s in c["steps"])
    body = f"""{top(lang, t)}
    <div class="head">
      <h1>{c["h1"]}</h1>
      <p>{c["p"]}</p>
    </div>
    <div class="grid">
      <div class="card half">
        <div class="icon">🖥️</div>
        <div class="card-title">{c["c1_title"]}</div>
        <p>{c["c1_p"]}</p>
        <div class="btnrow left"><a class="btn" href="/{lang}/support/app">{c["c1_btn"]}</a></div>
      </div>
      <div class="card half">
        <div class="icon">🔌</div>
        <div class="card-title">{c["c2_title"]}</div>
        <p>{c["c2_p"]}</p>
        <div class="btnrow left"><a class="btn" href="/{lang}/support/addin">{c["c2_btn"]}</a></div>
      </div>
      <div class="card">
        <div class="card-title">{c["c3_title"]}</div>
        <ol>{steps}</ol>
        <div class="btnrow left"><a class="btn" href="{DOWNLOAD_URL}">{c["b_download"]}</a></div>
      </div>
      <div class="card">
        <div class="card-title">{c["c4_title"]}</div>
        <p>{c["c4_p"]}</p>
        <div class="btnrow left">
          <a class="btn secondary" href="mailto:support@eduplay-studio.io.vn">{c["b_email"]}</a>
          <a class="btn ghost" href="https://github.com/Tan0807-creat3/EduPlay-Studio/issues">{c["b_github"]}</a>
        </div>
      </div>
    </div>
{foot(lang, t)}"""
    return head(lang, c["title"], c["title"], "support") + body

