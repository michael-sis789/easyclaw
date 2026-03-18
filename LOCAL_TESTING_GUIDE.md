# EasyClaw Local Testing Guide

## Quick Start (One Command)

```bash
cd /Users/chai/.openclaw/workspace/easyclaw_web
chmod +x setup_local_test.sh
./setup_local_test.sh
```

This will:
1. ✅ Check Python installation
2. ✅ Install required packages (Flask, etc.)
3. ✅ Set up SQLite database
4. ✅ Start the server
5. ✅ Show you the URLs to test

---

## Manual Setup (Step by Step)

### Step 1: Check Python
```bash
python3 --version
# Should show Python 3.8 or higher
```

### Step 2: Install Dependencies
```bash
pip3 install flask flask-cors requests
```

### Step 3: Initialize Database
```bash
cd /Users/chai/.openclaw/workspace/easyclaw_web
python3 << 'EOF'
import sqlite3
conn = sqlite3.connect('easyclaw.db')
with open('database/schema.sql', 'r') as f:
    conn.executescript(f.read())
with open('database/extended_schema.sql', 'r') as f:
    conn.executescript(f.read())
with open('database/seed_data.sql', 'r') as f:
    conn.executescript(f.read())
conn.commit()
conn.close()
print('Database ready!')
EOF
```

### Step 4: Start Server
```bash
python3 backend/server.py
```

---

## Test URLs

Once server is running, open these in your browser:

| URL | What to Test |
|-----|-------------|
| http://localhost:5000 | **Landing Page** - See 20 industries, click one |
| http://localhost:5000/login | **Login Page** - Try logging in (will fail without account) |
| http://localhost:5000/dashboard | **Dashboard** - Will redirect to login if not authenticated |

---

## API Testing (Optional)

Test the API endpoints with curl:

```bash
# Get all industries
curl http://localhost:5000/api/industries

# Get skills for a specific industry
curl http://localhost:5000/api/skills/by-industry/youtuber

# Get all skills
curl http://localhost:5000/api/skills
```

---

## What You Should See

### Landing Page (http://localhost:5000)
- 🎬 Dark theme with gradient header
- 🎬 "Select Your Industry" section with 20 cards
- 🎬 Each card shows: Icon, Name (EN + CN), Description
- 🎬 Click any card → Shows recommended skills popup
- 🎬 "Continue - RM50" button

### Login Page (http://localhost:5000/login)
- 🎬 Clean login form
- 🎬 Email + Password fields
- 🎬 "Purchase RM50 Access" link

### Dashboard (after login)
- 🎬 Stats cards (Active Skills, API Usage, Tasks, EC Points)
- 🎬 Quick Actions buttons
- 🎬 Recent Activity list
- 🎬 Recommended Skills
- 🎬 Left sidebar navigation

---

## Troubleshooting

### Problem: "Module not found"
```bash
pip3 install flask flask-cors requests
```

### Problem: "Port 5000 already in use"
```bash
# Edit backend/server.py, change last line to:
app.run(host='0.0.0.0', port=5001, debug=True)
# Then use http://localhost:5001
```

### Problem: Database errors
```bash
# Delete and recreate database
rm easyclaw.db
# Then run the database setup again
```

### Problem: Static files not loading
Make sure you're running from the correct directory:
```bash
cd /Users/chai/.openclaw/workspace/easyclaw_web
python3 backend/server.py
```

---

## Testing Checklist

- [ ] Landing page loads with 20 industries
- [ ] Clicking industry shows skill recommendations
- [ ] "Continue - RM50" shows payment options
- [ ] Login page loads
- [ ] Dashboard shows stats cards
- [ ] Sidebar navigation works
- [ ] API endpoints return JSON data

---

## Next Steps After Testing

Once you've tested and confirmed everything works:

1. **Continue Development** - Add more features
2. **Production Deploy** - Setup Netlify + Domain
3. **Payment Integration** - Connect ToyyibPay/Stripe

**Ready to continue building?**
