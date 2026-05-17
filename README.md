# Reddit Auction Monitor - AI Agent

**Built for Burgess Auctions LLC**

An AI-powered monitoring agent that scours Reddit 24/7 for auction-related questions, analyzes them with Claude AI, and sends you daily digests with pre-drafted responses.

---

## ⚠️ IMPORTANT: REDDIT API APPROVAL REQUIRED

**YOU MUST REQUEST AND RECEIVE REDDIT DATA API APPROVAL BEFORE USING THIS TOOL.**

This is required by Reddit's Responsible Builder Policy, even for personal, non-commercial use.

**How to request approval:**
1. Go to: https://support.reddithelp.com/hc/en-us/requests/new
2. Request: "Data API Access"
3. Explain: Personal monitoring for community participation

**See REDDIT_COMPLIANCE.md for complete instructions and sample request.**

Expected approval time: 3-7 business days

---

## 🎯 What This Does

- ✅ Monitors 15+ subreddits for auction-related discussions
- ✅ Uses Claude AI to score relevance (1-10)
- ✅ Drafts responses in your authentic voice
- ✅ Sends daily email digest with priorities
- ✅ Tracks which posts you've responded to
- ✅ Learns what works over time

---

## ⚡ Quick Start

### Option 1: Automated Setup (Recommended)

```bash
python setup_wizard.py
```

Follow the prompts - takes 10 minutes.

### Option 2: Manual Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Copy and configure `.env`:
   ```bash
   cp .env.template .env
   # Edit .env with your credentials
   ```

3. Run the agent:
   ```bash
   python reddit_auction_monitor.py
   ```

---

## 📚 Documentation

- **SETUP_GUIDE.md** - Complete setup instructions (30 pages)
- **Inline code comments** - Detailed technical documentation

---

## 💰 Cost

- Reddit API: Free
- Claude API: ~$30-40/month (depends on volume)
- Email: Free (Gmail SMTP)
- **Total: ~$30-40/month**

**ROI:** One additional auction client pays for this 100x over.

---

## 📊 What You Get Daily

**Email digest with:**

1. **High Priority (9-10)** - Perfect opportunities
   - Pre-drafted responses included
   - Respond within 2-4 hours

2. **Medium Priority (7-8)** - Good opportunities  
   - Pre-drafted responses included
   - Respond same day if time allows

3. **Low Priority (6)** - Optional
   - Review if you have extra time

**Each post shows:**
- Relevance score & reasoning
- Direct link to Reddit
- Suggested response (in your voice)
- Original post content

---

## 🔧 Files Included

```
reddit_auction_monitor/
├── reddit_auction_monitor.py   # Main agent (350 lines)
├── setup_wizard.py              # Interactive setup
├── requirements.txt             # Python dependencies
├── .env.template                # Configuration template
├── SETUP_GUIDE.md               # Complete documentation
└── README.md                    # This file
```

---

## 🚀 Advanced Features

- Customize subreddits and keywords
- Adjust relevance thresholds
- Change time windows (24h, 48h, etc.)
- Schedule automated daily runs
- Track performance metrics
- Deploy to cloud (Replit, Google Cloud)

See **SETUP_GUIDE.md** for details.

---

## 🆘 Troubleshooting

**"Error: Invalid credentials"**
→ Check `.env` file has correct API keys

**"No posts found"**
→ Normal! Not every day has relevant posts

**"Email failed"**
→ Use Gmail App Password, not regular password

See **SETUP_GUIDE.md** Section "Troubleshooting" for more.

---

## 📈 Success Metrics to Track

- Posts found per day
- Karma earned per response
- Best performing subreddits
- Most valuable post types
- Response rate

Create a simple spreadsheet to optimize over time.

---

## 🔒 Security

- Never commit `.env` to GitHub
- Use App Passwords, not real passwords
- Keep API keys secret
- Review agent behavior regularly

---

## 📞 Support

Built by Claude for Zack Burgess / Burgess Auctions LLC.

Questions? Review SETUP_GUIDE.md or check inline code comments.

---

**Trusted Auctions, Timeless Results.**  
**Integrity in Every Lot. Care in Every Sale.**

Burgess Auctions LLC | Since 1996
