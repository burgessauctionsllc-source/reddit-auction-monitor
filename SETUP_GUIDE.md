# Reddit Auction Monitor - Complete Setup Guide

## 📋 Overview

This AI-powered agent monitors Reddit 24/7 for auction-related questions, uses Claude AI to filter and analyze posts, and sends you a daily digest with:
- Relevance scores (1-10)
- Reasoning why each post matters
- Pre-drafted responses in your voice
- Prioritized by opportunity

---

## 🚀 QUICK START (30 Minutes)

### Step 1: Get Reddit API Credentials (5 minutes)

1. Go to: https://www.reddit.com/prefs/apps
2. Scroll to bottom, click "Create App" or "Create Another App"
3. Fill out:
   - **Name:** `Burgess Auctions Monitor`
   - **Type:** Select "script"
   - **Description:** `Personal monitoring tool`
   - **About URL:** `https://www.burgessauctions.com`
   - **Redirect URI:** `http://localhost:8080`
4. Click "Create app"
5. **SAVE THESE VALUES:**
   - `client_id` - 14 characters under "personal use script"
   - `client_secret` - 27 characters shown as "secret"
   - Your Reddit username
   - Your Reddit password

### Step 2: Get Anthropic API Key (2 minutes)

You likely already have this, but if not:

1. Go to: https://console.anthropic.com/
2. Sign in
3. Go to "API Keys"
4. Copy your existing key or create new one
5. **SAVE THIS VALUE:** Your API key (starts with `sk-ant-`)

### Step 3: Set Up Gmail App Password (5 minutes)

**Important:** Don't use your regular Gmail password - create an App Password:

1. Go to: https://myaccount.google.com/apppasswords
2. Sign in to Google
3. Click "Select app" → Choose "Mail"
4. Click "Select device" → Choose "Other (Custom name)"
5. Enter: `Reddit Monitor`
6. Click "Generate"
7. **SAVE THIS VALUE:** The 16-character password (no spaces)

### Step 4: Install Python Dependencies (5 minutes)

**Option A: If you have Python installed:**

```bash
# Navigate to the project folder
cd /path/to/reddit_monitor

# Install dependencies
pip install -r requirements.txt
```

**Option B: If you DON'T have Python:**

Download and install Python 3.10+ from: https://www.python.org/downloads/

Then run the command above.

### Step 5: Configure Your Credentials (5 minutes)

1. Copy `.env.template` to `.env`:
   ```bash
   cp .env.template .env
   ```

2. Open `.env` in a text editor and fill in YOUR values:
   ```
   REDDIT_CLIENT_ID=your_actual_client_id
   REDDIT_CLIENT_SECRET=your_actual_secret
   REDDIT_USERNAME=your_reddit_username
   REDDIT_PASSWORD=your_reddit_password
   
   ANTHROPIC_API_KEY=sk-ant-your_actual_key
   
   EMAIL_FROM=your_email@gmail.com
   EMAIL_TO=zack@burgessauctions.com
   EMAIL_PASSWORD=your_16char_app_password
   ```

3. Save the file

### Step 6: Update the Script to Use .env File (2 minutes)

Edit `reddit_auction_monitor.py` and change line 20 to:

```python
from dotenv import load_dotenv
load_dotenv()  # Add this line right after imports
```

### Step 7: Test Run (5 minutes)

```bash
python reddit_auction_monitor.py
```

**What you should see:**
```
🚀 Initializing Reddit Auction Monitor...
✅ Initialization complete!

============================================================
🎯 REDDIT AUCTION MONITOR - AI AGENT
   Burgess Auctions LLC
============================================================

🔍 Searching 15 subreddits...
   ✓ Searched r/RealEstate
   ✓ Searched r/FirstTimeHomeBuyer
   ...

📊 Found 12 potentially relevant posts

🤖 Analyzing 12 posts with Claude AI...
   [1/12] Analyzing: How do real estate auctions work?...
      ✓ Score: 9/10 - Genuine question from first-time buyer...
   ...

📧 Sending email digest...
   ✅ Email sent successfully!

============================================================
✅ MONITORING COMPLETE
============================================================
```

