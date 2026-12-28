"""Query arXiv API; print id + title of hits. Usage: python arxiv_lookup.py 'query1' 'query2' ..."""
import sys, urllib.request, urllib.parse, re, time
for q in sys.argv[1:]:
    url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode({'search_query': q, 'max_results': 25})
    try:
        x = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'curl/8.5.0'}), timeout=60).read().decode()
    except Exception as e:
        print(f'[{q}] ERROR {e}'); continue
    ents = re.findall(r'<entry>.*?<id>(.*?)</id>.*?<title>(.*?)</title>', x, re.S)
    print(f'[{q}] {len(ents)} hits')
    for i, t in ents: print('   ', i.split('/abs/')[-1], ' '.join(t.split())[:140])
    time.sleep(3)
