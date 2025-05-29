#!/bin/bash

# Channel URL
CHANNEL_URL="https://www.youtube.com/@WireSharkFest"

# Output JSON path
OUTPUT_FILE="src/assets/json/latest-videos.json"

# Fetch metadata for latest videos (to have room to filter out Shorts, etc.).
# I'm looping through 10 because some might be private or members only
yt-dlp --dump-json --playlist-end 10 "$CHANNEL_URL" | jq -s '
  map(select(
    (.duration // 0) >= 60 and 
    (.availability == null or .availability == "public") and
    (.title | test("(?i)shorts") | not)
  ))[:3] | map({
    title: .title,
    url: "https://www.youtube.com/embed/\(.id)",
    uploaded: .upload_date,
    thumbnail: .thumbnail
  })
' > "$OUTPUT_FILE"

echo "✅ Latest 3 standard videos saved to $OUTPUT_FILE"