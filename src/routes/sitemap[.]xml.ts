import { createFileRoute } from "@tanstack/react-router";
import type {} from "@tanstack/react-start";

const BASE_URL = "https://eduplay-studio.io.vn";
const LANGS = ["vi", "en", "fr", "es", "de"] as const;
// "" = trang chu ngon ngu, cac trang con dung chung tien to /{lang}
// Luu y: khong dua "/khaosat" va "/danhgia" vao sitemap — 2 route khong co
// tien to ngon ngu (khaosat.tsx / danhgia.tsx) dang dat meta robots noindex.
const PAGES = [{ path: "", priority: "1.0", changefreq: "weekly" }] as const;

export const Route = createFileRoute("/sitemap.xml")({
  server: {
    handlers: {
      GET: async () => {
        const xhtmlns = "http://www.w3.org/1999/xhtml";
        const lastmod = new Date().toISOString().slice(0, 10);
        const entries: string[] = [];

        for (const page of PAGES) {
          // Moi trang co 5 ban ngon ngu -> khai bao day du hreflang + x-default
          const alternates = [
            ...LANGS.map(
              (l) =>
                `    <xhtml:link rel="alternate" hreflang="${l}" href="${BASE_URL}/${l}${page.path}/" />`,
            ),
            `    <xhtml:link rel="alternate" hreflang="x-default" href="${BASE_URL}/en${page.path}/" />`,
          ];

          for (const lang of LANGS) {
            entries.push(
              [
                `  <url>`,
                `    <loc>${BASE_URL}/${lang}${page.path}/</loc>`,
                `    <lastmod>${lastmod}</lastmod>`,
                `    <changefreq>${page.changefreq}</changefreq>`,
                `    <priority>${page.priority}</priority>`,
                ...alternates,
                `  </url>`,
              ].join("\n"),
            );
          }
        }

        const xml = [
          `<?xml version="1.0" encoding="UTF-8"?>`,
          `<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="${xhtmlns}">`,
          ...entries,
          `</urlset>`,
        ].join("\n");

        return new Response(xml, {
          headers: {
            "Content-Type": "application/xml; charset=utf-8",
            "Cache-Control": "public, max-age=0, must-revalidate",
          },
        });
      },
    },
  },
});