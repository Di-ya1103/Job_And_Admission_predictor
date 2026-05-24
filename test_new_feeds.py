"""Test new RSS feeds added."""
import feedparser

# Test new RSS feeds
NEW_FEEDS = [
    "https://www.indiatoday.in/rss/1206466",  # India Today Business
    "https://www.business-standard.com/rss/homefeed-topstories.php",
    "https://www.thehindu.com/business/feeder/default.rss",
    "https://www.dnaindia.com/rss/feeds_rssnews.xml?id=4&t=education",
]

for url in NEW_FEEDS:
    print(f"\n--- Testing: {url} ---")
    try:
        feed = feedparser.parse(url)
        print(f"Status: {feed.status if hasattr(feed, 'status') else 'N/A'}")
        print(f"Entries: {len(feed.entries)}")
        if feed.entries:
            print(f"First: {feed.entries[0].get('title', 'N/A')[:50]}")
    except Exception as e:
        print(f"ERROR: {e}")
