import { defineConfig } from 'astro/config';

import preact from "@astrojs/preact";

// https://astro.build/config
export default defineConfig({
  // We have a separate download.html and download/ directory.
  // The Astro docs say
  // Control the output file format of each page.
  //  If ‘file’, Astro will generate an HTML file (ex: “/foo.html”) for each page.
  //  If ‘directory’, Astro will generate a directory with a nested index.html file (ex: “/foo/index.html”) for each page.
  // They *don't* say "‘file’ will force /foo/index.astro to /foo.html whether you like it or not",
  // but that's what Astro does.
  // Just use 'directory' for now and move /download/index.html to /download.html in CI.
  build: {format: 'directory'},
  // Make sure we don't confuse ourselves during development.
  trailingSlash: 'ignore',
  integrations: [preact()]
});
