#!/usr/bin/env python3
"""
Reddit Auction Monitor - AI-Powered Agent
Monitors Reddit for auction-related questions and drafts responses
Built for Burgess Auctions LLC by Claude

IMPORTANT COMPLIANCE NOTICE:
This tool requires Reddit Data API approval before use.
Apply at: https://support.reddithelp.com/hc/en-us/requests/new

This tool is compliant with Reddit's Responsible Builder Policy:
- Personal, non-commercial use for community participation
- No data storage or commercialization
- No AI model training with Reddit content
- Respects rate limits and API terms
- Transparent about purpose (helping auctioneer participate in discussions)

User must obtain Reddit API approval and agree to all Reddit Terms before use.
"""

import os
import json
import praw
import anthropic
from datetime import datetime, timedelta
from typing import List, Dict, Tuple
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time

# ============================================================================
# CONFIGURATION
# ============================================================================

class Config:
    """Configuration settings for the Reddit monitor"""
    
    # Reddit API Credentials (you'll fill these in)
    REDDIT_CLIENT_ID = os.getenv('REDDIT_CLIENT_ID', 'YOUR_CLIENT_ID_HERE')
    REDDIT_CLIENT_SECRET = os.getenv('REDDIT_CLIENT_SECRET', 'YOUR_CLIENT_SECRET_HERE')
    REDDIT_USERNAME = os.getenv('REDDIT_USERNAME', 'YOUR_USERNAME_HERE')
    REDDIT_PASSWORD = os.getenv('REDDIT_PASSWORD', 'YOUR_PASSWORD_HERE')
    
    # Anthropic Claude API
    ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY', 'YOUR_ANTHROPIC_KEY_HERE')
    
    # Email settings (Gmail SMTP)
    EMAIL_FROM = os.getenv('EMAIL_FROM', 'your_email@gmail.com')
    EMAIL_TO = os.getenv('EMAIL_TO', 'zack@burgessauctions.com')
    EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD', 'YOUR_APP_PASSWORD_HERE')
    
    # Subreddits to monitor
    SUBREDDITS = [
        'RealEstate',
        'FirstTimeHomeBuyer',
        'realestateinvesting',
        'Flipping',
        'auction',
        'RealEstateForSale',
        'condos',
        'Indianapolis',
        'Indiana',
        'landlord',
        'PersonalFinanceCanada',
        'UKPersonalFinance',
        'AusProperty',
        'RealEstatePhotography',
        'realtors'
    ]
    
    # Keywords to search for
    KEYWORDS = [
        'auction',
        'auctioneer',
        'estate sale',
        'estate auction',
        'hibid',
        'auction ninja',
        'buying at auction',
        'real estate auction',
        'foreclosure auction',
        'online auction',
        'auction process',
        'auction house',
        'bidding',
        'buyer premium',
        'as-is sale'
    ]
    
    # Minimum relevance score (1-10) to include in digest
    MIN_RELEVANCE_SCORE = 6
    
    # Hours to look back (24 = daily digest)
    LOOKBACK_HOURS = 24
    
    # Storage file for tracking responded posts
    TRACKING_FILE = 'responded_posts.json'


# ============================================================================
# REDDIT MONITOR CLASS
# ============================================================================

