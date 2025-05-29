// @ts-check
import { defineConfig } from 'astro/config';

import tailwindcss from '@tailwindcss/vite';

import sitemap from '@astrojs/sitemap';

/**
 * @returns {(tree: any, file: any) => void}
 */
function defaultBlogLayoutPlugin () {
  return function (_tree, file) {
    file.data.astro.frontmatter.layout = '@layouts/BlogLayout.astro'
  }
}

// https://astro.build/config
export default defineConfig({
  markdown: {
    remarkPlugins: [defaultBlogLayoutPlugin]
  },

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
  integrations: [sitemap()]
});