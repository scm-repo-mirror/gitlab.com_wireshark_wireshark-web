import { defineConfig } from 'astro/config';

import preact from "@astrojs/preact";

// https://astro.build/config
export default defineConfig({
  // Make sure our page URLs end in .html in order to prevent linkrot
  // and so that download.html and download/ both work.
  build: {format: 'file'},
  // Make sure we don't confuse ourselves during development.
  trailingSlash: 'ignore',
  integrations: [preact()]
});
