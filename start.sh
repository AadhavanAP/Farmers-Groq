#!/bin/bash
# Startup script for Farmer's Wallet
# Checks dependencies before starting the server

echo "🌾 Farmer's Wallet - Starting..."
echo ""

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $PYTHON_VERSION"

# Check dependencies
echo ""
python3 check_dependencies.py

if [ $? -ne 0 ]; then
    echo ""
    echo "⚠️  Dependency issues detected!"
    echo "Do you want to continue anyway? (y/n)"
    read -r response
    if [[ ! "$response" =~ ^[Yy]$ ]]; then
        echo "Exiting..."
        exit 1
    fi
fi

echo ""
echo "✅ Starting Flask server..."
echo "📍 Server will be available at: http://127.0.0.1:5001"
echo ""

cd code_1
python3 app_new.py
