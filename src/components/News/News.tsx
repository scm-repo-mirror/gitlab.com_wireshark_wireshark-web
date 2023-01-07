import articles from "./Articles.json";

const article_split = 2;

var RecentArticles = [];
var OldArticles = [];

for (const article of articles) {
  if (RecentArticles.length < article_split) {
    RecentArticles.push(article);
  } else {
    OldArticles.push(article);
  }
}

export {RecentArticles, OldArticles};
