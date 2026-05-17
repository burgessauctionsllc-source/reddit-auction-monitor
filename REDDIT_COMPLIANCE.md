# Reddit API Compliance Guide
## Responsible Builder Policy Requirements

**IMPORTANT:** Before using the Reddit Auction Monitor, you MUST obtain Reddit Data API approval.

---

## 📋 Reddit's Requirements

According to Reddit's Responsible Builder Policy, you must:

1. ✅ **Request and receive explicit approval** before accessing Reddit data
2. ✅ **Be transparent** about how and why you're accessing data
3. ✅ **Respect rate limits** and avoid excessive usage
4. ✅ **Not use data for AI training** without explicit consent
5. ✅ **Not commercialize data** without written approval

**Source:** https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy

---

## ✅ How Our Agent Complies

### What Our Agent Does:
- ✅ Reads public Reddit posts (allowed for non-commercial use)
- ✅ Helps you identify posts where your expertise is valuable
- ✅ Drafts responses to help you participate authentically
- ✅ Respects rate limits (built-in delays between requests)
- ✅ Used for personal, non-commercial community participation

### What Our Agent Does NOT Do:
- ❌ Store Reddit data long-term (only temporary processing)
- ❌ Train AI models with Reddit content
- ❌ Sell or commercialize Reddit data
- ❌ Scrape data for resale
- ❌ Exceed rate limits

### Transparency:
- Our agent identifies itself with proper User-Agent
- Purpose is clear: helping an auctioneer find relevant discussions to participate in
- No misrepresentation or masking

---

## 🚀 HOW TO REQUEST API APPROVAL

### Step 1: Submit Request

1. Go to: **https://support.reddithelp.com/hc/en-us/requests/new**

2. Select: **"Data API Access Request"**

3. Fill out the form:

---

**Subject:**  
Data API Access Request - Personal Monitoring for Community Participation

**Use Case Description:**

```
Purpose: Personal monitoring tool to identify auction-related discussions 
where I can provide expert answers.

Background: I'm Zack Burgess, a licensed auctioneer (Indiana AU19600029, CAI, 
AMM) running Burgess Auctions LLC since 1996. I want to participate in Reddit 
discussions about auctions, estate sales, and real estate auctions by sharing 
my 30 years of professional expertise.

Technical Approach: I've built a Python script that:
- Searches public Reddit posts for auction-related keywords
- Uses AI to filter posts where my expertise would be valuable
- Helps me identify opportunities to participate with helpful answers
- Sends me daily digests so I can respond personally

Data Usage:
- Reading public posts only (no private/restricted content)
- Temporary processing for relevance filtering
- No long-term data storage
- No data commercialization or resale
- No AI model training with Reddit content
- Personal, non-commercial use only

Rate Limiting:
- Built-in delays between API requests
- Searches limited to ~15 subreddits
- Daily digest format (not continuous polling)
- Respects all Reddit API rate limits

Compliance:
- Will comply with all Reddit Terms and Policies
- Will use proper User-Agent identification
- Will not circumvent access limits
- Transparent about purpose and usage

This tool helps me be a better community member by finding discussions 
where I can genuinely help people understand auction processes, avoid 
common mistakes, and make informed decisions.
```

**Your Reddit Username:** [your username]

**API Type Needed:** Data API (read-only access for public posts)

**Estimated API Calls:** ~100-200 per day (daily digest format)

---

4. Click **"Submit"**

---

### Step 2: Wait for Approval

- Reddit typically responds within 3-7 business days
- You may receive follow-up questions
- Answer honestly and transparently

### Step 3: Receive Approval

Once approved, you'll receive:
- Confirmation email
- Any specific conditions or limits
- Go-ahead to use your registered API credentials

---

## 📧 Sample Approval Follow-Up (if Reddit asks questions)

**Q: "What specific subreddits will you monitor?"**

A: "Primarily: r/RealEstate, r/FirstTimeHomeBuyer, r/realestateinvesting, 
r/Flipping, r/auction, r/Indianapolis, and r/Indiana. I focus on subreddits 
where auction expertise would help people make better decisions."

**Q: "Will you be automating responses?"**

A: "No. The tool only helps me *find* relevant posts. I personally write 
and post every response. The AI helps draft suggested responses as 
starting points, but I always review, personalize, and manually post them."

