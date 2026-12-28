"""Query OEIS by terms or words; print top hits (A-number, name). Usage: python oeis_lookup.py "q1" "q2" ..."""
import sys, json, urllib.request, urllib.parse
for q in sys.argv[1:]:
    url = 'https://oeis.org/search?' + urllib.parse.urlencode({'q': q, 'fmt': 'json'})
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'curl/8.5.0'}), timeout=40))
    except Exception as e:
        print(f'[{q}] ERROR {e}'); continue
    if isinstance(d, dict): d = d.get('results')
    d = d or []
    print(f'[{q}] {len(d)} hits')
    for r in d[:6]: print(f"   A{r['number']:06d} {r['name'][:150]}")
