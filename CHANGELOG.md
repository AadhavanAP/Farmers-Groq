# Changelog

All notable changes to Farmers Wallet will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2025-11-23

### Added
- **Language Dropdown**: Replaced click-to-cycle with proper dropdown showing all 6 languages
- **Location Dropdown**: Added dropdown with 30 Karnataka districts for loan recommendations
- **Delete Expense**: Individual expense deletion with confirmation
- **Reset Budget**: Complete reset functionality (clears budget and all expenses)
- **Dynamic Daily Spending Chart**: Real-time chart updates based on actual expenses
- **Expense List Display**: Shows all saved expenses with color-coded categories
- **Auto-refresh**: Budget summary auto-refreshes every 5 seconds

### Changed
- **Branding**: Updated from "AgriFinance Pro" to "Farmers Wallet"
- **Feature Titles**: 
  - "Crop Planning & Financial Advice" → "Financial Advice & Crop Planning"
  - "Market Price Forecasting" → "Crop Price Forecasting"
  - "Loan & Subsidy Recommendations" → "Loan Recommendations"
- **Expense Display**: Fixed oval box issue, improved layout with proper text wrapping
- **Chart Improvements**: Enhanced pie chart with percentages, better tooltips

### Removed
- "Add New Category" section from expense tracker
- "Contact" section from navigation
- Duplicate data files from root directory
- Unnecessary temporary files

### Fixed
- Pie chart not updating when expenses added/removed
- Text cutoff in expense list items
- Language selector accessibility
- Budget reset not clearing expenses
- Daily spending trend showing static mock data

## [1.0.0] - 2025-11-20

### Added
- Initial release
- AI-powered financial advice using Google Gemini
- Crop price forecasting for 5 crops
- Expense tracking and budgeting
- Loan recommendations using XGBoost
- Multilingual support (6 languages)
- Responsive web design
- Chart.js visualizations

---

## Version History

- **2.0.0** - Major UI/UX improvements, dynamic charts, enhanced features
- **1.0.0** - Initial release with core features

---

**Note**: For detailed changes, see the commit history on GitHub.
