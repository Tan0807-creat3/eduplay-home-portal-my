import { createFileRoute } from "@tanstack/react-router";

const REDIRECT_JS = `
(function(){
  var LANGS=['vi','fr','es','de'];
  var C2L={VN:'vi',FR:'fr',ES:'es',DE:'de'};
  var sub=location.pathname.replace(/^\\/+|\\/+$/g,'');
  function go(l){ if(LANGS.indexOf(l)<0) l='en';
    location.replace('/'+l+(sub?'/'+sub:'')); }
  var navL=null;
  try{
    var list=(navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||'']);
    for(var i=0;i<list.length;i++){var c=(list[i]||'').toLowerCase().slice(0,2);
      if(LANGS.indexOf(c)>=0){navL=c;break;}}
  }catch(e){}
  var done=false;
  try{
    fetch('https://www.cloudflare.com/cdn-cgi/trace',{timeout:2500}).then(function(r){return r.text();}).then(function(txt){
      var m=/loc=([A-Z]{2})/.exec(txt||'');
      var c=m&&m[1];
      if(c&&C2L[c]){done=true;go(C2L[c]);}
      else{done=true;go(navL||'en');}
    }).catch(function(){done=true;go(navL||'en');});
  }catch(e){done=true;go(navL||'en');}
  setTimeout(function(){ if(!done) go(navL||'en'); },3000);
})();
`;

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "EduPlay Studio" },
      { name: "robots", content: "noindex" },
      { httpEquiv: "refresh", content: "0;url=/en/" },
    ],
    links: [{ rel: "canonical", href: "https://eduplay-studio.io.vn/en/" }],
  }),
  component: GeoRedirect,
});

function GeoRedirect() {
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
      <script dangerouslySetInnerHTML={{ __html: REDIRECT_JS }} />
    </div>
  );
}
