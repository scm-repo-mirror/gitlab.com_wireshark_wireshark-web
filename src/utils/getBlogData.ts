const blogPosts = import.meta.glob("../pages/blog/*.md", { eager: true });

const blogUrls = Object.keys(blogPosts);
const blogCategories = new Set();
blogCategories.add("All");

const blogData = Object.values(blogPosts).map((post: any, idx: number) => {
  const { title, date, url, type, author, categories } = post.frontmatter;

  categories.map((category: string) => blogCategories.add(category));

  return {
    title,
    date: new Date(date).toDateString(),
    url,
    type,
    author,
    categories: categories.join(", ").toString(),
    // Removes ../pages from the front of the string & .md at the end
    slug: blogUrls[idx].replace(/^(\.\.\/pages|\.\/)|\.md$/g, ""),
  };
});

// Sort initially so newest ones show up first
blogData.sort(
  (a, b) => new Date(b.date).getTime() - new Date(a.date).getTime(),
);

export { blogData, blogCategories }