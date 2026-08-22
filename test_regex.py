import urllib.request
import re
import json

url = 'https://raw.githubusercontent.com/kaiserlik/kjv/main/Gen.json'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
resp = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')

# Match the pattern: "Gen|1|1": {"en": "In the beginning..."
# Since there may be other languages like "bg", "ch", we use a non-greedy match to find "en"
# Sometimes it looks like: "Gen|1|1": {"bg": "...", "ch": "...", "en": "..."}
# Regex: "Gen\|(\d+)\|(\d+)"\s*:\s*\{.*?\"en\"\s*:\s*\"(.*?)(?<!\\)\"
matches = re.findall(r'"Gen\|(\d+)\|(\d+)"\s*:\s*\{.*?\"en\"\s*:\s*\"(.*?)(?<!\\)\"', resp, re.DOTALL)
print(f'Found {len(matches)} verses in Genesis.')
if matches:
    print('Genesis 1:1 ->', matches[0][2])
    print('Genesis 50:26 ->', matches[-1][2])

