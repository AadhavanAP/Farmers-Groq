#!/bin/bash
# Backup script for Farmer's Wallet project
# Usage: ./backup.sh "description of changes"

TIMESTAMP=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="backups/backup_${TIMESTAMP}"
DESCRIPTION="$1"

echo "Creating backup: $BACKUP_DIR"
mkdir -p "$BACKUP_DIR"

# Backup main code directory
cp -r code_1 "$BACKUP_DIR/"

# Create a changelog entry
echo "[$TIMESTAMP] $DESCRIPTION" >> backups/CHANGELOG.txt

echo "✅ Backup created successfully!"
echo "To restore: cp -r $BACKUP_DIR/code_1/* code_1/"