class RedditAuctionMonitor:
    """Main monitoring agent"""
    
    def __init__(self):
        """Initialize Reddit and Claude API connections"""
        print("🚀 Initializing Reddit Auction Monitor...")
        
        # COMPLIANCE CHECK
        print("\n⚠️  REDDIT API COMPLIANCE CHECK")
        print("=" * 60)
        print("This tool requires Reddit Data API approval before use.")
        print("Have you received approval from Reddit? (yes/no)")
        
        approval = input("→ ").strip().lower()
        
        if approval != 'yes':
            print("\n❌ You must obtain Reddit API approval before using this tool.")
            print("\nTo apply:")
            print("1. Go to: https://support.reddithelp.com/hc/en-us/requests/new")
            print("2. Request: Data API Access")
            print("3. Explain: Personal monitoring for community participation")
            print("\nExiting...")
            exit(1)
        
        print("\n✅ Proceeding with Reddit API connection...")
        print("=" * 60 + "\n")
        
        # Initialize Reddit API
        self.reddit = praw.Reddit(
            client_id=Config.REDDIT_CLIENT_ID,
            client_secret=Config.REDDIT_CLIENT_SECRET,
            user_agent=f'Auction Monitor for /u/{Config.REDDIT_USERNAME}',
            username=Config.REDDIT_USERNAME,
            password=Config.REDDIT_PASSWORD
        )
        
        # Initialize Claude API
        self.claude = anthropic.Anthropic(api_key=Config.ANTHROPIC_API_KEY)
        
        # Load tracking data
        self.responded_posts = self.load_tracking()
        
        print("✅ Initialization complete!")
    
    def load_tracking(self) -> set:
        """Load list of posts we've already responded to"""
        if os.path.exists(Config.TRACKING_FILE):
            with open(Config.TRACKING_FILE, 'r') as f:
                data = json.load(f)
                return set(data.get('responded_posts', []))
        return set()
    
    def save_tracking(self):
        """Save tracking data to disk"""
        with open(Config.TRACKING_FILE, 'w') as f:
            json.dump({
                'responded_posts': list(self.responded_posts),
                'last_updated': datetime.now().isoformat()
            }, f, indent=2)
    
    def mark_as_responded(self, post_id: str):
        """Mark a post as responded to"""
        self.responded_posts.add(post_id)
        self.save_tracking()
    
    def find_relevant_posts(self) -> List[praw.models.Submission]:
        """Search Reddit for auction-related posts"""
        print(f"\n🔍 Searching {len(Config.SUBREDDITS)} subreddits...")
        
        relevant_posts = []
        cutoff_time = datetime.now() - timedelta(hours=Config.LOOKBACK_HOURS)
        
        for subreddit_name in Config.SUBREDDITS:
            try:
                subreddit = self.reddit.subreddit(subreddit_name)
                
                # Search for keyword mentions
                for keyword in Config.KEYWORDS:
                    try:
                        for post in subreddit.search(keyword, time_filter='day', limit=10):
                            # Check if post is new and we haven't responded
                            post_time = datetime.fromtimestamp(post.created_utc)
                            
                            if post_time > cutoff_time and post.id not in self.responded_posts:
                                relevant_posts.append(post)
                    except Exception as e:
                        print(f"   ⚠️  Error searching {keyword} in r/{subreddit_name}: {e}")
                        continue
                
                print(f"   ✓ Searched r/{subreddit_name}")
                time.sleep(0.5)  # Rate limiting
                
            except Exception as e:
                print(f"   ✗ Error accessing r/{subreddit_name}: {e}")
                continue
        
        # Remove duplicates
        unique_posts = {post.id: post for post in relevant_posts}.values()
        print(f"\n📊 Found {len(unique_posts)} potentially relevant posts")
        
        return list(unique_posts)
    
    def analyze_post_with_claude(self, post: praw.models.Submission) -> Tuple[int, str, str]:
        """
        Use Claude to analyze if post is worth responding to
        Returns: (relevance_score, reasoning, draft_response)
        """
        
        # Prepare post context
        post_content = f"""
Title: {post.title}
Subreddit: r/{post.subreddit}
Author: u/{post.author}
Text: {post.selftext[:1000] if post.selftext else '[No text content]'}
URL: https://reddit.com{post.permalink}
"""
        
        # Claude analysis prompt
        analysis_prompt = f"""You are analyzing Reddit posts for Zack Burgess, a licensed auctioneer (CAI, AMM) who runs Burgess Auctions LLC in Indiana. He's been an auctioneer for 30 years and specializes in estate auctions, real estate auctions, and online auctions.

REDDIT POST TO ANALYZE:
{post_content}

TASK 1 - RELEVANCE SCORING:
Rate this post's relevance for Zack to respond to, on a scale of 1-10:

1-3: Not relevant (unrelated to auctions, spam, or not a genuine question)
4-6: Marginally relevant (tangentially related, but Zack's expertise wouldn't add much value)
7-8: Relevant (genuine question where auctioneer expertise would be valuable)
9-10: Highly relevant (perfect opportunity to showcase expertise, help someone, build karma)

Consider:
- Is this a genuine question or discussion where auction expertise adds value?
- Would Zack's perspective as an auctioneer be uniquely helpful?
- Is the post recent and active (worth investing time in)?
- Is the subreddit appropriate for this type of response?

TASK 2 - REASONING:
Explain in 2-3 sentences WHY you gave this score.

TASK 3 - DRAFT RESPONSE (only if score is 7+):
If the score is 7 or higher, draft a response in Zack's voice that:
- Leads with "I'm an auctioneer..." for transparency
- Provides genuinely helpful, specific advice
- Uses his 30 years of experience
- Is conversational and authentic (not salesy)
- Is 200-400 words
- Ends with a follow-up question to keep discussion going

ZACK'S VOICE/STYLE:
- Straightforward and honest (Midwest values)
- Shares specific examples from experience
- Warns about common mistakes
- Not promotional (never mentions Burgess Auctions unless directly relevant to context)
- Friendly but professional
- Admits when he doesn't know something

OUTPUT FORMAT:
SCORE: [number 1-10]
REASONING: [your explanation]
DRAFT_RESPONSE: [your drafted response, or "N/A" if score below 7]
"""
        
        try:
            response = self.claude.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=2000,
                messages=[
                    {"role": "user", "content": analysis_prompt}
                ]
            )
            
            # Parse Claude's response
            response_text = response.content[0].text
            
            # Extract score
            score_line = [line for line in response_text.split('\n') if line.startswith('SCORE:')]
            score = int(score_line[0].split(':')[1].strip()) if score_line else 0
            
            # Extract reasoning
            reasoning_line = [line for line in response_text.split('\n') if line.startswith('REASONING:')]
            reasoning = reasoning_line[0].split(':', 1)[1].strip() if reasoning_line else "No reasoning provided"
            
            # Extract draft response
            draft_start = response_text.find('DRAFT_RESPONSE:')
            if draft_start != -1:
                draft_response = response_text[draft_start + 15:].strip()
            else:
                draft_response = "N/A"
            
            return score, reasoning, draft_response
            
        except Exception as e:
            print(f"   ✗ Error analyzing post: {e}")
            return 0, f"Error: {e}", "N/A"
    
    def generate_digest_email(self, analyzed_posts: List[Dict]) -> str:
        """Generate HTML email digest"""
        
        # Sort by relevance score
        analyzed_posts.sort(key=lambda x: x['score'], reverse=True)
        
        # Count by score range
        high_priority = [p for p in analyzed_posts if p['score'] >= 9]
        medium_priority = [p for p in analyzed_posts if 7 <= p['score'] < 9]
        low_priority = [p for p in analyzed_posts if 6 <= p['score'] < 7]
        
        html = f"""
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                h1 {{ color: #2D5016; }}
                h2 {{ color: #B8860B; border-bottom: 2px solid #B8860B; padding-bottom: 5px; }}
                .post {{ background: #F8F5EE; padding: 15px; margin: 15px 0; border-left: 4px solid #2D5016; }}
                .score {{ font-weight: bold; color: #B8860B; }}
                .high {{ border-left-color: #2D5016; }}
                .medium {{ border-left-color: #B8860B; }}
                .low {{ border-left-color: #999; }}
                .reasoning {{ font-style: italic; color: #666; margin: 10px 0; }}
                .draft {{ background: white; padding: 10px; margin: 10px 0; border: 1px solid #ddd; }}
                .metadata {{ color: #666; font-size: 0.9em; }}
                a {{ color: #2D5016; }}
            </style>
        </head>
        <body>
            <h1>🎯 Reddit Auction Monitor - Daily Digest</h1>
            <p><strong>Date:</strong> {datetime.now().strftime('%A, %B %d, %Y')}</p>
            
            <p><strong>Summary:</strong></p>
            <ul>
                <li>🔥 High Priority (9-10): {len(high_priority)} posts</li>
                <li>⚡ Medium Priority (7-8): {len(medium_priority)} posts</li>
                <li>💡 Low Priority (6): {len(low_priority)} posts</li>
                <li>📊 Total: {len(analyzed_posts)} relevant posts found</li>
            </ul>
            
            <hr>
        """
        
        # High priority posts
        if high_priority:
            html += "<h2>🔥 HIGH PRIORITY (Score 9-10)</h2>"
            for post_data in high_priority:
                html += self._format_post_html(post_data, 'high')
        
        # Medium priority posts
        if medium_priority:
            html += "<h2>⚡ MEDIUM PRIORITY (Score 7-8)</h2>"
            for post_data in medium_priority:
                html += self._format_post_html(post_data, 'medium')
        
        # Low priority posts
        if low_priority:
            html += "<h2>💡 LOW PRIORITY (Score 6)</h2>"
            for post_data in low_priority:
                html += self._format_post_html(post_data, 'low')
        
        html += """
            <hr>
            <p style="color: #666; font-size: 0.9em;">
                Generated by Reddit Auction Monitor AI Agent<br>
                Burgess Auctions LLC | Trusted Auctions, Timeless Results
            </p>
        </body>
        </html>
        """
        
        return html
    
    def _format_post_html(self, post_data: Dict, priority: str) -> str:
        """Format individual post for email"""
        return f"""
        <div class="post {priority}">
            <div class="score">Relevance Score: {post_data['score']}/10</div>
            <h3><a href="{post_data['url']}">{post_data['title']}</a></h3>
            <div class="metadata">
                📍 r/{post_data['subreddit']} | 
                👤 u/{post_data['author']} | 
                🕐 {post_data['created']}
            </div>
            <div class="reasoning">
                <strong>Why relevant:</strong> {post_data['reasoning']}
            </div>
            {f'''
            <div class="draft">
                <strong>📝 Suggested Response:</strong><br><br>
                {post_data['draft_response'].replace(chr(10), '<br>')}
            </div>
            ''' if post_data['draft_response'] != 'N/A' else ''}
            <p><strong>Original Post:</strong><br>
            {post_data['text'][:500]}{'...' if len(post_data['text']) > 500 else ''}</p>
        </div>
        """
    
    def send_email_digest(self, html_content: str):
        """Send email digest via Gmail SMTP"""
        print("\n📧 Sending email digest...")
        
        msg = MIMEMultipart('alternative')
        msg['Subject'] = f"Reddit Auction Monitor - {datetime.now().strftime('%B %d, %Y')}"
        msg['From'] = Config.EMAIL_FROM
        msg['To'] = Config.EMAIL_TO
        
        # Attach HTML content
        html_part = MIMEText(html_content, 'html')
        msg.attach(html_part)
        
        try:
            # Connect to Gmail SMTP
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(Config.EMAIL_FROM, Config.EMAIL_PASSWORD)
            server.send_message(msg)
            server.quit()
            
            print("   ✅ Email sent successfully!")
            
        except Exception as e:
            print(f"   ✗ Error sending email: {e}")
            print("   📄 Saving digest to file instead...")
            
            # Save to file as backup
            with open(f'digest_{datetime.now().strftime("%Y%m%d")}.html', 'w') as f:
                f.write(html_content)
            print(f"   ✅ Saved to digest_{datetime.now().strftime('%Y%m%d')}.html")
    
    def run(self):
        """Main execution flow"""
        print("\n" + "="*60)
        print("🎯 REDDIT AUCTION MONITOR - AI AGENT")
        print("   Burgess Auctions LLC")
        print("="*60)
        
        # Step 1: Find relevant posts
        posts = self.find_relevant_posts()
        
        if not posts:
            print("\n✅ No new relevant posts found in the last 24 hours.")
            return
        
        # Step 2: Analyze each post with Claude
        print(f"\n🤖 Analyzing {len(posts)} posts with Claude AI...")
        analyzed_posts = []
        
        for i, post in enumerate(posts, 1):
            print(f"\n   [{i}/{len(posts)}] Analyzing: {post.title[:60]}...")
            
            score, reasoning, draft = self.analyze_post_with_claude(post)
            
            if score >= Config.MIN_RELEVANCE_SCORE:
                analyzed_posts.append({
                    'id': post.id,
                    'title': post.title,
                    'subreddit': str(post.subreddit),
                    'author': str(post.author),
                    'url': f"https://reddit.com{post.permalink}",
                    'created': datetime.fromtimestamp(post.created_utc).strftime('%Y-%m-%d %H:%M'),
                    'text': post.selftext if post.selftext else '[No text content]',
                    'score': score,
                    'reasoning': reasoning,
                    'draft_response': draft
                })
                print(f"      ✓ Score: {score}/10 - {reasoning[:100]}...")
            else:
                print(f"      ✗ Score too low ({score}/10) - skipping")
            
            time.sleep(1)  # Rate limiting for Claude API
        
        # Step 3: Generate and send digest
        if analyzed_posts:
            print(f"\n📊 Found {len(analyzed_posts)} posts worth reviewing")
            html_digest = self.generate_digest_email(analyzed_posts)
            self.send_email_digest(html_digest)
        else:
            print("\n✅ No posts met the minimum relevance threshold.")
        
        print("\n" + "="*60)
        print("✅ MONITORING COMPLETE")
        print("="*60 + "\n")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    try:
        monitor = RedditAuctionMonitor()
        monitor.run()
    except KeyboardInterrupt:
        print("\n\n⚠️  Monitoring stopped by user")
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