---

## ⚙️ CONFIGURATION OPTIONS

### Customizing Subreddits

Edit `reddit_auction_monitor.py` around line 35:

```python
SUBREDDITS = [
    'RealEstate',
    'FirstTimeHomeBuyer',
    # Add your own:
    'YourCityName',
    'YourStateName',
]
```

### Customizing Keywords

Edit line 52:

```python
KEYWORDS = [
    'auction',
    'auctioneer',
    # Add your own:
    'estate liquidation',
    'probate sale',
]
```

### Adjusting Relevance Threshold

In `.env` file:

```
# Only include posts scored 7+ (default is 6)
MIN_RELEVANCE_SCORE=7
```

### Changing Time Window

```
# Look back 48 hours instead of 24
LOOKBACK_HOURS=48
```

---

## 📅 SCHEDULING (Run Automatically Every Day)

### Option A: Windows Task Scheduler

1. Open "Task Scheduler"
2. Click "Create Basic Task"
3. Name: `Reddit Auction Monitor`
4. Trigger: Daily at 8:00 AM
5. Action: Start a program
6. Program: `C:\Path\To\Python\python.exe`
7. Arguments: `C:\Path\To\reddit_auction_monitor.py`
8. Finish

### Option B: Mac/Linux Cron Job

1. Open terminal
2. Type: `crontab -e`
3. Add this line (runs daily at 8am):
   ```
   0 8 * * * /usr/bin/python3 /path/to/reddit_auction_monitor.py
   ```
4. Save and exit

### Option C: Cloud Hosting (Recommended - Always Running)

**Using Replit (Free tier):**

1. Go to https://replit.com
2. Create new Python Repl
3. Upload all files
4. Add secrets (Reddit API, etc.) in Secrets tab
5. Use Replit's "Always On" feature ($7/month)
6. Add a cron job within Replit to run daily

**Using Google Cloud (Free tier for small usage):**

1. Set up Google Cloud Functions
2. Upload script
3. Set trigger: Cloud Scheduler (daily at 8am)
4. No server maintenance needed

---

## 📊 UNDERSTANDING YOUR DIGEST

### Email Structure:

**Header:**
- Date
- Summary counts (high/medium/low priority)

**High Priority (Score 9-10):**
- Perfect opportunities
- Respond to these first
- Pre-drafted responses included

**Medium Priority (Score 7-8):**
- Good opportunities
- Respond if you have time
- Pre-drafted responses included

**Low Priority (Score 6):**
- Marginally relevant
- Optional to respond
- Usually no draft provided

### Each Post Shows:

- **Relevance Score:** 1-10 rating
- **Title & Link:** Click to go directly to Reddit
- **Metadata:** Subreddit, author, timestamp
- **Reasoning:** Why Claude thinks it's relevant
- **Suggested Response:** Pre-drafted in your voice (if score 7+)
- **Original Post:** First 500 characters

---

## 🎯 USING THE SYSTEM EFFECTIVELY

### Daily Workflow:

**8:00 AM:** Agent runs automatically, sends digest

**8:30 AM:** You review email digest
- High priority posts: Respond within 2-4 hours
- Medium priority: Respond same day
- Low priority: Optional

**Review Suggested Responses:**
- Copy the draft
- Add personal touches
- Post to Reddit
- Mark as responded (agent tracks this automatically on next run)

### Best Practices:

