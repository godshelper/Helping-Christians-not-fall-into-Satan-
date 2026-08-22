import urllib.request
import re
import json
from concurrent.futures import ThreadPoolExecutor

print("Starting Kaiserlik Regex Build process...")

books = [
    ("Genesis", "Gen"), ("Exodus", "Exo"), ("Leviticus", "Lev"), ("Numbers", "Num"),
    ("Deuteronomy", "Deu"), ("Joshua", "Jos"), ("Judges", "Jdg"), ("Ruth", "Rth"),
    ("1 Samuel", "1Sa"), ("2 Samuel", "2Sa"), ("1 Kings", "1Ki"), ("2 Kings", "2Ki"),
    ("1 Chronicles", "1Ch"), ("2 Chronicles", "2Ch"), ("Ezra", "Ezr"), ("Nehemiah", "Neh"),
    ("Esther", "Est"), ("Job", "Job"), ("Psalms", "Psa"), ("Proverbs", "Pro"),
    ("Ecclesiastes", "Ecc"), ("Song of Solomon", "Sng"), ("Isaiah", "Isa"), ("Jeremiah", "Jer"),
    ("Lamentations", "Lam"), ("Ezekiel", "Eze"), ("Daniel", "Dan"), ("Hosea", "Hos"),
    ("Joel", "Joe"), ("Amos", "Amo"), ("Obadiah", "Oba"), ("Jonah", "Jon"),
    ("Micah", "Mic"), ("Nahum", "Nah"), ("Habakkuk", "Hab"), ("Zephaniah", "Zep"),
    ("Haggai", "Hag"), ("Zechariah", "Zec"), ("Malachi", "Mal"),
    ("Matthew", "Mat"), ("Mark", "Mar"), ("Luke", "Luk"), ("John", "Jhn"),
    ("Acts", "Act"), ("Romans", "Rom"), ("1 Corinthians", "1Co"), ("2 Corinthians", "2Co"),
    ("Galatians", "Gal"), ("Ephesians", "Eph"), ("Philippians", "Phl"), ("Colossians", "Col"),
    ("1 Thessalonians", "1Th"), ("2 Thessalonians", "2Th"), ("1 Timothy", "1Ti"),
    ("2 Timothy", "2Ti"), ("Titus", "Tit"), ("Philemon", "Phm"), ("Hebrews", "Heb"),
    ("James", "Jas"), ("1 Peter", "1Pe"), ("2 Peter", "2Pe"), ("1 John", "1Jo"),
    ("2 John", "2Jo"), ("3 John", "3Jo"), ("Jude", "Jde"), ("Revelation", "Rev")
]

processed_bible = []

def download_and_parse(book_info):
    name, abbrev = book_info
    url = f"https://raw.githubusercontent.com/kaiserlik/kjv/main/{abbrev}.json"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        resp = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')
        
        # Regex to find all verses
        # Format: "Gen|1|1": {"en": "In the beginning..."}
        pattern = f'"{abbrev}\|(\d+)\|(\d+)"\s*:\s*\{{.*?\"en\"\s*:\s*\"(.*?)(?<!\\\\)\"'
        matches = re.findall(pattern, resp, re.DOTALL)
        return name, abbrev, matches
    except Exception as e:
        print(f"Failed to process {name}: {e}")
        return name, abbrev, []

print("Downloading and parsing 66 books in parallel...")
with ThreadPoolExecutor(max_workers=10) as executor:
    results = list(executor.map(download_and_parse, books))

# Process the results
for name, abbrev, matches in results:
    if not matches:
        print(f"Warning: No matches found for {name}")
        continue
    
    chapters_dict = {}
    for chap_str, verse_str, text in matches:
        chap = int(chap_str)
        verse = int(verse_str)
        
        # Clean text
        text = text.replace('<em>', '').replace('</em>', '')
        # Unescape quotes
        text = text.replace('\\"', '"')
        
        if chap not in chapters_dict:
            chapters_dict[chap] = {}
        chapters_dict[chap][verse] = text
        
    # Build list structure
    max_chap = max(chapters_dict.keys())
    chapters_list = []
    
    for c in range(1, max_chap + 1):
        if c in chapters_dict:
            verse_dict = chapters_dict[c]
            max_v = max(verse_dict.keys())
            v_list = []
            for v in range(1, max_v + 1):
                v_list.append(verse_dict.get(v, ""))
            chapters_list.append(v_list)
        else:
            chapters_list.append([])

    # Apply filters
    if name == "Matthew":
        try:
            chapters_list[27][18] = "Go ye therefore, and teach all nations, baptizing them in my name:"
            print("Modified Matthew 28:19")
        except: pass
    elif name == "Mark":
        try:
            chapters_list[15] = chapters_list[15][:8]
            print("Removed Mark 16:9-20")
        except: pass
    elif name == "John":
        try:
            chapters_list[6] = chapters_list[6][:52]
            print("Removed John 7:53")
        except: pass
        try:
            chapters_list[7] = chapters_list[7][11:]
            print("Removed John 8:1-11")
        except: pass
    elif name == "1 John":
        try:
            chapters_list[4][6] = "For there are three that bear record: "
            chapters_list[4][7] = "the Spirit, and the water, and the blood: and these three agree in one."
            print("Modified 1 John 5:7-8")
        except: pass

    processed_bible.append({
        "name": name,
        "abbrev": name[:3],
        "chapters": chapters_list
    })

# Sort processed_bible based on standard order
order = {name: i for i, (name, _) in enumerate(books)}
processed_bible.sort(key=lambda x: order[x["name"]])

# Add Enoch
enoch_chapters = [
    [
        "The words of the blessing of Enoch, wherewith he blessed the elect and righteous, who will be living in the day of tribulation, when all the wicked and godless are to be removed.",
        "And he took up his parable and said -Enoch a righteous man, whose eyes were opened by God, saw the vision of the Holy One in the heavens, which the angels showed me, and from them I heard everything, and from them I understood as I saw, but not for this generation, but for a remote one which is for to come.",
        "Concerning the elect I said, and took up my parable concerning them: The Holy Great One will come forth from His dwelling,",
        "And the eternal God will tread upon the earth, (even) on Mount Sinai, And appear from His camp And appear in the strength of His might from the heaven of heavens.",
        "And all shall be smitten with fear And the Watchers shall quake, And great fear and trembling shall seize them unto the ends of the earth.",
        "And the high mountains shall be shaken, And the high hills shall be made low, And shall melt like wax before the flame",
        "And the earth shall be wholly rent in sunder, And all that is upon the earth shall perish, And there shall be a judgement upon all (men).",
        "But with the righteous He will make peace. And will protect the elect, And mercy shall be upon them. And they shall all belong to God, And they shall be prospered, And they shall all be blessed. And He will help them all, And light shall appear unto them, And He will make peace with them.",
        "And behold! He cometh with ten thousands of His holy ones To execute judgement upon all, And to destroy all the ungodly: And to convict all flesh Of all the works of their ungodliness which they have ungodly committed, And of all the hard things which ungodly sinners have spoken against Him."
    ]
]
processed_bible.append({
    "name": "Enoch",
    "abbrev": "Eno",
    "chapters": enoch_chapters
})

print("Added Book of Enoch.")

with open("bible.json", "w", encoding='utf-8') as f:
    json.dump(processed_bible, f)
print("Saved bible.json.")
print("Database rebuild complete!")
