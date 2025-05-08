#!/bin/bash

# --- Configuration ---
# The base URL to prepend to relative paths
BASE_URL="https://gitlab.com/wireshark/editor-wiki/-/wikis/"

# File extensions to include (PCRE regex format for perl/grep)
# Ensure each extension is escaped if it contains special characters
# and separated by | for OR logic. Add $ for end of string match.
EXTENSIONS='\.(pcap|gz|pcapng|cap|out|xlsx|txt|bz2|tgz|zip|trace)$'

markdown_file="./bin/SampleCaptures.md" # Input markdown file
output_json_file="./src/assets/json/sample-captures.json" # Output JSON file
temp_json_list=".${output_json_file}.tmp" # Temporary file for intermediate JSON objects

# Check if markdown file exists
if [ ! -f "$markdown_file" ]; then
    echo "Error: Markdown file not found: $markdown_file"
    exit 1
fi

# Check if jq is installed
if ! command -v jq &> /dev/null; then
    echo "Error: 'jq' is not installed. Please install it to format the JSON output."
    exit 1
fi

# Check if perl is installed (used for robust link extraction)
if ! command -v perl &> /dev/null; then
    echo "Error: 'perl' is not installed. It is required for robust link extraction."
    exit 1
fi

# --- Extraction Process ---

# Use perl to find lines with Markdown links and extract components
# The regex:
#   \[(.*?)\]  - Match non-greedily text in brackets (link text), capture it ($1)
#   \(.*?\)    - Match non-greedily text in parentheses (relative URL), capture it ($2)
#   (.*)       - Match everything else till end of line (description), capture it ($3)
# -nle: read line by line, strip newline, enable auto-printing with 'print'
# Output: link_text<TAB>relative_url<TAB>description
# This output is then piped to the while loop.
perl -nle 'if (/\[(.*?)\]\((.*?)\)(.*)/) { print "$1\t$2\t$3" }' "$markdown_file" |
while IFS=$'\t' read -r link_text relative_url description; do
    # Check if the extracted relative_url ends with one of the desired extensions
    # Using a shell regex match against the EXTENSIONS variable
    if [[ "$relative_url" =~ $EXTENSIONS ]]; then
        # Construct the full URL
        full_url="${BASE_URL}${relative_url}"

        # Trim leading/trailing whitespace from the description
        # Use echo "$description" to handle potential empty descriptions correctly
        trimmed_description=$(echo "$description" | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')

        # Output the extracted data as a single JSON object string per line
        # jq is used here to correctly format and escape the string values.
        # The -n flag tells jq to not expect any input, --arg passes shell variables.
        jq -n \
          --arg url "$full_url" \
          --arg text "$link_text" \
          --arg description "$trimmed_description" \
          '{url: $url, text: $text, description: $description}' >> "$temp_json_list"
    fi
done

# --- Final JSON Formatting ---

# Check if the temporary file was created and has content
if [ -s "$temp_json_list" ]; then
    # Use jq to read all the JSON objects from the temp file (-s or --slurp)
    # and format them into a single JSON array.
    jq -s . "$temp_json_list" > "$output_json_file"
    echo "Successfully extracted and formatted links to $output_json_file"
else
    # If no matching links were found, output an empty JSON array
    echo "[]" > "$output_json_file"
    echo "No matching links found with specified extensions. Outputting empty array to $output_json_file"
fi

# Clean up the temporary file
rm -f "$temp_json_list"

exit 0