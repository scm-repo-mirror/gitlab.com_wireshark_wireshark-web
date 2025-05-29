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

  outDir: '../dist',
  publicDir: 'static',
  site: 'https://www.wireshark.org',
  // We want each of our .astro files to have a correspondingly-named .html file.
  // For example:
  //   /index.astro → /index.html
  //   /faq.astro → /faq.html
  //   /docs/index.astro → /docs/index.html.
  // This appears to be impossible with Astro. The Astro docs say
  //
  // "Control the output file format of each page.
  //   If ‘file’, Astro will generate an HTML file (ex: “/foo.html”) for each page.
  //   If ‘directory’, Astro will generate a directory with a nested index.html file (ex: “/foo/index.html”) for each page."
  //
  // They *don't* say "‘file’ will force /foo/index.astro to /foo.html whether you like it or not",
  // but that's what Astro does: https://github.com/withastro/astro/issues/6167
  // For now, name each of subdirectory index files `default.astro` and rename them after build.
  build: {
    format: 'file'
  },
  // Make sure we don't confuse ourselves during development.
  trailingSlash: 'ignore',
  integrations: [sitemap()]
});
