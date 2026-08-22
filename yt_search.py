import urllib.request, re
url = 'https://www.youtube.com/results?search_query=Suzanne+Haik-Vantoura+Music+of+the+Bible'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    resp = urllib.request.urlopen(req).read().decode('utf-8')
    matches = re.findall(r'"videoId":"(.*?)"', resp)
    print(matches[:5])
except Exception as e:
    print(e)
