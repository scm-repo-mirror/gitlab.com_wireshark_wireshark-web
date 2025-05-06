// @ts-check
import { defineConfig } from 'astro/config';

import tailwindcss from '@tailwindcss/vite';

// https://astro.build/config
export default defineConfig({
  vite: {
    plugins: [tailwindcss()]
  },
  image: {
    domains: ["i.ytimg.com"],
  },
  experimental: {
    responsiveImages: true,
  },
  outDir: 'public',
  publicDir: 'static',
  site: 'https://wireshark.gitlab.io',
});