# Farmer's Wallet 🌾

**AI-Powered Financial Management Platform for Indian Farmers**

A comprehensive web application that helps farmers make informed financial decisions through AI-powered advice, expense tracking, crop price forecasting, and loan recommendations.

---

## 🚀 Features

### 1. **Financial Advice** (AI-Powered)
- Personalized investment recommendations using Groq AI (Llama 3.3 70B)
- Multi-language support (English, Hindi, Kannada, Tamil, Telugu, Malayalam)
- Risk-based portfolio suggestions
- Markdown-formatted detailed advice

### 2. **Expense Tracking**
- Track daily farming expenses
- Category-wise breakdown
- Budget management
- Visual charts and analytics

### 3. **Crop Price Forecast**
- ML-based price predictions
- Historical data analysis
- Seasonal trend insights
- Multiple crop support

### 4. **Loan Recommendations**
- Personalized loan suggestions
- Government scheme information
- Eligibility checking
- Interest rate comparisons

---

## 📋 Prerequisites

- Python 3.9+
- pip (Python package manager)
- Internet connection (for AI API calls)

---

## ⚡ Quick Start

### 1. Clone/Download the Project
```bash
cd "/Users/aadhavanap/Desktop/Farmer's Wallet Final"
```

### 2. Install Dependencies
```bash
pip3 install -r requirements.txt
```

### 3. Configure API Keys
Edit `.env` file and add your API keys:
```bash
GROQ_API_KEY=your_groq_api_key_here
GOOGLE_API_KEY=your_google_api_key_here  # Optional, for Gemini fallback
```

### 4. Start the Server
```bash
./start.sh
```

Or manually:
```bash
cd code_1
python3 app_new.py
```

### 5. Access the Application
Open your browser and navigate to:
- **Local**: http://127.0.0.1:5001
- **Network**: http://YOUR_IP:5001

---

## 📁 Project Structure

```
Farmer's Wallet Final/
├── code_1/                      # Main application code
│   ├── app_new.py              # Flask application (Groq AI)
│   ├── app_new_gemini.py       # Backup (Google Gemini)
│   ├── crop_price.py           # Price prediction ML model
│   ├── exp_budget.py           # Expense tracking logic
│   ├── loan_recommender.py     # Loan recommendation engine
│   ├── static/                 # CSS, JS, images
│   ├── templates/              # HTML templates
│   └── models/                 # ML models and data
├── docs/                        # Documentation
│   ├── DEPENDENCIES.md         # Dependency management guide
│   ├── VERSION_MANAGEMENT.md   # Version switching guide
│   └── SETUP.md               # Detailed setup instructions
├── backups/                     # Automated backups
├── archive/                     # Old/unused files
├── .env                        # Environment variables (API keys)
├── requirements.txt            # Python dependencies
├── start.sh                    # Smart startup script
├── backup.sh                   # Backup utility
└── README.md                   # This file
```

---

## 🔧 Configuration

### API Keys

#### Groq API (Recommended - Free)
1. Visit [console.groq.com](https://console.groq.com)
2. Sign up and create an API key
3. Add to `.env`: `GROQ_API_KEY=gsk_...`
4. **Free Tier**: 14,400 requests/day

#### Google Gemini API (Backup)
1. Visit [aistudio.google.com](https://aistudio.google.com)
2. Create an API key
3. Add to `.env`: `GOOGLE_API_KEY=AIza...`

### Switching Between APIs

**To use Groq (current):**
```bash
# Already configured
python3 app_new.py
```

**To switch back to Gemini:**
```bash
cp code_1/app_new_gemini.py code_1/app_new.py
cp .env.gemini .env
python3 app_new.py
```

---

## 🛠️ Development

### Check Dependencies
```bash
python3 check_dependencies.py
```

### Create Backup
```bash
./backup.sh "Description of changes"
```

### Update Dependencies
```bash
pip3 freeze > requirements.txt
```

---

## 🌍 Multi-Language Support

The application supports:
- 🇬🇧 English
- 🇮🇳 Hindi (हिंदी)
- 🇮🇳 Kannada (ಕನ್ನಡ)
- 🇮🇳 Tamil (தமிழ்)
- 🇮🇳 Telugu (తెలుగు)
- 🇮🇳 Malayalam (മലയാളം)

Language can be selected from the navigation bar.

---

## 📊 Tech Stack

### Backend
- **Framework**: Flask 3.1.0
- **AI**: Groq API (Llama 3.3 70B)
- **ML**: scikit-learn, pandas
- **Data**: JSON, CSV

### Frontend
- **HTML5** with semantic markup
- **CSS3** with modern design
- **Vanilla JavaScript**
- **Responsive** design

### AI Models
- **Primary**: Groq Llama 3.3 70B
- **Backup**: Google Gemini 2.0 Flash
- **ML**: Random Forest for price prediction

---

## 🔒 Security

- API keys stored in `.env` (not in version control)
- Input validation on all forms
- Error handling for API failures
- Rate limiting awareness

---

## 📈 Performance

- **AI Response Time**: 1-3 seconds (Groq)
- **Page Load**: < 1 second
- **Concurrent Users**: Supports multiple users
- **Free Tier**: 14,400 AI requests/day

---

## 🐛 Troubleshooting

### Server won't start
```bash
# Kill existing process
lsof -ti:5001 | xargs kill -9

# Restart
./start.sh
```

### Module not found errors
```bash
# Reinstall dependencies
pip3 install -r requirements.txt
```

### API quota exceeded
- Switch to Groq API (14,400 free requests/day)
- Or enable billing on Google Cloud

---

## 📝 License

This project is for educational and agricultural support purposes.

---

## 👥 Support

For issues or questions:
1. Check `docs/` folder for detailed guides
2. Review error messages in terminal
3. Verify API keys in `.env` file

---

## 🎯 Roadmap

- [ ] Mobile app version
- [ ] Offline mode support
- [ ] More crop types
- [ ] Weather integration
- [ ] Community features

---

**Made with ❤️ for Indian Farmers**
