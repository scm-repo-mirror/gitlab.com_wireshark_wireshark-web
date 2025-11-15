# Wireshark.org Website - Technical Overview

## Project Summary
A complete redesign and rebuild of the official Wireshark.org website using modern web technologies. This project delivers a performant, maintainable static site with dynamic content fetching, search functionality, and an intuitive component-based architecture.

---

## Tech Stack

### Core Framework
- **Astro 5** - Static site generator with island architecture
- **TypeScript** - Type-safe development throughout the entire codebase
- **TailwindCSS 4** - Utility-first CSS framework integrated via Vite plugin

### Key Dependencies
- **wf-components** - Custom component library providing reusable UI primitives (Button, Card, Header, Icon, Link, Paragraph, Accordion, Input)
- **Pagefind** - Client-side search indexing for blog functionality
- **@astrojs/sitemap** - Automatic sitemap generation

---

## Architecture Decisions

### 1. Static Site Generation
**Why:** Wireshark.org is primarily content-driven with infrequent updates. Static generation provides:
- Maximum performance (CDN-friendly)
- Enhanced security (no server-side code)
- Lower hosting costs
- Better SEO

### 2. Astro Framework
**Why Astro over Next.js/Gatsby:**
- Zero JavaScript by default (only ships JS when needed)
- Island architecture allows selective hydration
- Built-in support for partial hydration
- Excellent TypeScript integration
- File-based routing matches project needs

