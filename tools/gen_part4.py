# -*- coding: utf-8 -*-
# PART 4: privacy + terms (full, improved) in 5 langs

# Each entry: (title, [blocks]) — blocks are raw HTML fragments.
PRIVACY = {
"vi": ("Chính sách bảo mật", [
 ("<b>Ngày hiệu lực:</b> 2026-12-13 · Áp dụng cho ứng dụng EduPlay Studio, Add-in PowerPoint EduPlay và trang chơi game EduPlay (bao gồm domain này).",),
 ("1) Tóm tắt nhanh",[
  "EduPlay Studio là ứng dụng <b>chạy cục bộ</b> trên máy của bạn. Dự án, câu hỏi, ảnh, cài đặt — tất cả được lưu trên máy bạn, không upload tự động.",
  "Chúng tôi <b>không</b> thu thập dữ liệu cá nhân để bán hay quảng cáo. Không có tracking quảng cáo trên app hay trang web này.",
  "Chỉ khi bạn dùng <b>trợ giảng AI (Edubot)</b> hoặc <b>xuất bản web</b>, dữ liệu mới được gửi tới máy chủ EduPlay — chi tiết bên dưới."]),
 ("2) Định nghĩa",[
  "<b>“Dịch vụ”</b>: ứng dụng EduPlay Studio, Add-in PowerPoint EduPlay, máy chủ AI EduPlay và trang web chơi game này.",
  "<b>“Dữ liệu cục bộ”</b>: dữ liệu chỉ tồn tại trên máy bạn (dự án, cài đặt, log, bộ nhớ AI).",
  "<b>“Dữ liệu gửi đi”</b>: dữ liệu được truyền tới máy chủ khi bạn dùng Edubot hoặc xuất bản web."]),
 ("3) Dữ liệu lưu trên máy của bạn",[
  "<b>Documents\\EduPlay</b> — dự án, câu hỏi, đề xuất file Word, danh sách link đã xuất bản, cài đặt (gồm token AI bạn tự nhập nếu có).",
  "<b>%LOCALAPPDATA%\\EduPlayStudio</b> — cache, nhật ký (logs) chẩn đoán lỗi, bao gồm crash.log và run.log.",
  "<b>%APPDATA%\\EduPlayStudio</b> — bộ nhớ hội thoại của Edubot (ai_memory.json).",
  "Nhật ký lỗi chỉ ghi ở máy bạn để hỗ trợ chẩn đoán. Gỡ cài đặt có lựa chọn xóa toàn bộ dữ liệu trên."]),
 ("4) Trợ giảng AI (Edubot) — dữ liệu gửi đi khi dùng",[
  "Khi bạn nhắn tin với Edubot, những dữ liệu sau được gửi tới máy chủ AI của EduPlay (hosted trên Render) để xử lý:",
  "<b>Mã thiết bị</b> và dấu vân máy đã băm (machine fingerprint dạng hash) — để cấp key thiết bị và chống lạm dụng. Không chứa tên, email hay dữ liệu cá nhân.",
  "<b>Nội dung bạn gửi</b> (tin nhắn, văn bản câu hỏi, ảnh bạn chủ động đính kèm) — để tạo/soạn câu hỏi, phân tích ảnh, dịch, tóm tắt.",
  "Bộ nhớ hội thoại (tóm tắt phiên + chân dung sở thích học tập ≤ 800 ký tự) để AI trả lời đúng bối cảnh.",
  "Bạn có thể xóa bộ nhớ AI bất kỳ lúc nào bằng lệnh <b>RESET_MEMORY</b> trong chat hoặc xóa file <b>ai_memory.json</b>."]),
 ("5) Nhà cung cấp bên thứ ba",[
  "Khi xử lý yêu cầu AI, máy chủ EduPlay có thể chuyển tiếp nội dung tới các nhà cung cấp mô hình bên thứ ba theo chính sách của họ:",
  "<b>Groq</b>, <b>Google Gemini</b>, <b>Nvidia NIM</b> và các nhà cung cấp OpenAI-compatible khác — xử lý văn bản/ảnh bạn gửi để tạo câu trả lời.",
  "<b>Render</b> — hạ tầng vận hành máy chủ AI (hosting).",
  "<b>Firebase / Google Cloud</b> — lưu trữ game khi bạn xuất bản web (Firebase Hosting + Realtime Database).",
  "<b>Supabase</b> — lưu bảng đăng ký thiết bị (device_bindings).",
  "Nếu bạn nhập <b>API key riêng</b> trong Cài đặt → AI, nội dung sẽ đi thẳng tới nhà cung cấp bạn chọn."]),
 ("6) Đăng ký thiết bị &amp; xóa thiết bị",[
  "Mỗi máy chạy app được đăng ký một dòng trong bảng device_bindings (Supabase) gồm: mã thiết bị, dấu vân máy đã băm, phiên bản app, trạng thái key.",
  "Khi gỡ cài đặt và chọn “xóa cài đặt”, app gửi yêu cầu <b>xóa dòng thiết bị này</b> khỏi máy chủ — cài lại sẽ được cấp key mới. Bạn có thể yêu cầu xóa thủ công qua email hỗ trợ."]),
 ("7) Xuất bản web (link chơi game)",[
  "Khi bấm <b>Xuất lên web</b>, trò chơi (HTML + toàn bộ hình ảnh, âm thanh trong bài) được tải lên Firebase Hosting của EduPlay và tạo link công khai dạng <b>game.eduplay-studio.io.vn/&lt;mã&gt;</b>.",
  "Link <b>công khai</b> — bất kỳ ai có link đều chơi được, không cần đăng nhập; hiệu lực ~<b>15 ngày</b>; xuất lại từ cùng máy ghi đè link cũ.",
  "Nội dung game là dữ liệu bạn chủ động xuất bản; bạn chịu trách nhiệm nội dung phù hợp với học sinh. Có thể ngừng chia sẻ bằng cách chờ hết hạn hoặc liên hệ hỗ trợ."]),
 ("8) Add-in PowerPoint &amp; trang web này",[
  "Add-in EduPlay chạy cục bộ trên máy, giao tiếp với máy chủ EduPlay chỉ để tải/trình chiếu game bạn yêu cầu.",
  "Trang web này không dùng cookie quảng cáo, không nhúng script theo dõi bên thứ ba; chỉ dùng lưu trữ kỹ thuật tối thiểu (CDN/cache) để vận hành."]),
 ("9) Lưu giữ &amp; xóa dữ liệu",[
  "Dữ liệu cục bộ: tồn tại cho đến khi bạn xóa hoặc gỡ cài đặt với tùy chọn xóa.",
  "Dữ liệu AI trên máy chủ: yêu cầu/tin nhắn chỉ được giữ tạm thời để xử lý; bộ nhớ dài hạn nằm trên máy bạn (xóa = xóa hẳn).",
  "Game xuất bản web: tự hết hạn ~15 ngày.",
  "Dòng thiết bị: xóa khi bạn gỡ cài đặt với tùy chọn xóa cài đặt, hoặc theo yêu cầu."]),
 ("10) Bảo mật",[
  "Kênh truyền dùng HTTPS/TLS. Key thiết bị lưu cục bộ; dấu vân máy chỉ được lưu dạng hash. Máy chủ AI xoay vòng khóa nhà cung cấp và có cơ chế giới hạn tốc độ chống lạm dụng. Không có hệ thống nào an toàn 100% — nếu phát hiện vấn đề bảo mật, vui lòng báo theo SECURITY policy trong kho mã nguồn."]),
 ("11) Chuyển giao quốc tế",[
  "Máy chủ AI (Render) và Firebase/Supabase có thể xử lý dữ liệu ở các khu vực ngoài quốc gia của bạn (chủ yếu Hoa Kỳ / EU). Dữ liệu gửi đi giới hạn ở nội dung cần thiết để vận hành tính năng, theo mục 4–7."]),
 ("12) Quyền của bạn",[
  "Vì dữ liệu chủ yếu nằm trên máy bạn, bạn luôn có thể: <b>xem, xuất, sửa, xóa</b> dự án; <b>xóa bộ nhớ AI</b>; <b>xóa cài đặt &amp; dữ liệu</b> qua trình gỡ cài đặt; <b>yêu cầu xóa thiết bị</b> khỏi máy chủ.",
  "Tương tự quyền truy cập/chỉnh sửa/xóa/di-truyền (GDPR-style) được thực hiện trực tiếp bằng các công cụ trên máy hoặc qua email hỗ trợ."]),
 ("13) Trẻ em",[
  "EduPlay phục vụ giáo dục; học sinh chơi game <b>không cần cung cấp thông tin cá nhân</b>. Chúng tôi không chủ động thu thập dữ liệu từ trẻ em dưới 13 tuổi. Giáo viên/phụ huynh quản lý link chơi game."]),
 ("14) Thay đổi chính sách",[
  "Chính sách có thể được cập nhật; bản hiện hành luôn ở trang này cùng “Ngày hiệu lực”. Thay đổi quan trọng sẽ được thông báo trong app hoặc qua trang chính thức."]),
 ("15) Liên hệ",[
  "<b>EduPlay Studio — VinCat</b><br>Email: support@eduplay-studio.io.vn<br>Website: https://eduplay-studio.io.vn"]),
]),
"en": ("Privacy Policy", [
 ("<b>Effective date:</b> 2026-12-13 · Applies to the EduPlay Studio application, the EduPlay PowerPoint add-in and the EduPlay game site (including this domain).",),
 ("1) Quick summary",[
  "EduPlay Studio is a <b>local-first</b> desktop app. Projects, questions, images and settings — everything is stored on your machine and never uploaded automatically.",
  "We do <b>not</b> collect personal data for sale or advertising. There is no ad tracking in the app or on this website.",
  "Only when you use the <b>Edubot AI assistant</b> or <b>publish to the web</b> is data sent to EduPlay servers — details below."]),
 ("2) Definitions",[
  "<b>“Services”</b>: the EduPlay Studio app, the EduPlay PowerPoint add-in, the EduPlay AI server and this game website.",
  "<b>“Local data”</b>: data that exists only on your machine (projects, settings, logs, AI memory).",
  "<b>“Transmitted data”</b>: data sent to servers when you use Edubot or web publishing."]),
 ("3) Data stored on your machine",[
  "<b>Documents\\EduPlay</b> — projects, questions, exported Word exams, published-link list, settings (including any AI token you enter yourself).",
  "<b>%LOCALAPPDATA%\\EduPlayStudio</b> — caches and diagnostic logs, including crash.log and run.log.",
  "<b>%APPDATA%\\EduPlayStudio</b> — Edubot conversation memory (ai_memory.json).",
  "Logs stay on your machine for diagnostics. Uninstalling offers an option to wipe all of the above."]),
 ("4) Edubot AI assistant — data sent when used",[
  "When you chat with Edubot, the following is sent to the EduPlay AI server (hosted on Render) for processing:",
  "<b>Device ID</b> and a hashed machine fingerprint — to issue device keys and prevent abuse. Contains no name, email or personal data.",
  "<b>Content you send</b> (messages, question text, images you explicitly attach) — to draft questions, analyze images, translate, summarize.",
  "Conversation memory (session summary + a learning-preference portrait ≤ 800 characters) so the AI answers in context.",
  "You can wipe AI memory any time with the <b>RESET_MEMORY</b> chat command or by deleting <b>ai_memory.json</b>."]),
 ("5) Third-party processors",[
  "When handling an AI request, the EduPlay server may forward content to third-party model providers under their own policies:",
  "<b>Groq</b>, <b>Google Gemini</b>, <b>Nvidia NIM</b> and other OpenAI-compatible providers — process the text/images you send to produce answers.",
  "<b>Render</b> — infrastructure running the AI server.",
  "<b>Firebase / Google Cloud</b> — stores games when you publish to the web (Firebase Hosting + Realtime Database).",
  "<b>Supabase</b> — stores the device registration table (device_bindings).",
  "If you enter your <b>own API key</b> in Settings → AI, your content goes directly to the provider you chose."]),
 ("6) Device registration &amp; removal",[
  "Each machine running the app registers one row in the device_bindings table (Supabase): device ID, hashed machine fingerprint, app version, key status.",
  "When you uninstall with the “delete settings” option, the app requests <b>removal of that device row</b> from the server — a reinstall gets a new key. You can also request manual removal via support email."]),
 ("7) Web publishing (game links)",[
  "Pressing <b>Publish to web</b> uploads the game (HTML + all images/audio in the lesson) to EduPlay's Firebase Hosting and creates a public link like <b>game.eduplay-studio.io.vn/&lt;code&gt;</b>.",
  "The link is <b>public</b> — anyone with it can play, no sign-in; it expires after ~<b>15 days</b>; re-exporting from the same machine overwrites the old link.",
  "The game content is data you actively publish; you are responsible for keeping it age-appropriate. Sharing can be stopped by letting it expire or contacting support."]),
 ("8) The PowerPoint add-in &amp; this website",[
  "The EduPlay add-in runs locally and talks to EduPlay servers only to load/present the games you ask for.",
  "This website uses no advertising cookies and embeds no third-party trackers; only minimal technical storage (CDN/cache) is used to operate it."]),
 ("9) Retention &amp; deletion",[
  "Local data: persists until you delete it or uninstall with the delete option.",
  "AI data on our server: requests/messages are kept only transiently for processing; long-term memory lives on your machine (deleting it removes it entirely).",
  "Published games: expire automatically after ~15 days.",
  "Device rows: removed when you uninstall with the delete option, or on request."]),
 ("10) Security",[
  "Channels use HTTPS/TLS. Device keys are stored locally; machine fingerprints are only stored hashed. The AI server rotates provider keys and applies rate-limiting against abuse. No system is 100% secure — please report vulnerabilities per the SECURITY policy in the source repository."]),
 ("11) International transfers",[
  "The AI server (Render) and Firebase/Supabase may process data in regions other than yours (mainly the US / EU). Transmitted data is limited to what the features require, per sections 4–7."]),
 ("12) Your rights",[
  "Because data mostly lives on your machine, you can always: <b>view, export, edit, delete</b> projects; <b>wipe AI memory</b>; <b>delete settings &amp; data</b> via the uninstaller; <b>request device removal</b> from the server.",
  "Access/rectification/erasure/portability-style rights are exercised directly with the tools on your machine, or via support email."]),
 ("13) Children",[
  "EduPlay serves education; students playing games <b>never need to provide personal data</b>. We do not knowingly collect data from children under 13. Teachers/parents manage game links."]),
 ("14) Changes to this policy",[
  "This policy may be updated; the current version always lives on this page with its “Effective date”. Significant changes will be announced in the app or on the official site."]),
 ("15) Contact",[
  "<b>EduPlay Studio — VinCat</b><br>Email: support@eduplay-studio.io.vn<br>Website: https://eduplay-studio.io.vn"]),
]),
"fr": ("Politique de confidentialité", [
 ("<b>Date d’effet :</b> 2026-12-13 · S’applique à l’application EduPlay Studio, au module PowerPoint EduPlay et au site de jeux EduPlay (ce domaine inclus).",),
 ("1) Résumé rapide",[
  "EduPlay Studio est une application <b>locale d’abord</b>. Projets, questions, images et paramètres — tout reste sur votre machine et n’est jamais envoyé automatiquement.",
  "Nous ne collectons <b>pas</b> de données personnelles pour les vendre ou pour la publicité. Aucun suivi publicitaire dans l’application ni sur ce site.",
  "Seules l’<b>util assisted IA (Edubot)</b> et la <b>publication web</b> envoient des données aux serveurs EduPlay — détails ci-dessous."]),
 ("2) Définitions",[
  "<b>« Services »</b> : l’application EduPlay Studio, le module PowerPoint EduPlay, le serveur IA EduPlay et ce site de jeux.",
  "<b>« Données locales »</b> : données présentes uniquement sur votre machine (projets, paramètres, journaux, mémoire IA).",
  "<b>« Données transmises »</b> : données envoyées aux serveurs quand vous utilisez Edubot ou la publication web."]),
 ("3) Données stockées sur votre machine",[
  "<b>Documents\\EduPlay</b> — projets, questions, examens Word exportés, liste des liens publiés, paramètres (y compris tout jeton AI que vous saisissez vous-même).",
  "<b>%LOCALAPPDATA%\\EduPlayStudio</b> — caches et journaux de diagnostic, dont crash.log et run.log.",
  "<b>%APPDATA%\\EduPlayStudio</b> — mémoire de conversation d’Edubot (ai_memory.json).",
  "Les journaux restent sur votre machine. La désinstallation propose une option pour tout effacer."]),
 ("4) Assistant IA Edubot — données envoyées",[
  "Lorsque vous discutez avec Edubot, les éléments suivants sont envoyés au serveur IA d’EduPlay (hébergé sur Render) :",
  "<b>Identifiant d’appareil</b> et empreinte machine hachée — pour délivrer des clés d’appareil et prévenir les abus. Ne contient ni nom, ni e-mail, ni donnée personnelle.",
  "<b>Contenu que vous envoyez</b> (messages, texte des questions, images que vous joignez explicitement) — pour rédiger des questions, analyser des images, traduire, résumer.",
  "Mémoire de conversation (résumé de session + portrait de préférences d’apprentissage ≤ 800 caractères) pour que l’IA réponde en contexte.",
  "Vous pouvez effacer la mémoire IA à tout moment via la commande <b>RESET_MEMORY</b> dans le chat ou en supprimant <b>ai_memory.json</b>."]),
 ("5) Sous-traitants tiers",[
  "Pour traiter une requête IA, le serveur EduPlay peut transmettre le contenu à des fournisseurs de modèles tiers selon leurs propres politiques :",
  "<b>Groq</b>, <b>Google Gemini</b>, <b>Nvidia NIM</b> et autres fournisseurs compatibles OpenAI — traitent le texte/les images que vous envoyez pour produire des réponses.",
  "<b>Render</b> — infrastructure du serveur IA.",
  "<b>Firebase / Google Cloud</b> — hébergement des jeux publiés (Firebase Hosting + Realtime Database).",
  "<b>Supabase</b> — table d’enregistrement des appareils (device_bindings).",
  "Si vous saisissez <b>votre propre clé API</b> dans Paramètres → IA, votre contenu va directement au fournisseur choisi."]),
 ("6) Enregistrement et suppression d’appareil",[
  "Chaque machine exécutant l’application enregistre une ligne dans device_bindings (Supabase) : identifiant d’appareil, empreinte hachée, version, état de la clé.",
  "Lors de la désinstallation avec l’option « supprimer les paramètres », l’application demande <b>la suppression de cette ligne</b> du serveur — une réinstallation reçoit une nouvelle clé. Suppression manuelle possible sur demande par e-mail."]),
 ("7) Publication web (liens de jeu)",[
  "En cliquant sur <b>Publier sur le web</b>, le jeu (HTML + toutes les images/sons) est envoyé sur le Firebase Hosting d’EduPlay et un lien public de type <b>game.eduplay-studio.io.vn/&lt;code&gt;</b> est créé.",
  "Le lien est <b>public</b> — quiconque le possède peut jouer, sans connexion ; il expire après ~<b>15 jours</b> ; republier depuis la même machine remplace l’ancien lien.",
  "Le contenu du jeu est une donnée que vous publiez activement ; vous êtes responsable de son adéquation avec les élèves."]),
 ("8) Le module PowerPoint &amp; ce site",[
  "Le module EduPlay fonctionne localement et ne dialogue avec les serveurs EduPlay que pour charger/présenter les jeux demandés.",
  "Ce site n’utilise aucun cookie publicitaire ni traceur tiers ; seul un stockage technique minimal (CDN/cache) est utilisé."]),
 ("9) Conservation &amp; suppression",[
  "Données locales : conservées jusqu’à suppression ou désinstallation avec option d’effacement.",
  "Données IA sur nos serveurs : les requêtes ne sont conservées que le temps du traitement ; la mémoire de long terme est sur votre machine (la supprimer l’efface définitivement).",
  "Jeux publiés : expiration automatique après ~15 jours.",
  "Lignes d’appareil : supprimées à la désinstallation avec option d’effacement, ou sur demande."]),
 ("10) Sécurité",[
  "Les canaux utilisent HTTPS/TLS. Les clés d’appareil sont stockées localement ; les empreintes ne sont stockées que hachées. Le serveur IA effectue une rotation des clés fournisseurs et applique une limitation de débit. Aucun système n’est sûr à 100 % — signalez les vulnérabilités selon la politique SECURITY du dépôt."]),
 ("11) Transferts internationaux",[
  "Le serveur IA (Render) et Firebase/Supabase peuvent traiter des données dans d’autres régions (surtout États-Unis / UE). Les données transmises se limitent à ce que les fonctions exigent, cf. sections 4–7."]),
 ("12) Vos droits",[
  "Les données étant principalement sur votre machine, vous pouvez toujours : <b>consulter, exporter, modifier, supprimer</b> les projets ; <b>effacer la mémoire IA</b> ; <b>supprimer paramètres &amp; données</b> via le désinstalleur ; <b>demander la suppression de l’appareil</b> du serveur.",
  "Les droits d’accès/rectification/effacement/portabilité s’exercent directement via les outils de la machine ou par e-mail d’assistance."]),
 ("13) Enfants",[
  "EduPlay sert l’éducation ; les élèves jouant aux jeux n’ont <b>jamais à fournir de données personnelles</b>. Nous ne collectons pas sciemment de données d’enfants de moins de 13 ans. Les enseignants/parents gèrent les liens de jeu."]),
 ("14) Modifications de la politique",[
  "Cette politique peut évoluer ; la version en vigueur est toujours sur cette page avec sa « Date d’effet ». Les changements importants seront annoncés dans l’application ou sur le site officiel."]),
 ("15) Contact",[
  "<b>EduPlay Studio — VinCat</b><br>E-mail : support@eduplay-studio.io.vn<br>Site : https://eduplay-studio.io.vn"]),
]),
"es": ("Política de privacidad", [
 ("<b>Fecha de vigencia:</b> 2026-12-13 · Aplica a la aplicación EduPlay Studio, el complemento de PowerPoint EduPlay y el sitio de juegos EduPlay (incluido este dominio).",),
 ("1) Resumen rápido",[
  "EduPlay Studio es una aplicación <b>local primero</b>. Proyectos, preguntas, imágenes y configuración — todo se guarda en tu equipo y nunca se sube automáticamente.",
  "No recolectamos <b>datos personales</b> para venderlos ni publicitarlos. No hay rastreo publicitario en la app ni en este sitio.",
  "Solo cuando usas el <b>asistente de IA (Edubot)</b> o <b>publicas en la web</b> se envían datos a los servidores de EduPlay — detalles abajo."]),
 ("2) Definiciones",[
  "<b>«Servicios»</b>: la aplicación EduPlay Studio, el complemento de PowerPoint EduPlay, el servidor de IA de EduPlay y este sitio de juegos.",
  "<b>«Datos locales»</b>: datos que existen solo en tu equipo (proyectos, configuración, registros, memoria de IA).",
  "<b>«Datos transmitidos»</b>: datos enviados a servidores al usar Edubot o la publicación web."]),
 ("3) Datos almacenados en tu equipo",[
  "<b>Documents\\EduPlay</b> — proyectos, preguntas, exámenes de Word exportados, lista de enlaces publicados, configuración (incluida cualquier token de IA que ingreses tú).",
  "<b>%LOCALAPPDATA%\\EduPlayStudio</b> — cachés y registros de diagnóstico, incluidos crash.log y run.log.",
  "<b>%APPDATA%\\EduPlayStudio</b> — memoria de conversación de Edubot (ai_memory.json).",
  "Los registros permanecen en tu equipo. La desinstalación ofrece una opción para borrar todo lo anterior."]),
 ("4) Asistente de IA Edubot — datos que se envían",[
  "Cuando chateas con Edubot, se envía al servidor de IA de EduPlay (alojado en Render):",
  "<b>ID de dispositivo</b> y huella de máquina hasheada — para emitir claves de dispositivo y prevenir abusos. No contiene nombre, correo ni datos personales.",
  "<b>Contenido que envías</b> (mensajes, texto de preguntas, imágenes que adjuntas explícitamente) — para redactar preguntas, analizar imágenes, traducir, resumir.",
  "Memoria de conversación (resumen de sesión + retrato de preferencias de aprendizaje ≤ 800 caracteres) para que la IA responda en contexto.",
  "Puedes borrar la memoria de IA en cualquier momento con el comando <b>RESET_MEMORY</b> en el chat o eliminando <b>ai_memory.json</b>."]),
 ("5) Encargados externos",[
  "Al procesar una solicitud de IA, el servidor de EduPlay puede reenviar el contenido a proveedores de modelos externos bajo sus propias políticas:",
  "<b>Groq</b>, <b>Google Gemini</b>, <b>Nvidia NIM</b> y otros proveedores compatibles con OpenAI — procesan el texto/imagenes que envías para generar respuestas.",
  "<b>Render</b> — infraestructura del servidor de IA.",
  "<b>Firebase / Google Cloud</b> — almacena los juegos publicados (Firebase Hosting + Realtime Database).",
  "<b>Supabase</b> — tabla de registro de dispositivos (device_bindings).",
  "Si ingresas <b>tu propia clave API</b> en Configuración → IA, tu contenido va directamente al proveedor que elijas."]),
 ("6) Registro y eliminación de dispositivos",[
  "Cada máquina que ejecuta la app registra una fila en device_bindings (Supabase): ID de dispositivo, huella hasheada, versión, estado de la clave.",
  "Al desinstalar con la opción “eliminar configuración”, la app solicita <b>eliminar esa fila del servidor</b> — una reinstalación recibe una clave nueva. También puedes solicitar la eliminación manual por correo de soporte."]),
 ("7) Publicación web (enlaces de juego)",[
  "Al pulsar <b>Publicar en la web</b>, el juego (HTML + todas las imágenes/sonidos) se sube al Firebase Hosting de EduPlay y se crea un enlace público como <b>game.eduplay-studio.io.vn/&lt;código&gt;</b>.",
  "El enlace es <b>público</b> — cualquiera con él puede jugar, sin iniciar sesión; expira tras ~<b>15 días</b>; volver a publicar desde la misma máquina sobrescribe el enlace anterior.",
  "El contenido del juego es un dato que tú publicas activamente; eres responsable de que sea apropiado para los estudiantes."]),
 ("8) El complemento de PowerPoint &amp; este sitio",[
  "El complemento EduPlay se ejecuta localmente y solo se comunica con los servidores de EduPlay para cargar/presentar los juegos que pides.",
  "Este sitio no usa cookies publicitarias ni rastreadores de terceros; solo almacenamiento técnico mínimo (CDN/caché)."]),
 ("9) Conservación y eliminación",[
  "Datos locales: persisten hasta que los borres o desinstales con la opción de eliminación.",
  "Datos de IA en el servidor: las solicitudes se conservan solo transitoriamente para procesar; la memoria a largo plazo está en tu equipo (borrarla la elimina por completo).",
  "Juegos publicados: expiran automáticamente tras ~15 días.",
  "Filas de dispositivo: se eliminan al desinstalar con la opción, o a petición."]),
 ("10) Seguridad",[
  "Los canales usan HTTPS/TLS. Las claves de dispositivo se guardan localmente; las huellas solo se guardan hasheadas. El servidor de IA rota claves de proveedores y aplica límites de tasa contra abusos. Ningún sistema es 100% seguro — reporta vulnerabilidades según la política SECURITY del repositorio."]),
 ("11) Transferencias internacionales",[
  "El servidor de IA (Render) y Firebase/Supabase pueden procesar datos en regiones distintas a la tuya (principalmente EE. UU. / UE). Los datos transmitidos se limitan a lo que las funciones requieren, según las secciones 4–7."]),
 ("12) Tus derechos",[
  "Como los datos viven mayormente en tu equipo, siempre puedes: <b>ver, exportar, editar, eliminar</b> proyectos; <b>borrar la memoria de IA</b>; <b>eliminar configuración y datos</b> desde el desinstalador; <b>solicitar la eliminación del dispositivo</b> del servidor.",
  "Los derechos de acceso/rectificación/supresión/portabilidad se ejercen directamente con las herramientas de tu equipo, o por correo de soporte."]),
 ("13) Niños",[
  "EduPlay sirve a la educación; los estudiantes que juegan <b>nunca necesitan proporcionar datos personales</b>. No recolectamos a sabiendas datos de menores de 13 años. Docentes/padres gestionan los enlaces de juego."]),
 ("14) Cambios en esta política",[
  "Esta política puede actualizarse; la versión vigente siempre está en esta página con su “Fecha de vigencia”. Los cambios importantes se anunciarán en la app o en el sitio oficial."]),
 ("15) Contacto",[
  "<b>EduPlay Studio — VinCat</b><br>Correo: support@eduplay-studio.io.vn<br>Sitio: https://eduplay-studio.io.vn"]),
]),
"de": ("Datenschutzerklärung", [
 ("<b>Gültig ab:</b> 2026-12-13 · Gilt für die App EduPlay Studio, das EduPlay-PowerPoint-Add-in und die EduPlay-Spielewebsite (einschließlich dieser Domain).",),
 ("1) Kurzfassung",[
  "EduPlay Studio ist eine <b>lokale</b> Desktop-App. Projekte, Fragen, Bilder und Einstellungen — alles bleibt auf Ihrem Rechner und wird nie automatisch hochgeladen.",
  "Wir erheben <b>keine</b> personenbezogenen Daten für Verkauf oder Werbung. Kein Werbe-Tracking in der App oder auf dieser Website.",
  "Nur bei Nutzung des <b>KI-Assistenten (Edubot)</b> oder der <b>Web-Veröffentlichung</b> werden Daten an EduPlay-Server gesendet — Details unten."]),
 ("2) Begriffe",[
  "<b>„Dienste“</b>: die App EduPlay Studio, das EduPlay-PowerPoint-Add-in, der EduPlay-KI-Server und diese Spielewebsite.",
  "<b>„Lokale Daten“</b>: Daten, die nur auf Ihrem Rechner existieren (Projekte, Einstellungen, Protokolle, KI-Gedächtnis).",
  "<b>„Übertragene Daten“</b>: Daten, die bei Edubot oder Web-Veröffentlichung an Server gesendet werden."]),
 ("3) Auf Ihrem Rechner gespeicherte Daten",[
  "<b>Documents\\EduPlay</b> — Projekte, Fragen, exportierte Word-Klausuren, Liste der veröffentlichten Links, Einstellungen (einschließlich selbst eingegebener AI-Tokens).",
  "<b>%LOCALAPPDATA%\\EduPlayStudio</b> — Caches und Diagnoseprotokolle, einschließlich crash.log und run.log.",
  "<b>%APPDATA%\\EduPlayStudio</b> — Edubot-Konversationsgedächtnis (ai_memory.json).",
  "Protokolle bleiben auf Ihrem Rechner. Die Deinstallation bietet eine Option, alles oben Genannte zu löschen."]),
 ("4) KI-Assistent Edubot — gesendete Daten",[
  "Beim Chat mit Edubot werden Folgendes an den EduPlay-KI-Server (gehostet auf Render) gesendet:",
  "<b>Geräte-ID</b> und gehashter Maschinen-Fingerprint — zur Ausstellung von Geräteschlüsseln und gegen Missbrauch. Enthält weder Namen noch E-Mail oder personenbezogene Daten.",
  "<b>Von Ihnen gesendete Inhalte</b> (Nachrichten, Fragetexte, von Ihnen ausdrücklich angehängte Bilder) — zum Erstellen von Fragen, Bildanalyse, Übersetzung, Zusammenfassung.",
  "Konversationsgedächtnis (Sitzungszusammenfassung + Lernpräferenz-Profil ≤ 800 Zeichen), damit die KI im Kontext antwortet.",
  "Sie können das KI-Gedächtnis jederzeit mit dem Chat-Befehl <b>RESET_MEMORY</b> oder durch Löschen von <b>ai_memory.json</b> löschen."]),
 ("5) Externe Dienstleister",[
  "Bei der Verarbeitung einer KI-Anfrage kann der EduPlay-Server Inhalte an Drittanbieter-Modellprovider weiterleiten, deren eigene Richtlinien gelten:",
  "<b>Groq</b>, <b>Google Gemini</b>, <b>Nvidia NIM</b> und andere OpenAI-kompatible Anbieter — verarbeiten den von Ihnen gesendeten Text/Bilder, um Antworten zu erzeugen.",
  "<b>Render</b> — Infrastruktur des KI-Servers.",
  "<b>Firebase / Google Cloud</b> — speichert veröffentlichte Spiele (Firebase Hosting + Realtime Database).",
  "<b>Supabase</b> — Tabelle der Geräteregistrierung (device_bindings).",
  "Wenn Sie <b>ihren eigenen API-Schlüssel</b> unter Einstellungen → AI eingeben, geht Ihr Inhalt direkt an den gewählten Anbieter."]),
 ("6) Geräteregistrierung &amp; Entfernung",[
  "Jeder Rechner, auf dem die App läuft, registriert eine Zeile in device_bindings (Supabase): Geräte-ID, gehashter Fingerprint, Version, Schlüsselstatus.",
  "Bei Deinstallation mit der Option „Einstellungen löschen“ fordert die App <b>die Entfernung dieser Zeile</b> vom Server an — eine Neuinstallation erhält einen neuen Schlüssel. Manuelle Entfernung ist per Support-E-Mail möglich."]),
 ("7) Web-Veröffentlichung (Spiellinks)",[
  "Beim Klick auf <b>Im Web veröffentlichen</b> wird das Spiel (HTML + alle Bilder/Töne) zum EduPlay-Firebase-Hosting hochgeladen und ein öffentlicher Link wie <b>game.eduplay-studio.io.vn/&lt;code&gt;</b> erstellt.",
  "Der Link ist <b>öffentlich</b> — jeder mit dem Link kann spielen, ohne Anmeldung; er läuft nach ~<b>15 Tagen</b> ab; erneutes Veröffentlichen von derselben Maschine überschreibt den alten Link.",
  "Der Spielinhalt sind Daten, die Sie aktiv veröffentlichen; Sie sind dafür verantwortlich, dass er für Schüler geeignet ist."]),
 ("8) Das PowerPoint-Add-in &amp; diese Website",[
  "Das EduPlay-Add-in läuft lokal und kommuniziert mit EduPlay-Servern nur, um die angeforderten Spiele zu laden/anzuzeigen.",
  "Diese Website verwendet keine Werbe-Cookies und keine Drittanbieter-Tracker; nur minimaler technischer Speicher (CDN/Cache)."]),
 ("9) Speicherdauer &amp; Löschung",[
  "Lokale Daten: bleiben, bis Sie sie löschen oder mit Löschoption deinstallieren.",
  "KI-Daten auf unseren Servern: Anfragen werden nur vorübergehend zur Verarbeitung gehalten; das Langzeitgedächtnis liegt auf Ihrem Rechner (Löschen entfernt es vollständig).",
  "Veröffentlichte Spiele: laufen nach ~15 Tagen automatisch ab.",
  "Gerätezeilen: entfernt bei Deinstallation mit Löschoption oder auf Anfrage."]),
 ("10) Sicherheit",[
  "Kanäle nutzen HTTPS/TLS. Geräteschlüssel werden lokal gespeichert; Fingerprints nur gehasht. Der KI-Server rotiert Anbieter-Schlüssel und setzt Ratenbegrenzung gegen Missbrauch ein. Kein System ist zu 100 % sicher — melden Sie Schwachstellen gemäß der SECURITY-Richtlinie im Quellrepository."]),
 ("11) Internationale Übermittlung",[
  "Der KI-Server (Render) und Firebase/Supabase können Daten in anderen Regionen verarbeiten (hauptsächlich USA / EU). Übertragene Daten beschränken sich auf das, was die Funktionen benötigen (Abschnitte 4–7)."]),
 ("12) Ihre Rechte",[
  "Da die Daten meist auf Ihrem Rechner liegen, können Sie jederzeit: Projekte <b>ansehen, exportieren, bearbeiten, löschen</b>; das <b>KI-Gedächtnis löschen</b>; <b>Einstellungen &amp; Daten</b> über den Deinstaller entfernen; die <b>Geräteentfernung</b> vom Server anfordern.",
  "Rechte auf Auskunft/Berichtigung/Löschung/Datenübertragbarkeit werden direkt mit den Werkzeugen auf Ihrem Rechner oder per Support-E-Mail ausgeübt."]),
 ("13) Kinder",[
  "EduPlay dient der Bildung; Schüler, die Spiele spielen, müssen <b>keine personenbezogenen Daten angeben</b>. Wir erheben wissentlich keine Daten von Kindern unter 13. Lehrkräfte/Eltern verwalten die Spiellinks."]),
 ("14) Änderungen der Richtlinie",[
  "Diese Richtlinie kann aktualisiert werden; die aktuelle Version liegt immer auf dieser Seite mit dem „Gültig ab“-Datum. Wesentliche Änderungen werden in der App oder auf der offiziellen Website angekündigt."]),
 ("15) Kontakt",[
  "<b>EduPlay Studio — VinCat</b><br>E-Mail: support@eduplay-studio.io.vn<br>Website: https://eduplay-studio.io.vn"]),
]),
}