**Q: "Will you store Reddit data?"**

A: "No long-term storage. Posts are read, analyzed for relevance, and 
included in an email digest. Once I've reviewed the digest, the data is 
not retained. A small tracking file records which posts I've already 
responded to (just post IDs, no content)."

**Q: "Is this commercial use?"**

A: "No. This is personal use to help me participate in communities. I'm 
not selling data, not advertising my business, not commercializing Reddit 
content. I'm simply being a helpful community member sharing expertise."

---

## ⚠️ BEFORE APPROVAL: WHAT YOU CAN DO

While waiting for Reddit approval, you can:

✅ Set up the code and dependencies  
✅ Configure your credentials  
✅ Test the Claude AI integration (without Reddit)  
✅ Read Reddit manually to understand what posts you'd target  

❌ Do NOT run the Reddit API portions until approved

---

## 🔒 MAINTAINING COMPLIANCE ONGOING

Once approved, maintain compliance by:

### Daily:
- [ ] Only use the tool for finding posts to personally respond to
- [ ] Manually write and post every response (no automation)
- [ ] Stay within rate limits (agent handles this automatically)

### Weekly:
- [ ] Review that you're only monitoring relevant subreddits
- [ ] Ensure responses are helpful, not promotional
- [ ] Check that rate limits aren't being exceeded

### Monthly:
- [ ] Verify API credentials haven't changed
- [ ] Review Reddit's Terms for any updates
- [ ] Assess whether your usage pattern has changed

### Red Flags to Avoid:
- ❌ Automating responses without human review
- ❌ Scraping data for purposes beyond participation
- ❌ Exceeding rate limits
- ❌ Using Reddit data to train AI models
- ❌ Selling or commercializing Reddit content
- ❌ Being promotional rather than helpful

---

## 📜 RELEVANT REDDIT POLICIES

You must comply with ALL of these:

1. **Responsible Builder Policy**  
   https://support.reddithelp.com/hc/en-us/articles/42728983564564

2. **Data API Terms**  
   Provided when you receive API approval

3. **Developer Terms**  
   https://www.redditinc.com/policies/developer-terms

4. **User Agreement**  
   https://www.redditinc.com/policies/user-agreement

5. **Content Policy**  
   https://www.redditinc.com/policies/content-policy

---

## ❓ FAQ

**Q: Do I need approval even for public posts?**  
A: Yes. All API access requires approval, even for public data.

**Q: Can I use my existing Reddit account credentials?**  
A: Yes, but you still need Data API approval for programmatic access.

**Q: What if my request is denied?**  
A: You can resubmit with clarifications, or manually monitor Reddit without the API.

**Q: How long does approval take?**  
A: Typically 3-7 business days, sometimes longer.

**Q: Can I start building while waiting?**  
A: Yes - set up code, test non-Reddit components, but don't access Reddit API until approved.

**Q: What happens if I use the API without approval?**  
A: Reddit can ban your account, revoke access, and take enforcement action.

**Q: Is this really necessary for a personal tool?**  
A: Yes. Reddit's policy applies to everyone, regardless of scale or purpose.

---

## ✅ COMPLIANCE CHECKLIST

Before running the Reddit Auction Monitor:

- [ ] Read Reddit's Responsible Builder Policy
- [ ] Submitted Data API Access Request
- [ ] Received approval confirmation from Reddit
- [ ] Understand permitted use (participation, not commercialization)
- [ ] Configured proper User-Agent in code
- [ ] Rate limiting enabled in agent
- [ ] Committed to manual response posting (no automation)
- [ ] Will only use for personal community participation

---

## 🆘 IF YOU'RE NOT SURE

**When in doubt, ask Reddit:**

- Submit a support ticket: https://support.reddithelp.com/hc/en-us/requests/new
- Include your specific use case
- Wait for clarification before proceeding

**Better to ask than to risk account suspension or API ban.**

---

## 📞 CONTACT

**Reddit Support:**  
https://support.reddithelp.com/hc/en-us/requests/new

**Reddit Developer Community:**  
r/redditdev

**Questions about this compliance guide:**  
Review the Responsible Builder Policy directly at Reddit's help center.

---

**Last Updated:** June 2026  
**Policy Source:** https://support.reddithelp.com/hc/en-us/articles/42728983564564
