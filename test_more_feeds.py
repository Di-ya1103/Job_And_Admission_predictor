"""Quick test more RSS feeds."""
import feedparser

# Test more RSS feeds from the code
RSS_FEEDS = [
    "https://www.moneycontrol.com/rss/business.xml",
    "https://feeds.feedburner.com/ndtvnews-business",
    "https://www.indiatoday.in/rss/1206578",
    "https://timesofindia.indiatimes.com/rss/4719161.cms",
    "https://inc42.com/feed/",
    "https://www.hindustantimes.com/feeds/rss/news/rssfeed.xml",
    "https://timesofindia.indiatimes.com/rss/4719146.cms",
]

for RSS_URL in RSS_FEEDS:
    print(f"\n--- Testing: {RSS_URL} ---")
    try:
        feed = feedparser.parse(RSS_URL)
        print(f"Status: {feed.status if hasattr(feed, 'status') else 'N/A'}")
        print(f"Bozo (parse errors): {feed.bozo}")
        print(f"Entries count: {len(feed.entries)}")
        
        if feed.entries:
            entry = feed.entries[0]
            print(f"First entry title: {entry.get('title', 'N/A')[:60]}")
        else:
            print("No entries found")
    except Exception as e:
        print(f"ERROR: {e}")

print("\n\nDone testing more feeds.")
