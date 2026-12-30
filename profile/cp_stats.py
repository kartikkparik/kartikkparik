"""Live solved-count fetchers for the competitive programming card."""
import json
import re
import urllib.request


def _http_get(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (profile-render)"})
    return urllib.request.urlopen(req, timeout=timeout).read()


def _scrape(pats, text):
    for p in pats:
        m = re.search(p, text)
        if m:
            return int(m.group(1).replace(",", ""))
    return 0


def fetch_leetcode():
    q = ('query{matchedUser(username:"kartikkparik"){submitStatsGlobal{acSubmissionNum{'
         'difficulty count submissions}}}}')
    payload = json.dumps({"query": q}).encode()
    req = urllib.request.Request("https://leetcode.com/graphql", data=payload,
                                 headers={"Content-Type": "application/json", "User-Agent": "profile-render"},
                                 method="POST")
    d = json.load(urllib.request.urlopen(req, timeout=20))
    rows = d["data"]["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]
    return {"solved": sum(int(r["count"]) for r in rows if r["difficulty"] == "All"),
            "rating": None}


def fetch_codechef():
    html = _http_get("https://www.codechef.com/users/kartikpareekai", 25).decode("utf-8", "ignore")
    return {"solved": _scrape([r"Total Problems Solved:\s*([\d,]+)"], html),
            "rating": _scrape([r'class="rating-number[^"]*"[^>]*>\s*(\d+)'], html) or None}


def fetch_gfg():
    html = _http_get("https://www.geeksforgeeks.org/profile/kartikpareekai", 25).decode("utf-8", "ignore")
    return {"solved": _scrape([r"total_problems_solved\\*\":(\d+)"], html),
            "rating": None}


def fetch_hackerrank():
    data = json.loads(_http_get("https://www.hackerrank.com/rest/hackers/kartikpare0/badges", 25))
    solved = sum(int(b.get("solved") or 0) for b in data.get("models", []))
    return {"solved": solved, "rating": None}


CP_FETCH = {"leetcode": fetch_leetcode, "codechef": fetch_codechef,
            "geeksforgeeks": fetch_gfg, "hackerrank": fetch_hackerrank}
