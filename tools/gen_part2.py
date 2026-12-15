# -*- coding: utf-8 -*-
# PART 2 appended to gen_game_site.py by tools/merge_parts.py

SAPP = {
"vi": {
 "title":"Hỗ trợ app — EduPlay Studio",
 "h1":"🖥️ Cài đặt &amp; sử dụng app",
 "hp":"EduPlay Studio 1.0.0 (bản chính thức) · Windows 10/11 64-bit",
 "s1":"1) Yêu cầu hệ thống",
 "s1_l":["Windows 10 (17763+) hoặc Windows 11, 64-bit.","RAM ≥ 4 GB (khuyến nghị 8 GB), ổ trống ≥ 1 GB.","PowerPoint 2016+ (tùy chọn — để dùng Add-in) và Office đã kích hoạt.","Internet chỉ cần cho <b>Edubot (AI)</b> và <b>xuất bản web</b> — soạn bài, chơi offline, xuất đề thi Word không cần mạng."],
 "s2":"2) Cài đặt",
 "s2_l":["Tải <b>EduPlay-Studio-1.0.0-Official-Setup.exe</b> (link trên trang chủ).","Chạy file cài đặt — chọn tiếng Việt hoặc tiếng Anh, chọn tùy chọn (shortcut Desktop, gán file .eduplay, thêm PATH, tường lửa).","Nếu Windows SmartScreen hỏi lần đầu: bấm <b>More info → Run anyway</b>. File có chữ ký số, tải đúng link trên trang chủ là an toàn.","Mở app — không cần cấu hình gì thêm để bắt đầu soạn bài."],
 "b_download":"⬇ Tải EduPlay Studio",
 "s3":"3) Trợ giảng AI (Edubot)",
 "s3_l":["<b>Không cần API key</b> — app tự đăng ký thiết bị và nhận key từ máy chủ AI của EduPlay.","Lần đầu hoặc máy chủ đang “tỉnh giấc” (free tier ngủ sau ~15 phút) có thể chậm vài giây — gửi lại tin nhắn là được; app chủ động làm ấm máy chủ khi mở app.","Khi AI đang làm việc, mỗi pha đều có hiệu ứng trạng thái trong chat — không có tin “rác” giữa chừng, chỉ kết quả cuối là tin nhắn.","Không kết nối được? App tự thử chuỗi máy chủ dự phòng theo thứ tự và báo tiến trình từng bước. Bấm <b>Test AI Server</b> trong ⚙️ Cài đặt để kiểm tra nhanh.","Xóa bộ nhớ AI: gõ <b>RESET_MEMORY</b> trong chat."],
 "s4":"4) Dữ liệu &amp; backup",
 "s4_l":["Dự án lưu tại <b>Documents\\EduPlay\\Projects</b>; đề xuất Word tại <b>Documents\\EduPlay\\Exports</b>.","Mỗi lần lưu đều tạo <b>backup xoay vòng</b> — file hỏng sẽ được tự khôi phục từ backup hợp lệ mới nhất.","Gỡ cài đặt có thể chọn <b>giữ</b> hoặc <b>xóa</b> toàn bộ dữ liệu (mặc định giữ)."],
 "s5":"5) Xử lý lỗi thường gặp",
 "faqs":[("❌ File cài đặt bị chặn / SmartScreen","Chọn “More info → Run anyway”. Kiểm tra đúng link tải trên trang chủ. Cân nhắc thêm thư mục cài đặt vào Exclusions của Windows Defender."),
 ("❌ Edubot không trả lời","Kiểm tra Internet (Edubot là tính năng duy nhất cần mạng). Gửi lại tin nhắn sau vài giây. Chạy <b>Test AI Server</b> trong ⚙️ Cài đặt. Khởi động lại app để đăng ký lại thiết bị. Log chi tiết: %LOCALAPPDATA%\\EduPlayStudio\\logs\\run.log."),
 ("❌ Xuất bản web không được / link không mở","Cần Internet khi xuất bản. Link chơi game công khai ~15 ngày; xuất lại từ cùng một máy sẽ ghi đè link cũ (không tạo link trùng lặp). Xem danh sách link đã xuất: trong app."),
 ("❌ App mở lên tự tắt / lỗi lạ","Gửi file %LOCALAPPDATA%\\EduPlayStudio\\logs\\crash.log cho chúng tôi qua email kèm mô tả thao tác trước khi lỗi."),
 ("❌ Cài lại có bị mất key AI?","Không cần lo — gỡ cài đặt (chọn xóa cài đặt) sẽ gửi yêu cầu xóa thiết bị cũ khỏi máy chủ; cài lại sẽ được cấp key mới tự động.")],
},
"en": {
 "title":"App support — EduPlay Studio",
 "h1":"🖥️ Install &amp; use the app",
 "hp":"EduPlay Studio 1.0.0 (official) · Windows 10/11 64-bit",
 "s1":"1) System requirements",
 "s1_l":["Windows 10 (17763+) or Windows 11, 64-bit.","RAM ≥ 4 GB (8 GB recommended), 1 GB free disk.","PowerPoint 2016+ (optional — for the add-in) and activated Office.","Internet is only needed for <b>Edubot (AI)</b> and <b>web publishing</b> — authoring, offline play and Word exam export work offline."],
 "s2":"2) Install",
 "s2_l":["Download <b>EduPlay-Studio-1.0.0-Official-Setup.exe</b> (link on the home page).","Run the installer — pick Vietnamese or English, choose options (desktop shortcut, .eduplay file association, PATH, firewall).","If Windows SmartScreen asks the first time: click <b>More info → Run anyway</b>. The file is digitally signed and safe when downloaded from the official link.","Open the app — no extra configuration needed to start authoring."],
 "b_download":"⬇ Download EduPlay Studio",
 "s3":"3) Edubot AI assistant",
 "s3_l":["<b>No API key needed</b> — the app registers the device itself and receives a key from EduPlay's AI server.","First use or a server waking up (free tier sleeps after ~15 minutes) can be slow for a few seconds — just send again; the app warms the server when opened.","While the AI works, every phase shows a status effect in chat — no junk messages in between; only the final result becomes a message.","Can't connect? The app tries its fallback servers in order and reports progress step by step. Click <b>Test AI Server</b> in ⚙️ Settings for a quick check.","Clear AI memory: type <b>RESET_MEMORY</b> in chat."],
 "s4":"4) Data &amp; backups",
 "s4_l":["Projects live in <b>Documents\\EduPlay\\Projects</b>; Word exams in <b>Documents\\EduPlay\\Exports</b>.","Every save creates a <b>rotating backup</b> — a corrupted file is auto-restored from the newest valid backup.","Uninstalling lets you <b>keep</b> or <b>delete</b> all data (keep by default)."],
 "s5":"5) Common troubleshooting",
 "faqs":[("❌ Installer blocked / SmartScreen","Choose “More info → Run anyway”. Make sure you used the official download link. Consider adding the install folder to Windows Defender Exclusions."),
 ("❌ Edubot doesn't answer","Check your Internet (Edubot is the only feature that needs it). Send again after a few seconds. Run <b>Test AI Server</b> in ⚙️ Settings. Restart the app to re-register the device. Detailed log: %LOCALAPPDATA%\\EduPlayStudio\\logs\\run.log."),
 ("❌ Web publishing fails / link won't open","Internet is required when publishing. Game links are public for ~15 days; re-exporting from the same machine overwrites the old link (no duplicate links). See the list of published links in the app."),
 ("❌ App closes by itself / strange errors","Send %LOCALAPPDATA%\\EduPlayStudio\\logs\\crash.log to us by email, with a description of what you did before the error."),
 ("❌ Will reinstalling lose the AI key?","No worries — uninstalling (with “delete settings”) asks the server to remove the old device; a fresh install automatically gets a new key.")],
},
"fr": {
 "title":"Assistance application — EduPlay Studio",
 "h1":"🖥️ Installer &amp; utiliser l’application",
 "hp":"EduPlay Studio 1.0.0 (officielle) · Windows 10/11 64 bits",
 "s1":"1) Configuration requise",
 "s1_l":["Windows 10 (17763+) ou Windows 11, 64 bits.","RAM ≥ 4 Go (8 Go recommandé), 1 Go d’espace disque.","PowerPoint 2016+ (facultatif — pour le module) et Office activé.","Internet n’est nécessaire que pour <b>Edubot (IA)</b> et la <b>publication web</b> — la création, le jeu hors ligne et l’export Word fonctionnent hors ligne."],
 "s2":"2) Installation",
 "s2_l":["Téléchargez <b>EduPlay-Studio-1.0.0-Official-Setup.exe</b> (lien sur la page d’accueil).","Exécutez l’installateur — choisissez la langue puis les options (raccourci bureau, association de fichiers .eduplay, PATH, pare-feu).","Si Windows SmartScreen demande au premier lancement : cliquez <b>More info → Run anyway</b>. Le fichier est signé et sûr s’il provient du lien officiel.","Ouvrez l’application — aucune configuration supplémentaire n’est nécessaire."],
 "b_download":"⬇ Télécharger EduPlay Studio",
 "s3":"3) Assistant IA Edubot",
 "s3_l":["<b>Aucune clé API nécessaire</b> — l’application enregistre l’appareil et reçoit une clé du serveur IA d’EduPlay.","Première utilisation ou serveur qui se réveille (offre gratuite en veille après ~15 minutes) : quelques secondes de latence — renvoyez simplement le message ; l’application préchauffe le serveur à l’ouverture.","Pendant que l’IA travaille, chaque phase affiche un état dans le chat — aucun message parasite ; seul le résultat final devient un message.","Connexion impossible ? L’application essaie ses serveurs de secours dans l’ordre et affiche la progression. Cliquez <b>Test AI Server</b> dans ⚙️ Paramètres pour un test rapide.","Effacer la mémoire IA : tapez <b>RESET_MEMORY</b> dans le chat."],
 "s4":"4) Données &amp; sauvegardes",
 "s4_l":["Les projets sont dans <b>Documents\\EduPlay\\Projects</b> ; les examens Word dans <b>Documents\\EduPlay\\Exports</b>.","Chaque enregistrement crée une <b>sauvegarde tournante</b> — un fichier corrompu est restauré depuis la sauvegarde valide la plus récente.","La désinstallation permet de <b>conserver</b> ou <b>supprimer</b> toutes les données (conservées par défaut)."],
 "s5":"5) Dépannage courant",
 "faqs":[("❌ Installateur bloqué / SmartScreen","Choisissez « More info → Run anyway ». Vérifiez que vous utilisez le lien officiel. Envisagez d’ajouter le dossier d’installation aux exclusions de Windows Defender."),
 ("❌ Edubot ne répond pas","Vérifiez Internet (Edubot est la seule fonction qui le nécessite). Renvoyez le message après quelques secondes. Lancez <b>Test AI Server</b> dans ⚙️ Paramètres. Redémarrez l’application pour réenregistrer l’appareil. Journal : %LOCALAPPDATA%\\EduPlayStudio\\logs\\run.log."),
 ("❌ La publication web échoue / le lien ne s’ouvre pas","Internet est requis pour publier. Les liens de jeu sont publics ~15 jours ; republier depuis la même machine remplace l’ancien lien. La liste des liens publiés est dans l’application."),
 ("❌ L’application se ferme seule / erreurs étranges","Envoyez %LOCALAPPDATA%\\EduPlayStudio\\logs\\crash.log par e-mail avec la description de ce que vous faisiez avant l’erreur."),
 ("❌ Réinstaller fait-il perdre la clé IA ?","Aucun souci — la désinstallation (avec suppression des paramètres) demande au serveur de retirer l’ancien appareil ; une nouvelle installation reçoit automatiquement une nouvelle clé.")],
},
"es": {
 "title":"Soporte de la app — EduPlay Studio",
 "h1":"🖥️ Instalar y usar la app",
 "hp":"EduPlay Studio 1.0.0 (oficial) · Windows 10/11 64 bits",
 "s1":"1) Requisitos del sistema",
 "s1_l":["Windows 10 (17763+) o Windows 11, 64 bits.","RAM ≥ 4 GB (8 GB recomendado), 1 GB de disco libre.","PowerPoint 2016+ (opcional — para el complemento) y Office activado.","Internet solo se necesita para <b>Edubot (IA)</b> y la <b>publicación web</b> — crear, jugar sin conexión y exportar exámenes de Word funcionan sin conexión."],
 "s2":"2) Instalación",
 "s2_l":["Descarga <b>EduPlay-Studio-1.0.0-Official-Setup.exe</b> (enlace en la página principal).","Ejecuta el instalador — elige el idioma y las opciones (acceso directo, asociación de archivos .eduplay, PATH, firewall).","Si Windows SmartScreen pregunta la primera vez: pulsa <b>More info → Run anyway</b>. El archivo está firmado y es seguro si proviene del enlace oficial.","Abre la app — no se necesita ninguna configuración adicional."],
 "b_download":"⬇ Descargar EduPlay Studio",
 "s3":"3) Asistente IA Edubot",
 "s3_l":["<b>No se necesita clave API</b> — la app registra el dispositivo y recibe una clave del servidor de IA de EduPlay.","El primer uso o un servidor “despertando” (nivel gratis duerme tras ~15 minutos) puede tardar unos segundos — reenvía el mensaje; la app precalienta el servidor al abrirla.","Mientras la IA trabaja, cada fase muestra un estado en el chat — sin mensajes basura; solo el resultado final es un mensaje.","¿No conecta? La app prueba sus servidores de respaldo en orden y muestra el avance paso a paso. Pulsa <b>Test AI Server</b> en ⚙️ Configuración para una prueba rápida.","Borrar la memoria de IA: escribe <b>RESET_MEMORY</b> en el chat."],
 "s4":"4) Datos y copias de seguridad",
 "s4_l":["Los proyectos están en <b>Documents\\EduPlay\\Projects</b>; los exámenes de Word en <b>Documents\\EduPlay\\Exports</b>.","Cada guardado crea una <b>copia rotativa</b> — un archivo dañado se restaura automáticamente desde la copia válida más reciente.","Al desinstalar puedes <b>conservar</b> o <b>eliminar</b> todos los datos (conservar por defecto)."],
 "s5":"5) Solución de problemas comunes",
 "faqs":[("❌ Instalador bloqueado / SmartScreen","Elige «More info → Run anyway». Verifica que usaste el enlace oficial. Considera añadir la carpeta de instalación a las exclusiones de Windows Defender."),
 ("❌ Edubot no responde","Comprueba Internet (Edubot es la única función que lo necesita). Reenvía el mensaje tras unos segundos. Ejecuta <b>Test AI Server</b> en ⚙️ Configuración. Reinicia la app para re-registrar el dispositivo. Registro: %LOCALAPPDATA%\\EduPlayStudio\\logs\\run.log."),
 ("❌ Falla la publicación web / el enlace no abre","Se necesita Internet al publicar. Los enlaces de juego son públicos ~15 días; volver a publicar desde la misma máquina sobrescribe el enlace anterior. La lista de enlaces publicados está en la app."),
 ("❌ La app se cierra sola / errores extraños","Envía %LOCALAPPDATA%\\EduPlayStudio\\logs\\crash.log por correo con una descripción de lo que hacías antes del error."),
 ("❌ ¿Reinstalar pierde la clave de IA?","Tranquilo — al desinstalar (con eliminar configuración) se pide al servidor retirar el dispositivo antiguo; una instalación nueva recibe una clave nueva automáticamente.")],
},
"de": {
 "title":"App-Hilfe — EduPlay Studio",
 "h1":"🖥️ App installieren &amp; verwenden",
 "hp":"EduPlay Studio 1.0.0 (offiziell) · Windows 10/11 64-Bit",
 "s1":"1) Systemanforderungen",
 "s1_l":["Windows 10 (17763+) oder Windows 11, 64-Bit.","RAM ≥ 4 GB (8 GB empfohlen), 1 GB freier Speicher.","PowerPoint 2016+ (optional — für das Add-in) und aktiviertes Office.","Internet ist nur für <b>Edubot (KI)</b> und <b>Web-Veröffentlichung</b> nötig — Erstellen, Offline-Spielen und Word-Export funktionieren offline."],
 "s2":"2) Installation",
 "s2_l":["Laden Sie <b>EduPlay-Studio-1.0.0-Official-Setup.exe</b> herunter (Link auf der Startseite).","Führen Sie das Installationsprogramm aus — wählen Sie die Sprache und die Optionen (Desktop-Verknüpfung, .eduplay-Dateizuordnung, PATH, Firewall).","Wenn Windows SmartScreen beim ersten Start fragt: <b>More info → Run anyway</b> klicken. Die Datei ist signiert und über den offiziellen Link sicher.","Öffnen Sie die App — keine zusätzliche Konfiguration nötig."],
 "b_download":"⬇ EduPlay Studio herunterladen",
 "s3":"3) KI-Assistent Edubot",
 "s3_l":["<b>Kein API-Schlüssel nötig</b> — die App registriert das Gerät selbst und erhält einen Schlüssel vom EduPlay-KI-Server.","Erste Nutzung oder ein „aufwachender“ Server (Free-Tier schläft nach ~15 Minuten) kann ein paar Sekunden dauern — einfach erneut senden; die App wärmt den Server beim Öffnen vor.","Während die KI arbeitet, zeigt jede Phase einen Status im Chat — keine Junk-Nachrichten; nur das Endergebnis wird zur Nachricht.","Keine Verbindung? Die App probiert ihre Fallback-Server der Reihe nach und zeigt den Fortschritt. Klicken Sie auf <b>Test AI Server</b> unter ⚙️ Einstellungen für einen Schnelltest.","KI-Gedächtnis löschen: <b>RESET_MEMORY</b> im Chat eingeben."],
 "s4":"4) Daten &amp; Backups",
 "s4_l":["Projekte liegen unter <b>Documents\\EduPlay\\Projects</b>; Word-Klausuren unter <b>Documents\\EduPlay\\Exports</b>.","Jedes Speichern erstellt ein <b>rotierendes Backup</b> — eine beschädigte Datei wird automatisch aus dem neuesten gültigen Backup wiederhergestellt.","Bei der Deinstallation können Sie alle Daten <b>behalten</b> oder <b>löschen</b> (Standard: behalten)."],
 "s5":"5) Häufige Probleme",
 "faqs":[("❌ Installationsprogramm blockiert / SmartScreen","Wählen Sie „More info → Run anyway“. Prüfen Sie, dass Sie den offiziellen Link verwenden. Ggf. den Installationsordner zu den Windows-Defender-Ausnahmen hinzufügen."),
 ("❌ Edubot antwortet nicht","Internet prüfen (Edubot ist das einzige Feature, das es braucht). Nach ein paar Sekunden erneut senden. <b>Test AI Server</b> unter ⚙️ Einstellungen ausführen. App neu starten, um das Gerät neu zu registrieren. Protokoll: %LOCALAPPDATA%\\EduPlayStudio\\logs\\run.log."),
 ("❌ Web-Veröffentlichung schlägt fehl / Link öffnet nicht","Internet ist beim Veröffentlichen nötig. Spiellinks sind ~15 Tage öffentlich; erneutes Veröffentlichen von derselben Maschine überschreibt den alten Link. Die Liste der veröffentlichten Links ist in der App."),
 ("❌ App schließt selbst / seltsame Fehler","Senden Sie %LOCALAPPDATA%\\EduPlayStudio\\logs\\crash.log per E-Mail mit einer Beschreibung, was Sie vor dem Fehler gemacht haben."),
 ("❌ Geht bei einer Neuinstallation der KI-Schlüssel verloren?","Keine Sorge — die Deinstallation (mit „Einstellungen löschen“) bittet den Server, das alte Gerät zu entfernen; eine Neuinstallation erhält automatisch einen neuen Schlüssel.")],
},
}

def page_support_app(lang):
    c = SAPP[lang]; t = T[lang]
    def ul(items): return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
    faqs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in c["faqs"])
    body = f"""{top(lang, t)}
    <div class="head"><h1>{c["h1"]}</h1><p>{c["hp"]}</p></div>
    <div class="section"><h2>{c["s1"]}</h2>{ul(c["s1_l"])}</div>
    <div class="section"><h2>{c["s2"]}</h2>{ul(c["s2_l"])}<div class="btnrow left"><a class="btn" href="{DOWNLOAD_URL}">{c["b_download"]}</a></div></div>
    <div class="section"><h2>{c["s3"]}</h2>{ul(c["s3_l"])}</div>
    <div class="section"><h2>{c["s4"]}</h2>{ul(c["s4_l"])}</div>
    <div class="section"><h2>{c["s5"]}</h2>{faqs}</div>
{foot(lang, t)}"""
    return head(lang, c["title"], c["title"], "support/app") + body
