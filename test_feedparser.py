"""Quick test script for feedparser directly."""
import feedparser

# Test multiple RSS feeds
RSS_FEEDS = [
    "https://economictimes.indiatimes.com/jobs/rssfeeds/1413961.cms",
    "https://www.livemint.com/rss/career",
    "https://www.thehindu.com/education/feeder/default.rss",
    "https://www.hindustantimes.com/feeds/rss/education/rssfeed.xml",
    "https://yourstory.com/feed",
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

print("\n\nDone testing feeds.")