✅ **DO:**
- Respond to high-priority posts within hours (Reddit rewards early responses)
- Personalize the drafted responses (don't copy-paste verbatim)
- Engage with follow-up questions
- Track which types of posts get best karma/engagement

❌ **DON'T:**
- Ignore high-priority posts (missed opportunities)
- Copy-paste drafts without reading them
- Respond to everything (quality over quantity)
- Mention Burgess Auctions unless contextually relevant

---

## 🔧 TROUBLESHOOTING

### "Error: Invalid credentials"
- Check your `.env` file has correct Reddit API credentials
- Verify Reddit username/password are correct
- Make sure client_id and client_secret match exactly

### "Error: Anthropic API"
- Verify your API key is correct
- Check you have credits remaining at console.anthropic.com
- Make sure key starts with `sk-ant-`

### "Error: Failed to send email"
- Verify you're using Gmail App Password, not regular password
- Check EMAIL_FROM and EMAIL_TO are correct
- Ensure "Less secure app access" is enabled (if using old Gmail)
- Try generating a new App Password

### "No posts found"
- Normal! Not every day will have relevant posts
- Try lowering MIN_RELEVANCE_SCORE to 5
- Verify keywords are relevant

### "Too many low-quality results"
- Increase MIN_RELEVANCE_SCORE to 8
- Refine your keywords to be more specific
- Remove overly broad subreddits

---

## 📈 TRACKING PERFORMANCE

### Metrics to Track:

Create a simple spreadsheet:

| Date | Posts Found | High Priority | Responded | Karma Earned | Comments |
|------|-------------|---------------|-----------|--------------|----------|
| 6/1  | 12          | 3             | 3         | 45           | Great engagement on r/Flipping |
| 6/2  | 8           | 2             | 2         | 32           | ... |

### What to Optimize:

**If karma is low:**
- Focus only on high-priority (9-10) posts
- Personalize responses more
- Respond faster (within 2 hours)

**If you're overwhelmed:**
- Increase MIN_RELEVANCE_SCORE to 8
- Reduce number of subreddits
- Only respond to 9-10 scores

**If not enough opportunities:**
- Lower MIN_RELEVANCE_SCORE to 5
- Add more subreddits
- Add more keywords

---

## 💰 COST ESTIMATE

**Reddit API:** Free
**Anthropic Claude API:** ~$0.50-2.00/day depending on volume
  - Analyzing 20 posts/day ≈ $1/day = $30/month
**Gmail SMTP:** Free
**Hosting (if using cloud):** $0-7/month

**Total: ~$30-40/month**

**ROI:** If this helps you land ONE extra auction client per year, it pays for itself 100x over.

---

## 🔒 SECURITY BEST PRACTICES

1. ✅ Never commit `.env` file to GitHub (add to `.gitignore`)
2. ✅ Use App Passwords, not real passwords
3. ✅ Keep API keys secret
4. ✅ Review agent behavior weekly
5. ✅ Rotate credentials every 90 days

---

## 🆘 SUPPORT

**Having Issues?**

1. Check this guide first
2. Review error messages carefully
3. Test each API credential individually
4. Check logs in `responded_posts.json` for what's been tracked

**Need Help?**

Contact Claude (who built this for you) or a Python developer to debug.

---

## 🚀 ADVANCED FEATURES (Future Enhancements)

Want to add:
- Slack notifications instead of email?
- Auto-posting responses (with approval)?
- Sentiment analysis?
- Competitor monitoring?
- Weekly performance reports?

These are all possible! The foundation is built.

---

## ✅ CHECKLIST - Am I Ready to Run?

- [ ] Reddit API credentials obtained and saved
- [ ] Anthropic API key obtained and saved
- [ ] Gmail App Password created and saved
- [ ] Python 3.10+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created and filled with real credentials
- [ ] Test run completed successfully
- [ ] Daily schedule configured (Task Scheduler / Cron / Cloud)
- [ ] Email digest received and reviewed
- [ ] First response posted to Reddit

---

**You're all set! The agent is now monitoring Reddit 24/7 for auction opportunities.**

Questions? Review this guide or check the inline code comments for details.

Happy monitoring! 🎯
