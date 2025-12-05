import csv
import json
import re
import sys

# --- Configuration ---
INPUT_FILE = "starred.json"
OUTPUT_FILE = "saved_links.csv"

# regex for user-created tags / labels
TAG_PATTERN = re.compile(r"user\/\d+\/label\/(.*)")


def main():
    # Use argument if provided, else default to config
    source_file = sys.argv[1] if len(sys.argv) > 1 else INPUT_FILE

    # 1. Load the JSON data
    try:
        with open(source_file, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: Could not find {source_file}")
        return

    processed_rows = []

    # 2. Loop through the items array
    items = data.get("items", [])
    print(f"Found {len(items)} items. Processing...")

    for item in items:
        # MAPPING Folder (Always "Inoreader")
        folder = "Inoreader"
        title = item.get("title", "")
        # MAPPING URL (from canonical -> href)
        # We use a safety check in case 'canonical' list is empty
        canonical_list = item.get("canonical", [])
        if canonical_list and "href" in canonical_list[0]:
            url = canonical_list[0]["href"]
        else:
            url = ""
        created = item.get("starred", "")
        # MAPPING Tags (from categories)
        # Filter and extract the tag name using Regex
        raw_categories = item.get("categories", [])
        clean_tags = []

        for category in raw_categories:
            match = TAG_PATTERN.search(category)
            if match:
                # group(1) is the part we captured inside the parenthesis of regex
                clean_tags.append(match.group(1))

        # Join multiple tags with a comma and space
        tags_str = ", ".join(clean_tags)

        # Append to our list of rows
        processed_rows.append(
            {
                "folder": folder,
                "url": url,
                "title": title,
                "tags": tags_str,
                "created": created,
            }
        )

    # 3. Write to CSV
    headers = ["folder", "url", "title", "tags", "created"]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        # QUOTE_NONNUMERIC will quote all strings (Folder, URL, Title, Tags)
        # but leave numbers (Created) unquoted. This matches your desired structure.
        writer = csv.DictWriter(f, fieldnames=headers, quoting=csv.QUOTE_NONNUMERIC)

        writer.writeheader()
        writer.writerows(processed_rows)

    print(f"Successfully wrote {len(processed_rows)} records to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
