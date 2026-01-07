# Project Structure - Farmer's Wallet

## 📁 Clean Production Structure

```
Farmer's Wallet Final/
│
├── 📄 README.md                 # Main documentation
├── 📄 requirements.txt          # Python dependencies (frozen versions)
├── 📄 .env                      # API keys (DO NOT commit to git)
├── 📄 .env.example             # Template for .env
├── 📄 .gitignore               # Git ignore rules
│
├── 🔧 start.sh                  # Smart startup script
├── 🔧 backup.sh                 # Backup utility
├── 🔧 check_dependencies.py     # Dependency checker
│
├── 📂 code_1/                   # Main application
│   ├── app_new.py              # Flask app (Groq AI) ⭐ MAIN
│   ├── app_new_gemini.py       # Backup (Google Gemini)
│   ├── crop_price.py           # ML price prediction
│   ├── exp_budget.py           # Expense tracking
│   ├── loan_recommender.py     # Loan recommendations
│   │
│   ├── 📂 static/              # Frontend assets
│   │   ├── css/main.css       # Styles
│   │   └── js/main.js         # JavaScript
│   │
│   ├── 📂 templates/           # HTML templates
│   │   ├── home.html
│   │   ├── financial_combined.html
│   │   ├── expense_form.html
│   │   ├── crop_prediction.html
│   │   └── loan_recommendations.html
│   │
│   └── 📂 models/              # ML models & data
│       ├── *.pkl               # Trained models
│       └── *.csv               # Training data
│
├── 📂 docs/                     # Documentation
│   ├── DEPENDENCIES.md         # Dependency management
│   ├── VERSION_MANAGEMENT.md   # API switching guide
│   ├── SETUP.md               # Detailed setup
│   └── ...                    # Other docs
│
├── 📂 backups/                  # Automated backups
│   ├── CHANGELOG.txt          # Backup history
│   └── backup_YYYYMMDD_HHMMSS/ # Timestamped backups
│
└── 📂 archive/                  # Old/unused files
    ├── farmer_Loan_recommender-main/
    └── fine_tune_RAG.py
```

---

## 🎯 Key Files Explained

### **Production Files** (Keep These)

| File | Purpose | Important |
|------|---------|-----------|
| `code_1/app_new.py` | Main Flask application (Groq) | ⭐⭐⭐ |
| `code_1/app_new_gemini.py` | Backup (Google Gemini) | ⭐⭐ |
| `requirements.txt` | Frozen dependencies | ⭐⭐⭐ |
| `.env` | API keys (SECRET!) | ⭐⭐⭐ |
| `start.sh` | Smart startup | ⭐⭐ |
| `README.md` | Main documentation | ⭐⭐⭐ |

### **Support Files** (Useful)

| File | Purpose |
|------|---------|
| `backup.sh` | Create backups |
| `check_dependencies.py` | Verify packages |
| `.env.example` | Template for API keys |
| `.gitignore` | Git ignore rules |

### **Documentation** (Reference)

| File | Content |
|------|---------|
| `docs/DEPENDENCIES.md` | How to manage packages |
| `docs/VERSION_MANAGEMENT.md` | Switch between APIs |
| `docs/SETUP.md` | Detailed setup guide |

### **Archived** (Can Delete if Needed)

| Folder | Content |
|--------|---------|
| `archive/` | Old unused files |
| `backups/code_1_backup_*` | Old backups (keep latest) |

---

## 🗑️ Safe to Delete

If you want to reduce size further:

```bash
# Delete old backups (keep latest 2)
cd backups
ls -t | tail -n +3 | xargs rm -rf

# Delete archive (if you don't need old code)
rm -rf archive/

# Delete .github (if not using GitHub)
rm -rf .github/
```

---

## 📊 File Sizes

**Total Project**: ~50-100 MB
- `code_1/models/`: ~30-40 MB (ML models)
- `backups/`: ~20-30 MB (can be cleaned)
- `code_1/`: ~10-15 MB (application)
- `docs/`: ~1 MB (documentation)

---

## ✅ Production Checklist

- [x] Clean folder structure
- [x] Organized documentation
- [x] Proper .gitignore
- [x] Environment variable template
- [x] Frozen dependencies
- [x] Backup system
- [x] Comprehensive README
- [x] Archived unused files
- [x] Smart startup script
- [x] Version management

---

## 🚀 Quick Commands

```bash
# Start the application
./start.sh

# Create backup
./backup.sh "description"

# Check dependencies
python3 check_dependencies.py

# View structure
tree -L 2 -I '__pycache__|*.pyc'
```

---

**Your project is now production-ready!** 🎯
