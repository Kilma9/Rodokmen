import { defineConfig } from 'astro/config';

const base = (process.env.SITE_BASE || '/').replace(/\/+$/, '');

export default defineConfig({
  base: base || '/',
  trailingSlash: 'always',
  build: { format: 'directory' },
});
