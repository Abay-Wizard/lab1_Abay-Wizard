#!/bin/bash


FILE="grades.csv"
ARCHIVE_DIR="archive"
LOG_FILE="organizer.log"


if [ ! -d "$ARCHIVE_DIR" ]; then
    mkdir "$ARCHIVE_DIR"
fi


if [ ! -f "$FILE" ]; then
    echo "No grades.csv file found. Nothing to archive."
    exit 1
fi


TIMESTAMP=$(date +"%Y%m%d-%H%M%S")

NEW_NAME="grades_${TIMESTAMP}.csv"

mv "$FILE" "$ARCHIVE_DIR/$NEW_NAME"

touch "$FILE"

echo "[$TIMESTAMP] Archived $FILE as $ARCHIVE_DIR/$NEW_NAME" >> "$LOG_FILE"

echo "Archive complete: $NEW_NAME"