TERMS = {
"vi": ("Điều khoản sử dụng", [
 ("<b>Ngày hiệu lực:</b> 2026-12-13 · Áp dụng cho ứng dụng EduPlay Studio, Add-in PowerPoint EduPlay và các game được xuất bản qua trang này.",),
 ("1) Chấp nhận điều khoản",[
  "Bằng việc cài đặt hoặc sử dụng EduPlay Studio / dịch vụ EduPlay, bạn đồng ý với các Điều khoản này. Nếu không đồng ý, vui lòng gỡ cài đặt và ngừng sử dụng."]),
 ("2) Định nghĩa",[
  "<b>“App”</b>: phần mềm EduPlay Studio (desktop).",
  "<b>“Dịch vụ”</b>: app, máy chủ AI EduPlay, dịch vụ xuất bản web và trang chơi game này.",
  "<b>“Nội dung”</b>: dự án, câu hỏi, hình ảnh, âm thanh, game và mọi tài liệu bạn tạo hoặc đưa vào."]),
 ("3) Đối tượng sử dụng",[
  "App dành cho <b>giáo viên</b> soạn bài và <b>học sinh</b> chơi bài do giáo viên xuất bản.",
  "Cài đặt &amp; quản lý app là trách nhiệm của người lớn (giáo viên/phụ huynh)."]),
 ("4) Dịch vụ",[
  "<b>EduPlay Studio (app desktop)</b> — soạn câu hỏi, xem trước, xuất HTML/offline, xuất đề thi Word, xuất bản web.",
  "<b>Link chơi game công khai</b> — game lưu trên Firebase Hosting của EduPlay, hiệu lực ~15 ngày; xuất lại từ cùng máy ghi đè link cũ. Chúng tôi không bảo đảm duy trì link vĩnh viễn.",
  "<b>Trợ giảng AI (Edubot)</b> — dịch vụ tùy chọn, miễn phí ở mức khuyến nghị. Máy chủ AI của EduPlay (theo mã nguồn không công bố vì lý do bảo mật) không cam kết độ chính xác tuyệt đối — giáo viên cần rà soát nội dung AI tạo ra trước khi đưa vào bài dạy.",
  "<b>Add-in PowerPoint</b> — nhúng game vào slide, chạy cục bộ bằng WebView2. Cần Office đã kích hoạt."]),
 ("5) Nội dung của bạn",[
  "Dự án, câu hỏi, hình ảnh, âm thanh bạn soạn là <b>nội dung của bạn</b> — lưu cục bộ trên máy bạn.",
  "Khi bấm xuất bản web, bạn cấp cho EduPlay quyền lưu trữ nội dung đó trên Firebase Hosting để phát cho người chơi qua link công khai.",
  "<b>Bạn chịu trách nhiệm</b> đảm bảo nội dung phù hợp với lứa tuổi học sinh và không vi phạm quyền của bên thứ ba (bản quyền hình ảnh, âm thanh...)."]),
 ("6) Sử dụng được phép",[
  "<b>Được:</b> dùng cho giảng dạy, học tập, cá nhân, nghiên cứu, phi lợi nhuận.",
  "<b>Không được:</b> sử dụng thương mại khi chưa có thỏa thuận; bán app; thay thế/ẩn thông tin bản quyền; dùng AI để tạo nội dung vi phạm pháp luật, lừa đảo, chứa nội dung khiếm nhã hoặc không phù hợp trẻ em; cố gắng khai thác, gửi rác hay tấn công máy chủ EduPlay; truy cập trái phép hệ thống hoặc thu thập dữ liệu người dùng khác.",
  "Giấy phép đầy đủ: <b>PolyForm Noncommercial License 1.0.0</b> — xem LICENSE trong kho mã nguồn EduPlay-Studio."]),
 ("7) AI (Edubot)",[
  "Edubot là <b>công cụ hỗ trợ</b> — kết quả có thể sai; bạn kiểm tra trước khi dùng để giảng dạy/chấm điểm.",
  "Nội dung chat được xử lý qua máy chủ AI của EduPlay và (khi cần) các nhà cung cấp mô hình bên thứ ba — xem Chính sách bảo mật.",
  "Ký gửi quá tải (spam, lặp lại liên tục) có thể bị giới hạn tự động."]),
 ("8) Thay đổi dịch vụ",[
  "Chúng tôi có thể cập nhật, bổ sung hoặc ngừng từng tính năng (kể cả dịch vụ miễn phí) để cải thiện sản phẩm; các tính năng cốt lõi trong bản phát hành chính thức được bảo đảm theo CHANGELOG của bản đó."]),
 ("9) Tạm ngừng &amp; chấm dứt",[
  "Chúng tôi có thể tạm ngừng hoặc chấm dứt việc cấp key thiết bị/từ chối truy cập dịch vụ nếu vi phạm Điều khoản (spam, lạm dụng, nội dung vi phạm). Dữ liệu trên máy bạn vẫn thuộc về bạn."]),
 ("10) Miễn trừ &amp; giới hạn trách nhiệm",[
  "Dịch vụ được cung cấp “nguyên trạng”. EduPlay không bảo đảm dịch vụ không gián đoạn, không lỗi; không chịu trách nhiệm với thiệt hại gián tiếp phát sinh từ việc sử dụng app, link chơi game hay nội dung AI. Bạn tự chịu trách nhiệm sao lưu dự án (app đã có backup xoay vòng hỗ trợ)."]),
 ("11) Bồi hoàn",[
  "Bạn đồng ý bảo vệ EduPlay khỏi khiếu nại của bên thứ ba phát sinh từ nội dung bạn xuất bản hoặc cách bạn sử dụng dịch vụ trái Điều khoản."]),
 ("12) Luật áp dụng &amp; giải quyết tranh chấp",[
  "Điều khoản chịu sự điều chỉnh của pháp luật <b>Việt Nam</b>. Tranh chấp sẽ ưu tiên giải quyết qua thương lượng; nếu không thành, tòa án có thẩm quyền tại Việt Nam giải quyết."]),
 ("13) Thay đổi điều khoản",[
  "Điều khoản có thể được cập nhật theo thời gian; tiếp tục sử dụng sau thay đổi đồng nghĩa chấp nhận phiên bản mới."]),
 ("14) Liên hệ",[
  "<b>EduPlay Studio — VinCat</b><br>Email: support@eduplay-studio.io.vn<br>Website: https://eduplay-studio.io.vn"]),
]),
"en": ("Terms of Use", [
 ("<b>Effective date:</b> 2026-12-13 · Applies to the EduPlay Studio application, the EduPlay PowerPoint add-in and games published through this site.",),
 ("1) Acceptance of terms",[
  "By installing or using EduPlay Studio / the EduPlay services, you agree to these Terms. If you do not agree, please uninstall and stop using them."]),
 ("2) Definitions",[
  "<b>“App”</b>: the EduPlay Studio desktop software.",
  "<b>“Services”</b>: the app, the EduPlay AI server, the web publishing service and this game site.",
  "<b>“Content”</b>: projects, questions, images, audio, games and any material you create or import."]),
 ("3) Who may use it",[
  "The app is intended for <b>teachers</b> authoring lessons and <b>students</b> playing lessons teachers publish.",
  "Installing &amp; managing the app is the responsibility of an adult (teacher/parent)."]),
 ("4) The services",[
  "<b>EduPlay Studio (desktop app)</b> — author questions, preview, export offline HTML, export Word exams, publish to the web.",
  "<b>Public game links</b> — games are stored on EduPlay's Firebase Hosting and remain playable for ~15 days; re-exporting from the same machine overwrites the old link. We do not guarantee links are kept forever.",
  "<b>Edubot AI assistant</b> — an optional service, free at recommended usage. The EduPlay AI server (source not published for security reasons) does not guarantee perfect accuracy — teachers should review AI-generated content before teaching with it.",
  "<b>PowerPoint add-in</b> — embeds games into slides, runs locally via WebView2. Requires activated Office."]),
 ("5) Your content",[
  "Projects, questions, images and audio you author are <b>your content</b> — stored locally on your machine.",
  "When you publish to the web, you grant EduPlay the right to store that content on Firebase Hosting to serve it to players via the public link.",
  "<b>You are responsible</b> for keeping content age-appropriate for students and non-infringing of third-party rights (image/audio copyrights...)."]),
 ("6) Permitted use",[
  "<b>Allowed:</b> use for teaching, learning, personal, research and non-profit purposes.",
  "<b>Not allowed:</b> commercial use without an agreement; selling the app; removing/obscuring license notices; using AI to produce unlawful, deceptive, indecent or child-inappropriate content; probing, spamming or attacking EduPlay servers; unauthorized access or harvesting other users' data.",
  "Full license: <b>PolyForm Noncommercial License 1.0.0</b> — see LICENSE in the EduPlay-Studio source repository."]),
 ("7) AI (Edubot)",[
  "Edubot is an <b>assistive tool</b> — results can be wrong; review before teaching or grading with them.",
  "Chat content is processed by the EduPlay AI server and (when needed) third-party model providers — see the Privacy Policy.",
  "Overloading (spam, repeated rapid sending) may be automatically rate-limited."]),
 ("8) Changes to the services",[
  "We may update, add or discontinue individual features (including free services) to improve the product; the core features of an official release are guaranteed per that release's CHANGELOG."]),
 ("9) Suspension &amp; termination",[
  "We may suspend or terminate device keys / refuse service access if these Terms are violated (spam, abuse, unlawful content). Data on your machine remains yours."]),
 ("10) Disclaimer &amp; limitation of liability",[
  "The services are provided “as is”. EduPlay does not warrant uninterrupted, error-free service and is not liable for indirect damages arising from use of the app, game links or AI content. You are responsible for backing up projects (the app provides rotating backups)."]),
 ("11) Indemnity",[
  "You agree to defend EduPlay against third-party claims arising from content you publish or from your use of the services in breach of these Terms."]),
 ("12) Governing law &amp; disputes",[
  "These Terms are governed by the laws of <b>Vietnam</b>. Disputes will first be settled by negotiation; failing that, the competent courts of Vietnam decide."]),
 ("13) Changes to terms",[
  "These Terms may be updated over time; continued use after a change constitutes acceptance of the new version."]),
 ("14) Contact",[
  "<b>EduPlay Studio — VinCat</b><br>Email: support@eduplay-studio.io.vn<br>Website: https://eduplay-studio.io.vn"]),
]),
"fr": ("Conditions d’utilisation", [
 ("<b>Date d’effet :</b> 2026-12-13 · S’applique à l’application EduPlay Studio, au module PowerPoint EduPlay et aux jeux publiés via ce site.",),
 ("1) Acceptation des conditions",[
  "En installant ou en utilisant EduPlay Studio / les services EduPlay, vous acceptez les présentes Conditions. Sinon, veuillez désinstaller et cesser de les utiliser."]),
 ("2) Définitions",[
  "<b>« Application »</b> : le logiciel de bureau EduPlay Studio.",
  "<b>« Services »</b> : l’application, le serveur IA EduPlay, le service de publication web et ce site de jeux.",
  "<b>« Contenu »</b> : projets, questions, images, sons, jeux et tout élément que vous créez ou importez."]),
 ("3) Public concerné",[
  "L’application est destinée aux <b>enseignants</b> qui créent des leçons et aux <b>élèves</b> qui jouent aux leçons publiées.",
  "L’installation et la gestion de l’application relèvent de la responsabilité d’un adulte (enseignant/parent)."]),
 ("4) Les services",[
  "<b>EduPlay Studio (application de bureau)</b> — rédaction de questions, aperçu, export HTML hors ligne, export d’examens Word, publication web.",
  "<b>Liens de jeu publics</b> — les jeux sont stockés sur le Firebase Hosting d’EduPlay et restent jouables ~15 jours ; republier depuis la même machine remplace l’ancien lien. Nous ne garantissons pas la conservation définitive des liens.",
  "<b>Assistant IA Edubot</b> — service facultatif, gratuit à l’usage recommandé. Le serveur IA d’EduPlay (code non publié pour des raisons de sécurité) ne garantit pas une exactitude parfaite — les enseignants doivent relire le contenu généré par l’IA avant de l’enseigner.",
  "<b>Module PowerPoint</b> — intègre les jeux dans les diapositives, exécution locale via WebView2. Office activé requis."]),
 ("5) Votre contenu",[
  "Les projets, questions, images et sons que vous créez sont <b>votre contenu</b> — stockés localement sur votre machine.",
  "En publiant sur le web, vous accordez à EduPlay le droit de stocker ce contenu sur Firebase Hosting pour le servir aux joueurs via le lien public.",
  "<b>Vous êtes responsable</b> de l’adéquation du contenu avec l’âge des élèves et du respect des droits de tiers (droits d’auteur image/son...)."]),
 ("6) Usage autorisé",[
  "<b>Autorisé :</b> enseignement, apprentissage, usage personnel, recherche et non lucratif.",
  "<b>Interdit :</b> usage commercial sans accord ; vente de l’application ; suppression/masquage des mentions de licence ; utilisation de l’IA pour produire des contenus illégaux, trompeurs, indécents ou inadaptés aux enfants ; sondage, spam ou attaque des serveurs EduPlay ; accès non autorisé ou collecte de données d’autres utilisateurs.",
  "Licence complète : <b>PolyForm Noncommercial License 1.0.0</b> — voir LICENSE dans le dépôt EduPlay-Studio."]),
 ("7) IA (Edubot)",[
  "Edubot est un <b>outil d’assistance</b> — les résultats peuvent être erronés ; relisez-les avant d’enseigner ou d’évaluer avec.",
  "Le contenu du chat est traité par le serveur IA d’EduPlay et (si besoin) des fournisseurs de modèles tiers — voir la Politique de confidentialité.",
  "La surcharge (spam, envois rapides répétés) peut être automatiquement limitée."]),
 ("8) Évolution des services",[
  "Nous pouvons mettre à jour, ajouter ou arrêter des fonctionnalités (y compris gratuites) pour améliorer le produit ; les fonctionnalités clés d’une version officielle sont garanties selon le CHANGELOG de cette version."]),
 ("9) Suspension &amp; résiliation",[
  "Nous pouvons suspendre ou résilier les clés d’appareil / refuser l’accès aux services en cas de violation des Conditions (spam, abus, contenu illégal). Les données sur votre machine restent les vôtres."]),
 ("10) Avertissement &amp; limitation de responsabilité",[
  "Les services sont fournis « en l’état ». EduPlay ne garantit pas un service ininterrompu, sans erreur, et n’est pas responsable des dommages indirects liés à l’usage de l’application, des liens de jeu ou du contenu IA. Vous êtes responsable de la sauvegarde de vos projets (l’application fournit des sauvegardes tournantes)."]),
 ("11) Garantie",[
  "Vous acceptez de protéger EduPlay contre les réclamations de tiers découlant du contenu que vous publiez ou d’une utilisation des services en violation des Conditions."]),
 ("12) Droit applicable &amp; litiges",[
  "Les présentes Conditions sont régies par le droit <b>vietnamien</b>. Les litiges seront d’abord traités par négociation ; à défaut, les tribunaux compétents du Vietnam tranchent."]),
 ("13) Modifications des conditions",[
  "Les Conditions peuvent évoluer ; la poursuite de l’utilisation après modification vaut acceptation de la nouvelle version."]),
 ("14) Contact",[
  "<b>EduPlay Studio — VinCat</b><br>E-mail : support@eduplay-studio.io.vn<br>Site : https://eduplay-studio.io.vn"]),
]),
"es": ("Términos de uso", [
 ("<b>Fecha de vigencia:</b> 2026-12-13 · Aplica a la aplicación EduPlay Studio, el complemento de PowerPoint EduPlay y los juegos publicados a través de este sitio.",),
 ("1) Aceptación de los términos",[
  "Al instalar o usar EduPlay Studio / los servicios de EduPlay, aceptas estos Términos. Si no estás de acuerdo, desinstala y deja de usarlos."]),
 ("2) Definiciones",[
  "<b>«App»</b>: el software de escritorio EduPlay Studio.",
  "<b>«Servicios»</b>: la app, el servidor de IA de EduPlay, el servicio de publicación web y este sitio de juegos.",
  "<b>«Contenido»</b>: proyectos, preguntas, imágenes, audios, juegos y cualquier material que crees o importes."]),
 ("3) Usuarios previstos",[
  "La app está pensada para <b>docentes</b> que crean lecciones y <b>estudiantes</b> que juegan las lecciones publicadas.",
  "Instalar y administrar la app es responsabilidad de un adulto (docente/padre)."]),
 ("4) Los servicios",[
  "<b>EduPlay Studio (app de escritorio)</b> — crear preguntas, previsualizar, exportar HTML sin conexión, exportar exámenes de Word, publicar en la web.",
  "<b>Enlaces públicos de juego</b> — los juegos se almacenan en el Firebase Hosting de EduPlay y siguen jugables ~15 días; volver a publicar desde la misma máquina sobrescribe el enlace anterior. No garantizamos que los enlaces se conserven para siempre.",
  "<b>Asistente de IA Edubot</b> — servicio opcional, gratuito en el uso recomendado. El servidor de IA de EduPlay (código no publicado por razones de seguridad) no garantiza precisión perfecta — los docentes deben revisar el contenido generado por la IA antes de enseñarlo.",
  "<b>Complemento de PowerPoint</b> — inserta juegos en diapositivas, se ejecuta localmente vía WebView2. Requiere Office activado."]),
 ("5) Tu contenido",[
  "Los proyectos, preguntas, imágenes y audios que crees son <b>tu contenido</b> — almacenado localmente en tu equipo.",
  "Al publicar en la web, otorgas a EduPlay el derecho de almacenar ese contenido en Firebase Hosting para servirlo a los jugadores vía el enlace público.",
  "<b>Eres responsable</b> de que el contenido sea apropiado para la edad de los estudiantes y no infrinja derechos de terceros (derechos de autor de imágenes/audios...)."]),
 ("6) Uso permitido",[
  "<b>Permitido:</b> uso para enseñanza, aprendizaje, personal, investigación y sin fines de lucro.",
  "<b>No permitido:</b> uso comercial sin acuerdo; vender la app; quitar/ocultar avisos de licencia; usar la IA para generar contenido ilegal, engañoso, indecente o inapropiado para menores; sondear, enviar spam o atacar los servidores de EduPlay; acceso no autorizado o recolección de datos de otros usuarios.",
  "Licencia completa: <b>PolyForm Noncommercial License 1.0.0</b> — ver LICENSE en el repositorio EduPlay-Studio."]),
 ("7) IA (Edubot)",[
  "Edubot es una <b>herramienta de apoyo</b> — los resultados pueden ser erróneos; revísalos antes de enseñar o calificar con ellos.",
  "El contenido del chat se procesa en el servidor de IA de EduPlay y (según sea necesario) en proveedores de modelos externos — ver la Política de privacidad.",
  "La sobrecarga (spam, envíos rápidos repetidos) puede limitarse automáticamente."]),
 ("8) Cambios en los servicios",[
  "Podemos actualizar, añadir o descontinuar funciones individuales (incluidas las gratuitas) para mejorar el producto; las funciones esenciales de una versión oficial están garantizadas según el CHANGELOG de esa versión."]),
 ("9) Suspensión &amp; terminación",[
  "Podemos suspender o terminar claves de dispositivo / rechazar el acceso a los servicios si se violan estos Términos (spam, abuso, contenido ilegal). Los datos en tu equipo siguen siendo tuyos."]),
 ("10) Descargo &amp; limitación de responsabilidad",[
  "Los servicios se proporcionan “tal cual”. EduPlay no garantiza un servicio sin interrupciones ni errores, y no responde por daños indirectos derivados del uso de la app, los enlaces de juego o el contenido de la IA. Eres responsable de respaldar tus proyectos (la app incluye copias rotativas)."]),
 ("11) Indemnización",[
  "Aceptas defender a EduPlay frente a reclamos de terceros derivados del contenido que publicas o del uso de los servicios en violación de estos Términos."]),
 ("12) Ley aplicable &amp; disputas",[
  "Estos Términos se rigen por las leyes de <b>Vietnam</b>. Las disputas se resolverán primero por negociación; de lo contrario, los tribunales competentes de Vietnam decidirán."]),
 ("13) Cambios en los términos",[
  "Estos Términos pueden actualizarse con el tiempo; el uso continuado tras un cambio implica la aceptación de la nueva versión."]),
 ("14) Contacto",[
  "<b>EduPlay Studio — VinCat</b><br>Correo: support@eduplay-studio.io.vn<br>Sitio: https://eduplay-studio.io.vn"]),
]),
"de": ("Nutzungsbedingungen", [
 ("<b>Gültig ab:</b> 2026-12-13 · Gilt für die App EduPlay Studio, das EduPlay-PowerPoint-Add-in und über diese Website veröffentlichte Spiele.",),
 ("1) Annahme der Bedingungen",[
  "Mit der Installation oder Nutzung von EduPlay Studio / den EduPlay-Diensten akzeptieren Sie diese Bedingungen. Falls nicht, deinstallieren Sie die Software und hören Sie auf, sie zu nutzen."]),
 ("2) Begriffe",[
  "<b>„App“</b>: die Desktop-Software EduPlay Studio.",
  "<b>„Dienste“</b>: die App, der EduPlay-KI-Server, der Web-Veröffentlichungsdienst und diese Spielewebsite.",
  "<b>„Inhalte“</b>: Projekte, Fragen, Bilder, Audios, Spiele und alles, was Sie erstellen oder importieren."]),
 ("3) Zielgruppe",[
  "Die App ist für <b>Lehrkräfte</b> (Erstellen von Unterricht) und <b>Schüler</b> (Spielen der veröffentlichten Lektionen) vorgesehen.",
  "Installation und Verwaltung der App obliegen einer erwachsenen Person (Lehrkraft/Elternteil)."]),
 ("4) Die Dienste",[
  "<b>EduPlay Studio (Desktop-App)</b> — Fragen erstellen, Vorschau, Offline-HTML-Export, Word-Klausurexport, Web-Veröffentlichung.",
  "<b>Öffentliche Spiellinks</b> — Spiele liegen auf dem EduPlay-Firebase-Hosting und bleiben ~15 Tage spielbar; erneutes Veröffentlichen von derselben Maschine überschreibt den alten Link. Wir garantieren keine dauerhafte Aufbewahrung der Links.",
  "<b>KI-Assistent Edubot</b> — optionaler Dienst, im empfohlenen Umfang kostenlos. Der EduPlay-KI-Server (Quellcode aus Sicherheitsgründen nicht veröffentlicht) garantiert keine perfekte Genauigkeit — Lehrkräfte sollten KI-Inhalte vor dem Unterricht prüfen.",
  "<b>PowerPoint-Add-in</b> — bettet Spiele in Folien ein, läuft lokal über WebView2. Aktiviertes Office erforderlich."]),
 ("5) Ihre Inhalte",[
  "Von Ihnen erstellte Projekte, Fragen, Bilder und Audios sind <b>Ihre Inhalte</b> — lokal auf Ihrem Rechner gespeichert.",
  "Mit der Web-Veröffentlichung räumen Sie EduPlay das Recht ein, diese Inhalte auf dem Firebase-Hosting zu speichern, um sie über den öffentlichen Link auszuliefern.",
  "<b>Sie sind verantwortlich</b> dafür, dass Inhalte altersgerecht für Schüler sind und keine Rechte Dritter verletzen (Bild-/Audio-Urheberrechte...)."]),
 ("6) Zulässige Nutzung",[
  "<b>Erlaubt:</b> Nutzung für Unterricht, Lernen, privat, Forschung und gemeinnützig.",
  "<b>Nicht erlaubt:</b> kommerzielle Nutzung ohne Vereinbarung; Verkauf der App; Entfernen/Verbergen von Lizenzhinweisen; Nutzung der KI für rechtswidrige, täuschende, unangemessene oder kindgeeignete Inhalte verletzende Erzeugnisse; Ausspähen, Spammen oder Angriffe auf EduPlay-Server; unbefugter Zugriff oder Datensammeln anderer Nutzer.",
  "Vollständige Lizenz: <b>PolyForm Noncommercial License 1.0.0</b> — siehe LICENSE im EduPlay-Studio-Repository."]),
 ("7) KI (Edubot)",[
  "Edubot ist ein <b>Hilfswerkzeug</b> — Ergebnisse können falsch sein; vor Unterricht oder Bewertung prüfen.",
  "Chat-Inhalte werden vom EduPlay-KI-Server und (bei Bedarf) Drittanbieter-Modellprovidern verarbeitet — siehe Datenschutzerklärung.",
  "Überlastung (Spam, schnelle Wiederholungen) kann automatisch begrenzt werden."]),
 ("8) Änderungen der Dienste",[
  "Wir können einzelne Funktionen (auch kostenlose) aktualisieren, ergänzen oder einstellen, um das Produkt zu verbessern; Kernfunktionen einer offiziellen Version sind gemäß deren CHANGELOG garantiert."]),
 ("9) Sperrung &amp; Beendigung",[
  "Wir können Geräteschlüssel sperren / den Dienstzugriff verweigern, wenn diese Bedingungen verletzt werden (Spam, Missbrauch, rechtswidrige Inhalte). Daten auf Ihrem Rechner bleiben Ihre."]),
 ("10) Haftungsausschluss &amp; Haftungsbeschränkung",[
  "Die Dienste werden „wie besehen“ bereitgestellt. EduPlay garantiert keinen unterbrechungsfreien, fehlerfreien Dienst und haftet nicht für indirekte Schäden aus der Nutzung der App, Spiellinks oder KI-Inhalte. Sie sind für die Sicherung Ihrer Projekte verantwortlich (die App bietet rotierende Backups)."]),
 ("11) Freistellung",[
  "Sie stellen EduPlay von Ansprüchen Dritter frei, die aus von Ihnen veröffentlichten Inhalten oder einer condiçõeswidrigen Nutzung der Dienste entstehen."]),
 ("12) Anwendbares Recht &amp; Streitigkeiten",[
  "Diese Bedingungen unterliegen dem Recht <b>Vietnams</b>. Streitigkeiten werden zunächst einvernehmlich gelöst; andernfalls entscheiden die zuständigen Gerichte Vietnams."]),
 ("13) Änderungen der Bedingungen",[
  "Diese Bedingungen können geändert werden; die fortgesetzte Nutzung nach einer Änderung gilt als Annahme der neuen Fassung."]),
 ("14) Kontakt",[
  "<b>EduPlay Studio — VinCat</b><br>E-Mail: support@eduplay-studio.io.vn<br>Website: https://eduplay-studio.io.vn"]),
]),
}

def page_legal(lang, data, kind):
    title, sections = data[lang]; t = T[lang]
    blocks = []
    for entry in sections:
        if isinstance(entry, str):
            blocks.append(f'<div class="section"><p>{entry}</p></div>')
            continue
        if len(entry) == 1:
            blocks.append(f'<div class="section"><p>{entry[0]}</p></div>')
            continue
        head_txt, items = entry
        inner = "".join(f"<li>{x}</li>" for x in items) if len(items) > 1 else "".join(f"<p>{x}</p>" for x in items)
        blocks.append(f'<div class="section"><h2>{head_txt}</h2>{inner}</div>')
    body = f"""{top(lang, t, kind)}
    <div class="head"><h1>{title}</h1><p>{sections[0][0] if isinstance(sections[0], str) or len(sections[0]) == 1 else sections[0][1][0]}</p></div>
    {"".join(blocks[1:])}
{foot(lang, t)}"""
    return head(lang, title, title, kind) + body
