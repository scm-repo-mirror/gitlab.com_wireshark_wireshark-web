#!/bin/bash
# Use set -e to exit immediately if a command exits with a non-zero status.
set -e

# --- Configuration ---
SOURCE_REPO_URL="git@gitlab.com:wireshark/sharkfest-web.git" # The full repository URL
SOURCE_REF="main" # The branch, tag, or commit hash you want (e.g., 'main')
SOURCE_FOLDER_PATH="site/src/markdown/retrospective" # The specific folder path within the source repo
TARGET_LOCAL_PATH="static/markdown/retrospective" # Where to put the files in *your* project

# --- Script Execution ---

echo "Fetching archive of folder '$SOURCE_FOLDER_PATH' from $SOURCE_REPO_URL ref $SOURCE_REF..."

# Create target directory if it doesn't exist
mkdir -p "$TARGET_LOCAL_PATH"

# Remove existing content in target to ensure a clean fetch
echo "Clearing existing content in $TARGET_LOCAL_PATH..."
find "$TARGET_LOCAL_PATH" -mindepth 1 -delete

# Fetch the archive of the specific folder and extract it directly into the target
# git archive --remote <repo_url> <ref> <path/in/repo> | tar -x -C <target_path>
git archive --remote="$SOURCE_REPO_URL" "$SOURCE_REF" "$SOURCE_FOLDER_PATH" | tar -x -C "$TARGET_LOCAL_PATH/"

echo "Successfully fetched markdown files to $TARGET_LOCAL_PATH."

# Optional: Add a basic check if the fetch was successful by checking if files exist
if [ -z "$(ls -A "$TARGET_LOCAL_PATH")" ]; then
   echo "Warning: $TARGET_LOCAL_PATH appears to be empty after fetch. Check paths and ref."
   # Optionally exit here if content is mandatory
   # exit 1
fi

SOURCE_DIR="$TARGET_LOCAL_PATH/site/src/markdown/retrospective"
if [ -d "$SOURCE_DIR" ]; then
    echo "Moving files from $SOURCE_DIR to $TARGET_LOCAL_PATH..."
    mv "$SOURCE_DIR"/* "$TARGET_LOCAL_PATH"/
    echo "Files moved successfully."

    echo "Removing temporary site folder"
    rm -rf "$TARGET_LOCAL_PATH/site"
    echo "Directory $SOURCE_DIR removed successfully."
else
    echo "Source directory $SOURCE_DIR does not exist."
fi