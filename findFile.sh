#!/usr/bin/env bash
# find_file.sh - search for a file by exact name in a given directory

if [ $# -lt 2 ]; then # checks if the number of arguments is less than 2
  echo "Usage: $0 <filename> <directory>"
  exit 1
fi

FILENAME="$1"
SEARCH_DIR="$2"

# Use find to locate the file
result=$(find "$SEARCH_DIR" -type f -name "$FILENAME" 2>/dev/null)

if [ -n "$result" ]; then
  echo "✅ Found:"
  echo "$result"
else
  echo "❌ File '$FILENAME' not found in $SEARCH_DIR"
fi
