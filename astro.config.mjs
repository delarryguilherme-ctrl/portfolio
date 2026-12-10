// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Endereço público do site: usado na prévia de link (og:image), no canonical e no sitemap.
// Na Vercel vem sozinho (VERCEL_PROJECT_PRODUCTION_URL = domínio próprio quando existir, senão o .vercel.app).
// Pra forçar outro, defina SITE_URL nas variáveis de ambiente.
const prod = process.env.VERCEL_PROJECT_PRODUCTION_URL;
const site = process.env.SITE_URL || (prod ? `https://${prod}` : 'http://localhost:4321');

export default defineConfig({
  site,
  build: { inlineStylesheets: 'auto' },
  integrations: [sitemap()],
});
