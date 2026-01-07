# Farmer's Wallet - Version Management

## 🔄 How to Switch Between API Providers

You now have backups for both Google Gemini and Groq versions.

---

## 📦 Available Versions

### **Google Gemini Version** (Current Backup)
- **File**: `code_1/app_new_gemini.py`
- **API Key**: `.env.gemini`
- **Model**: `gemini-2.0-flash`
- **Backup**: `backups/backup_YYYYMMDD_HHMMSS/`

### **Groq Version** (Coming Soon)
- **File**: `code_1/app_new.py` (will be updated)
- **API Key**: `.env` (will be updated)
- **Model**: `llama-3.3-70b-versatile`

---

## 🔄 How to Switch Back to Google Gemini

### **Option 1: Quick Switch (Recommended)**
```bash
cd "/Users/aadhavanap/Desktop/Farmer's Wallet Final"

# Copy Gemini version back
cp code_1/app_new_gemini.py code_1/app_new.py

# Restore Gemini API key
cp .env.gemini .env

# Restart server
./start.sh
```

### **Option 2: Restore from Full Backup**
```bash
cd "/Users/aadhavanap/Desktop/Farmer's Wallet Final"

# List available backups
ls -lh backups/

# Restore from specific backup (use the latest one)
cp -r backups/backup_YYYYMMDD_HHMMSS/code_1/* code_1/

# Restart server
./start.sh
```

---

## 🚀 How to Switch to Groq (After Setup)

```bash
cd "/Users/aadhavanap/Desktop/Farmer's Wallet Final"

# Groq version will be in app_new.py
# Just make sure .env has GROQ_API_KEY

# Restart server
./start.sh
```

---

## 📋 Quick Reference

### **Current Files:**
- `code_1/app_new.py` - Active version (will become Groq)
- `code_1/app_new_gemini.py` - Google Gemini backup
- `.env` - Active API key (will become Groq)
- `.env.gemini` - Google Gemini API key backup

### **Backups:**
- `backups/backup_YYYYMMDD_HHMMSS/` - Full timestamped backups
- `backups/CHANGELOG.txt` - List of all backups

---

## ⚠️ Important Notes

1. **Always backup before switching**: Run `./backup.sh "description"`
2. **Test after switching**: Make sure the API works
3. **Keep both API keys**: Don't delete `.env.gemini`
4. **Check dependencies**: Run `python3 check_dependencies.py`

---

## 🆘 Emergency Restore

If something breaks:
```bash
# Restore Gemini version
cp code_1/app_new_gemini.py code_1/app_new.py
cp .env.gemini .env

# Or restore from latest backup
LATEST_BACKUP=$(ls -t backups/ | head -1)
cp -r "backups/$LATEST_BACKUP/code_1/"* code_1/
```

---

## 📝 Changelog

- **2026-01-07 18:25**: Created backup before switching to Groq
  - Saved: `app_new_gemini.py`, `.env.gemini`
  - Full backup in: `backups/backup_YYYYMMDD_HHMMSS/`
