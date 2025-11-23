#!/bin/bash

# Farmers Wallet - Quick Start Script
# This script sets up and runs the Farmers Wallet application

echo "🌾 Farmers Wallet - Quick Start"
echo "================================"
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.9 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source .venv/bin/activate

# Install/Update dependencies
echo "📥 Installing dependencies..."
pip install -q -r requirements.txt
echo "✅ Dependencies installed"
echo ""

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found!"
    echo "📝 Creating .env file..."
    echo "GOOGLE_API_KEY=your_google_api_key_here" > .env
    echo "⚠️  Please edit .env file and add your Google API key"
    echo "   Get your API key from: https://makersuite.google.com/app/apikey"
    echo ""
    read -p "Press Enter to continue after adding your API key..."
fi

# Check if data files exist, create if not
if [ ! -f "code_1/farmer_expenses.csv" ]; then
    echo "📄 Creating farmer_expenses.csv..."
    echo "Name,Amount,Category,Date" > code_1/farmer_expenses.csv
fi

if [ ! -f "code_1/farmer_budget.txt" ]; then
    echo "📄 Creating farmer_budget.txt..."
    echo "0" > code_1/farmer_budget.txt
fi

if [ ! -f "code_1/farmer_categories.json" ]; then
    echo "📄 Creating farmer_categories.json..."
    echo '["Seeds & Planting","Equipment & Machinery","Irrigation & Water","Fertilizers","Pesticides & Chemicals","Labor Costs","Transportation","Market & Selling","Food & Personal","Household","Fuel & Energy","Veterinary & Livestock","Maintenance & Repairs","Loan & Interest","Communication","Miscellaneous"]' > code_1/farmer_categories.json
fi

echo ""
echo "🚀 Starting Farmers Wallet..."
echo "================================"
echo "📍 Application will be available at: http://localhost:5001"
echo "🛑 Press Ctrl+C to stop the server"
echo ""

# Run the application
cd code_1
python3 app_new.py
