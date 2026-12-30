"""Make every external link open in a new tab.

External = an absolute http(s) URL on another host. Adds target="_blank" and
rel="noopener noreferrer" (merging with any rel already there). Internal links,
anchors and the site's own domain are left alone. Idempotent.
"""
import re, sys, pathlib

SITE = "homeschoolhubweekly.com"
A = re.compile(r"<a\b([^>]*)>", re.I)

def fix_tag(m):
    attrs = m.group(1)
    href = re.search(r'href="([^"]+)"', attrs)
    if not href:
        return m.group(0)
    url = href.group(1)
    if not re.match(r"https?://", url) or re.match(rf"https?://(www\.)?{re.escape(SITE)}(/|$)", url):
        return m.group(0)
    if not re.search(r'\btarget=', attrs):
        attrs += ' target="_blank"'
    rel = re.search(r'rel="([^"]*)"', attrs)
    want = {"noopener", "noreferrer"}
    if rel:
        have = set(rel.group(1).split())
        attrs = attrs.replace(rel.group(0), 'rel="%s"' % " ".join(sorted(have | want)))
    else:
        attrs += ' rel="noopener noreferrer"'
    return "<a%s>" % attrs

def fix(text):
    return A.sub(fix_tag, text)

if __name__ == "__main__":
    for p in sys.argv[1:]:
        f = pathlib.Path(p); t = f.read_text(); n = fix(t)
        if n != t:
            f.write_text(n); print("updated", p)
