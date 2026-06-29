"""
Reddit comment collector for TakeMeter dataset.
Uses Arctic Shift (public Reddit archive API) — no credentials needed.

Usage:
  pip install requests
  python collect_data.py
"""

import csv
import time
import requests

# ── CONFIG ────────────────────────────────────────────────────────────────────
SUBREDDITS        = ["singularity"]
NUM_POSTS         = 100             # top-scoring posts to pull per subreddit
COMMENTS_PER_POST = 8               # top-level comments to keep per post
MIN_WORDS         = 15              # drop comments shorter than this
OUTPUT_CSV        = "data_raw.csv"
# ─────────────────────────────────────────────────────────────────────────────

BASE    = "https://arctic-shift.photon-reddit.com/api"
HEADERS = {"User-Agent": "takemeter-collector/0.1"}


def get(endpoint, params):
    resp = requests.get(f"{BASE}/{endpoint}", headers=HEADERS, params=params, timeout=15)
    resp.raise_for_status()
    time.sleep(0.5)
    return resp.json().get("data") or []


def word_count(text):
    return len(text.split())


def is_valid(body):
    return body not in ("[deleted]", "[removed]", "") and word_count(body) >= MIN_WORDS


def get_top_posts(subreddit):
    batch = get("posts/search", {"subreddit": subreddit, "limit": 100})
    return sorted(batch, key=lambda p: p["score"], reverse=True)[:NUM_POSTS]


def get_top_comments(post_id):
    try:
        data = get("comments/search", {"link_id": post_id, "limit": 100})
    except requests.HTTPError:
        return []
    top_level = [c for c in data if c["parent_id"] == f"t3_{post_id}"]
    top_level.sort(key=lambda c: c["score"], reverse=True)
    return [c for c in top_level if is_valid(c["body"])][:COMMENTS_PER_POST]


def collect():
    rows = []

    for subreddit in SUBREDDITS:
        print(f"\nFetching top posts from r/{subreddit}...")
        posts = get_top_posts(subreddit)
        print(f"Got {len(posts)} posts. Fetching comments...")

        for post in posts:
            post_id  = post["id"]
            comments = get_top_comments(post_id)

            for c in comments:
                rows.append({
                    "subreddit":    subreddit,
                    "post_id":      post_id,
                    "post_title":   post["title"],
                    "post_url":     f"https://reddit.com/r/{subreddit}/comments/{post_id}/",
                    "comment_id":   c["id"],
                    "comment_text": c["body"].replace("\n", " ").strip(),
                    "word_count":   word_count(c["body"]),
                    "label":        "",
                })

            print(f"  [{len(rows):>3} total]  score={post['score']:<5}  {post['title'][:65]}")

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nDone. {len(rows)} comments saved to {OUTPUT_CSV}")


if __name__ == "__main__":
    collect()
