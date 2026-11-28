#!/usr/bin/env python3
"""يبني sitemap.xml تلقائيًا من صفحات الموقع، مع تاريخ آخر تعديل لكل صفحة من git."""
import glob, os, subprocess, datetime

BASE = "https://weadalamari.github.io/ships-guid/"

def lastmod(path):
    try:
        d = subprocess.check_output(["git", "log", "-1", "--format=%cs", "--", path], text=True).strip()
        if d:
            return d
    except Exception:
        pass
    return datetime.date.today().isoformat()

def priority(name):
    if name == "index.html":
        return "1.0"
    if name == "blog.html":
        return "0.9"
    if name.startswith("post"):
        return "0.8"
    return "0.7"

def sort_key(name):
    order = ["index.html", "blog.html"]
    if name in order:
        return (0, order.index(name), 0)
    if name.startswith("post") and name[4:-5].isdigit():
        return (1, 0, int(name[4:-5]))
    return (2, 0, name)

pages = [p for p in glob.glob("*.html") if not p.startswith("google")]
pages.sort(key=sort_key)

lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in pages:
    loc = BASE if p == "index.html" else BASE + p
    lines += ["  <url>",
              f"    <loc>{loc}</loc>",
              f"    <lastmod>{lastmod(p)}</lastmod>",
              f"    <priority>{priority(p)}</priority>",
              "  </url>"]
lines.append("</urlset>")

with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print(f"sitemap.xml: {len(pages)} pages")