### 3. Custom Component Library (wf-components)
**Why custom over pre-built UI library:**
- Full design control matching Wireshark branding
- Reduced bundle size (only what's needed)
- Consistent design system across entire site
- Published as npm package for reusability

### 4. TypeScript Throughout
**Benefits:**
- Type-safe link management (`links.ts`)
- Schema validation for blog content
- Better IDE support and autocomplete
- Catch errors at build time, not runtime

### 5. TailwindCSS 4
**Why Tailwind:**
- Rapid prototyping and development
- Consistent spacing and design tokens
- Minimal CSS bundle size
- CSS variables for theming (light/dark mode)

---

## Key Technical Features

### Centralized Link Management
**File:** `site/src/utils/links.ts`

All internal and external links are managed in a single typed object:
```typescript
const links = {
    download: {
        name: "Download",
        url: "/download.html"
    },
    // ... 50+ more links
}
```

**Benefits:**
- Single source of truth
- Type-safe link references
- Easy refactoring
- Consistent navigation structure

### Content Collections with Schema Validation
**File:** `site/src/content/config.ts`

Blog posts use Astro's content collections with Zod schema validation:
```typescript
const blog = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/data/blog" }),
  schema: z.object({
    title: z.string(),
    author: z.union([z.string(), z.array(z.string())]),
    categories: z.array(z.enum(['Announcement', 'Security', 'Tools'])),
    date: z.string(),
    // ...
  })
});
```

**Benefits:**
- Ensures content consistency
- Build-time validation
- Type-safe content queries
- Automatic frontmatter parsing

### Automatic Layout Injection
**Custom Remark Plugin in `astro.config.mjs`:**

```javascript
function defaultBlogLayoutPlugin () {
  return function (_tree, file) {
    file.data.astro.frontmatter.layout = '@layouts/BlogLayout.astro'
  }
}
```

All markdown blog posts automatically receive the blog layout without manual frontmatter.

### Workaround for Astro Index File Routing
**File:** `bin/build-dist.sh`

Astro has a limitation where `index.astro` files in subdirectories can't generate `index.html` files when using file-based builds. Solution:

1. Name subdirectory index files `default.astro` during development
2. Build script renames to `default.astro` before build
3. After build, rename `default.html` → `index.html`
4. Restore source files back to `index.astro`

This creative workaround maintains clean URLs while working within Astro's constraints.

---

## Component Architecture

### Page Components (19 total)
**Location:** `site/src/components/`

Key components:
- **Header.astro** - Sticky navigation with scroll-based background color change
- **Footer.astro** - Site-wide footer with link grid
- **Hero.astro** - Reusable hero section
- **DownloadAccordion.astro** - Dynamic download links generated from version JSON
- **BlogPosts.astro** - Blog listing with Pagefind search integration
- **OUILookup.astro** - Interactive MAC address OUI lookup tool
- **FAQ.astro** - Accordion-based FAQ section
- **BannerAds.astro** - Sponsor banner display

### Layout System
**Location:** `site/src/layouts/`

- **Layout.astro** - Base layout with SEO meta tags, analytics, theme toggle
- **BlogLayout.astro** - Blog-specific layout (auto-injected)
- **InfoPage.astro** - Standard content page layout
- **GenericPageLayout.astro** - Flexible layout for various page types
- **Bare.astro** - Minimal layout for special pages

---

## Data Management

### Static JSON Data Files
**Location:** `site/src/assets/json/`

All configuration data is stored as JSON:
- **Versions.json** - Current Wireshark versions for download links
- **HomepageVideos.json** - Featured YouTube videos
- **LatestVideos.json** - Recent SharkFest videos
- **SampleCaptures.json** - Sample packet capture files
- **ManPages.json** - Manual page listings
- **SecurityAdvisories.json** - Security bulletins
- **ReleaseNotes.json** - Release note metadata
- **ProtocolList.json** - Supported protocols
- **Articles.json** - Featured articles
- **Metadata.json** - Site-wide metadata

### External Data Fetching Scripts
**Location:** `bin/`

Shell scripts fetch external content:

1. **get-latest-youtube.sh** - Fetches 3 latest non-short videos from SharkFest YouTube channel using `yt-dlp` and `jq`
2. **get-blog-md-files.sh** - Syncs blog posts from external source
3. **get-retro-md-files.sh** - Fetches retrospective content
4. **get-sample-captures.sh** - Updates sample capture files

These scripts run separately from builds, updating static JSON files.

---

## Interactive Features

### 1. Theme Toggle (Light/Dark Mode)
**Implementation:** `site/src/layouts/Layout.astro:95-133`

- Persists theme preference to localStorage
- Respects system preference on first visit
- Updates icon dynamically
- Uses CSS custom properties for theming

### 2. Sticky Header with Scroll Effects
**Implementation:** `site/src/components/Header.astro:132-194`

- Changes background color on scroll
- Updates text colors for contrast
- Modifies donate button styling
- Smooth transitions

### 3. OUI Lookup Tool
**Implementation:** `site/src/components/OUILookup.astro`

Client-side MAC address vendor lookup:
- Fetches `manuf.json` (OUI database)
- Parses various MAC address formats
- Real-time search as you type
- Supports prefix matching and name search

### 4. Mobile Menu
**Implementation:** `site/src/components/Header.astro:84-131`

- Toggle with keyboard (Escape to close)
- ARIA attributes for accessibility
- Dropdown submenus
- Smooth animations

### 5. Blog Search (Pagefind)
**Integration:** Build process runs `pagefind --site public/blog`

- Client-side search index
- No server required
- Fast full-text search
- Categorized results

---

## Build Process

### Development
```bash
cd site/
npm run dev  # Starts at localhost:4321
```

### Production Build
```bash
cd site/
npm run build  # Astro build + Pagefind indexing
```

OR use the custom script for full build with index file workarounds:
```bash
./bin/build-dist.sh
```

### Build Output
- **Output Directory:** `../dist` (builds outside site folder)
- **Build Format:** File-based (`.html` files, not `/index.html` directories)
- **Public Assets:** Static files from `site/static/`

---

## SEO & Analytics

### SEO Implementation
**File:** `site/src/layouts/Layout.astro:20-57`

- OpenGraph meta tags
- Twitter Card support
- Dynamic page titles
- Descriptive meta descriptions
- Sitemap generation via `@astrojs/sitemap`

### Analytics
- **Google Analytics** - GA4 tracking (ID: G-YLHRKD6LH6)
- **Cloudflare Web Analytics** - Beacon tracking

---

## File Structure

```
wireshark-web/
├── bin/                          # Build scripts & data fetchers
│   ├── build-dist.sh             # Production build with workarounds
│   ├── get-latest-youtube.sh     # YouTube video fetcher
│   ├── get-blog-md-files.sh      # Blog content sync
│   └── get-retro-md-files.sh     # Retrospective content sync
├── site/
│   ├── src/
│   │   ├── assets/
│   │   │   ├── img/              # Images and SVG components
│   │   │   └── json/             # Static data files
│   │   ├── components/           # 19 Astro components
│   │   ├── content/              # Content collections
│   │   │   └── config.ts         # Blog schema validation
│   │   ├── data/
│   │   │   └── blog/             # Markdown blog posts
│   │   ├── layouts/              # 4 layout components
│   │   ├── pages/                # File-based routing (200+ pages)
│   │   ├── styles/
│   │   │   └── global.css        # TailwindCSS imports & custom styles
│   │   └── utils/
│   │       ├── links.ts          # Centralized link management
│   │       └── types.ts          # TypeScript type definitions
│   ├── static/                   # Public static assets
│   ├── astro.config.mjs          # Astro configuration
│   └── package.json              # Dependencies
└── dist/                         # Build output (gitignored)
```

---

## Performance Optimizations

1. **Minimal JavaScript**
   - Astro ships zero JS by default
   - Only interactive components hydrate
   - Client-side scripts loaded when needed

2. **Image Optimization**
   - External YouTube thumbnails allowed via config
   - SVG logos used where possible
   - Images served from CDN

3. **CSS Optimization**
   - TailwindCSS purges unused styles
   - CSS custom properties for theming
   - Single global stylesheet

4. **Static Generation**
   - All pages pre-rendered at build time
   - No runtime rendering overhead
   - CDN-friendly deployment

5. **Search Optimization**
   - Pagefind creates optimized search index
   - Client-side search (no API calls)
   - Lazy-loaded search UI

---

## Accessibility Features

- Semantic HTML throughout
- ARIA labels on interactive elements
- Keyboard navigation support (mobile menu closes on Escape)
- Focus management in dropdown menus
- Color contrast meets WCAG standards
- Skip-to-content functionality via scroll-margin

---

## Deployment Strategy

1. **Version Control:** Git repository
2. **Build Process:**
   - Run `./bin/build-dist.sh`
   - Or `npm run build` in site directory
3. **Output:** Static HTML/CSS/JS in `dist/`
4. **Hosting:** Can be hosted on any static hosting service (Netlify, Vercel, GitHub Pages, Cloudflare Pages, etc.)

---

## Future Scalability

### Easy to Extend
- Add new pages by creating `.astro` files in `pages/`
- Add new components in `components/`
- Extend link structure in `links.ts`
- Add new blog posts as markdown files

### Maintainability
- TypeScript catches breaking changes
- Schema validation ensures content quality
- Centralized link management
- Component reusability

### Performance Headroom
- Already optimized for static delivery
- Can add CDN for global distribution
- Can implement ISR (Incremental Static Regeneration) if needed

---

## Technical Challenges Solved

### 1. Astro Index File Limitation
**Problem:** Astro's file-based build won't generate `index.html` from `index.astro` in subdirectories.

**Solution:** Custom build script that renames files before/after build with post-processing to fix OpenGraph URLs.

### 2. External YouTube Content
**Problem:** Need to display latest videos without manual updates.

**Solution:** Shell script using `yt-dlp` to fetch metadata, filter by duration (exclude shorts), and save to JSON.

### 3. Navigation Complexity
**Problem:** Multi-level navigation with 6 main sections and 20+ subsections.

**Solution:** Typed hierarchical data structure exported from `links.ts`, consumed by both desktop and mobile navigation components.

### 4. Theme Consistency
**Problem:** Maintain consistent theming across custom and library components.

**Solution:** CSS custom properties defined in global styles, consumed by both TailwindCSS and wf-components.

### 5. Search Functionality
**Problem:** Need searchable blog without server-side database.

**Solution:** Pagefind generates static search index during build, providing instant client-side search.

---

## Code Quality Features

- **Type Safety:** TypeScript throughout with strict mode
- **Linting:** Consistent code style
- **Schema Validation:** Zod schemas for content
- **Component Reusability:** DRY principle followed
- **Separation of Concerns:** Clear separation of data, logic, and presentation
- **Path Aliases:** Clean imports (`@components`, `@layouts`, `@utils`, `@assets`)

---

## Key Metrics

- **19** custom Astro components
- **4** layout templates
- **200+** static pages
- **10** JSON data files
- **50+** managed links in centralized system
- **5** interactive tools (OUI lookup, theme toggle, mobile menu, blog search, download accordion)
- **3** external data fetching scripts
- **Zero** runtime dependencies for static pages

---

## Conclusion

This project demonstrates expertise in:
- Modern static site architecture
- TypeScript and type-safe development
- Performance optimization
- Component-driven development
- Build process automation
- Creative problem-solving (Astro index file workaround)
- External data integration
- Accessibility and SEO best practices
- Scalable file structure
- Developer experience optimization

The result is a fast, maintainable, and user-friendly website that serves millions of Wireshark users worldwide.
