import urllib.request, xml.etree.ElementTree as ET, html, datetime
FEEDS={
"AI":[("BBC Technology","https://feeds.bbci.co.uk/news/technology/rss.xml"),("AI news","https://news.google.com/rss/search?q=artificial+intelligence+AI+news+when%3A12h&hl=en-GB&gl=GB&ceid=GB:en")],
"Finance":[("BBC Business","https://feeds.bbci.co.uk/news/business/rss.xml"),("Sky Business","https://feeds.skynews.com/feeds/rss/business.xml")],
"Markets":[("FTSE","https://news.google.com/rss/search?q=FTSE+100+UK+markets+when%3A12h&hl=en-GB&gl=GB&ceid=GB:en"),("S&P 500","https://news.google.com/rss/search?q=S%26P+500+stock+market+when%3A12h&hl=en-GB&gl=GB&ceid=GB:en"),("Crypto","https://news.google.com/rss/search?q=Bitcoin+crypto+market+when%3A12h&hl=en-GB&gl=GB&ceid=GB:en")],
"Politics":[("BBC Politics","https://feeds.bbci.co.uk/news/politics/rss.xml"),("Sky Politics","https://feeds.skynews.com/feeds/rss/politics.xml")],
"UK Laws":[("New UK laws","https://news.google.com/rss/search?q=new+UK+law+comes+into+force+when%3A7d&hl=en-GB&gl=GB&ceid=GB:en"),("Law changes","https://news.google.com/rss/search?q=UK+law+change+households+workers+renters+when%3A7d&hl=en-GB&gl=GB&ceid=GB:en")],
}
def items(url,n=5):
    try:
        data=urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"}),timeout=15).read()
        root=ET.fromstring(data); out=[]
        for it in root.findall(".//item")[:n]:
            t=it.findtext("title","").strip(); l=it.findtext("link","").strip()
            if t and l: out.append((t,l))
        return out
    except Exception as e:
        return [(f"Feed unavailable: {e}","#")]
now=datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y %H:%M UTC")
parts=[f"""<!doctype html><html><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Kwame News</title><style>body{{font-family:Arial,sans-serif;background:#eee;margin:0}}header{{background:#000;color:#fff;padding:18px;border-bottom:5px solid #d0021b}}header b{{color:#d0021b}}main{{max-width:1100px;margin:auto;background:#fff;padding:20px}}h2{{border-left:6px solid #d0021b;padding-left:10px}}li{{margin:10px 0}}a{{color:#111;text-decoration:none;font-weight:600}}a:hover{{color:#d0021b}}.src{{color:#666;font-size:13px}}</style></head><body><header><h1><b>●</b> KWAME NEWS</h1><p>AI, finance and markets. Updated {now}</p></header><main>"""]
for sec,feeds in FEEDS.items():
    parts.append(f"<section><h2>{sec}</h2><ul>")
    seen=set()
    for name,url in feeds:
        for t,l in items(url,5):
            if t in seen: continue
            seen.add(t); parts.append(f"<li><a href='{html.escape(l)}' target=_blank>{html.escape(t)}</a> <span class=src>{name}</span></li>")
    parts.append("</ul></section>")
parts.append("</main></body></html>")
open("docs/index.html","w").write("\n".join(parts))
print("done")
