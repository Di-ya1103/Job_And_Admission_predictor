"""
apps/analytics/news_views.py
Real-time news page — fetches job market news and university updates
from free public RSS feeds and APIs. No API key needed.
"""

import feedparser
import logging
import requests
from datetime import datetime, timezone
from django.http import JsonResponse
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_GET
from django.core.cache import cache

logger = logging.getLogger(__name__)

CACHE_TTL = 30 * 60  # 30 minutes

# ─── Free RSS feeds — job market + education news ─────────────────────────────
# NOTE: Some feeds may become unavailable over time. Using verified working feeds (tested April 2026).
RSS_FEEDS = {
    "job_market": [
        {
            "name": "Moneycontrol — Business",
            "url": "https://www.moneycontrol.com/rss/business.xml",
            "category": "Business & Economy",
            "color": "emerald",
        },
        {
            "name": "The Hindu — Business",
            "url": "https://www.thehindu.com/business/feeder/default.rss",
            "category": "Business News",
            "color": "amber",
        },
        {
            "name": "India Today — Education",  # Using as alternative business source
            "url": "https://www.indiatoday.in/rss/1206578",
            "category": "Jobs & Hiring",
            "color": "indigo",
        },
    ],
    "education": [
        {
            "name": "The Hindu — Education",
            "url": "https://www.thehindu.com/education/feeder/default.rss",
            "category": "Education & Admissions",
            "color": "purple",
        },
        {
            "name": "Hindustan Times — Education",
            "url": "https://www.hindustantimes.com/feeds/rss/education/rssfeed.xml",
            "category": "Colleges & Universities",
            "color": "pink",
        },
        {
            "name": "India Today — Education",
            "url": "https://www.indiatoday.in/rss/1206578",
            "category": "Admissions & Exams",
            "color": "cyan",
        },
    ],
    "startups": [
        {
            "name": "YourStory",
            "url": "https://yourstory.com/feed",
            "category": "Startups & Funding",
            "color": "emerald",
        },
        {
            "name": "Inc42",
            "url": "https://inc42.com/feed/",
            "category": "Indian Startups",
            "color": "coral",
        },
    ],
}


def _parse_feed(feed_info: dict, max_items: int = 5) -> list:
    """Parse a single RSS feed and return normalized article list."""
    cache_key = f"rss_{hash(feed_info['url'])}"
    cached = cache.get(cache_key)
    if cached:
        return cached

    try:
        # feedparser is safer than requests for RSS
        feed = feedparser.parse(feed_info['url'])
        items = []

        for entry in feed.entries[:max_items]:
            # Parse date
            published = ''
            if hasattr(entry, 'published_parsed') and entry.published_parsed:
                try:
                    dt = datetime(*entry.published_parsed[:6], tzinfo=timezone.utc)
                    now = datetime.now(timezone.utc)
                    diff = now - dt
                    if diff.days == 0:
                        hours = diff.seconds // 3600
                        published = f"{hours}h ago" if hours > 0 else "Just now"
                    elif diff.days == 1:
                        published = "Yesterday"
                    elif diff.days < 7:
                        published = f"{diff.days}d ago"
                    else:
                        published = dt.strftime("%d %b")
                except Exception:
                    published = ''

            # Clean summary
            summary = getattr(entry, 'summary', '') or ''
            # Strip HTML tags roughly
            import re
            summary = re.sub(r'<[^>]+>', '', summary)[:200].strip()
            if summary and not summary.endswith('...'):
                summary = summary[:180] + '…'

            items.append({
                'title':     getattr(entry, 'title', 'No title')[:100],
                'url':       getattr(entry, 'link', '#'),
                'summary':   summary,
                'published': published,
                'source':    feed_info['name'],
                'category':  feed_info['category'],
                'color':     feed_info['color'],
            })

        cache.set(cache_key, items, CACHE_TTL)
        return items

    except Exception as e:
        logger.warning("RSS parse failed for %s: %s", feed_info['name'], e)
        return []


def _get_all_news() -> dict:
    """Fetch all news feeds and organize by category."""
    cache_key = 'all_news_feeds'
    cached = cache.get(cache_key)
    if cached:
        return cached

    result = {'job_market': [], 'education': [], 'startups': [], 'all': []}

    for category, feeds in RSS_FEEDS.items():
        for feed_info in feeds:
            items = _parse_feed(feed_info, max_items=4)
            result[category].extend(items)
            result['all'].extend(items)

    # Sort each category by recency (items with 'h ago' first, then 'd ago')
    def sort_key(item):
        p = item.get('published', '')
        if 'h ago' in p or 'Just now' in p:
            return 0
        elif 'Yesterday' in p:
            return 1
        elif 'd ago' in p:
            return 2
        return 3

    for key in result:
        result[key].sort(key=sort_key)

    # Deduplicate by title similarity
    seen = set()
    for key in result:
        unique = []
        for item in result[key]:
            title_key = item['title'][:40].lower()
            if title_key not in seen:
                seen.add(title_key)
                unique.append(item)
        result[key] = unique

    cache.set(cache_key, result, CACHE_TTL)
    return result


@login_required
def news_page(request):
    """Render the news page with pre-loaded news."""
    news = _get_all_news()
    context = {
        'job_news':       news['job_market'][:12],
        'education_news': news['education'][:12],
        'startup_news':   news['startups'][:8],
        'total_articles': len(news['all']),
    }
    return render(request, 'analytics/news.html', context)


@login_required
@require_GET
def news_api(request):
    """JSON API endpoint for live news refresh."""
    category = request.GET.get('category', 'all')
    news = _get_all_news()
    items = news.get(category, news['all'])
    return JsonResponse({'articles': items[:20], 'count': len(items)})