import json
import os

print("Starting Local Strongs build process...")

books = [
    ("Genesis", "genesis.json"), ("Exodus", "exodus.json"), ("Leviticus", "leviticus.json"), ("Numbers", "numbers.json"),
    ("Deuteronomy", "deuteronomy.json"), ("Joshua", "joshua.json"), ("Judges", "judges.json"), ("Ruth", "ruth.json"),
    ("1 Samuel", "i_samuel.json"), ("2 Samuel", "ii_samuel.json"), ("1 Kings", "i_kings.json"), ("2 Kings", "ii_kings.json"),
    ("1 Chronicles", "i_chronicles.json"), ("2 Chronicles", "ii_chronicles.json"), ("Ezra", "ezra.json"), ("Nehemiah", "nehemiah.json"),
    ("Esther", "esther.json"), ("Job", "job.json"), ("Psalms", "psalms.json"), ("Proverbs", "proverbs.json"),
    ("Ecclesiastes", "ecclesiastes.json"), ("Song of Solomon", "song_of_solomon.json"), ("Isaiah", "isaiah.json"), ("Jeremiah", "jeremiah.json"),
    ("Lamentations", "lamentations.json"), ("Ezekiel", "ezekiel.json"), ("Daniel", "daniel.json"), ("Hosea", "hosea.json"),
    ("Joel", "joel.json"), ("Amos", "amos.json"), ("Obadiah", "obadiah.json"), ("Jonah", "jonah.json"),
    ("Micah", "micah.json"), ("Nahum", "nahum.json"), ("Habakkuk", "habakkuk.json"), ("Zephaniah", "zephaniah.json"),
    ("Haggai", "haggai.json"), ("Zechariah", "zechariah.json"), ("Malachi", "malachi.json"),
    ("Matthew", "matthew.json"), ("Mark", "mark.json"), ("Luke", "luke.json"), ("John", "john.json"),
    ("Acts", "acts.json"), ("Romans", "romans.json"), ("1 Corinthians", "i_corinthians.json"), ("2 Corinthians", "ii_corinthians.json"),
    ("Galatians", "galatians.json"), ("Ephesians", "ephesians.json"), ("Philippians", "philippians.json"), ("Colossians", "colossians.json"),
    ("1 Thessalonians", "i_thessalonians.json"), ("2 Thessalonians", "ii_thessalonians.json"), ("1 Timothy", "i_timothy.json"),
    ("2 Timothy", "ii_timothy.json"), ("Titus", "titus.json"), ("Philemon", "philemon.json"), ("Hebrews", "hebrews.json"),
    ("James", "james.json"), ("1 Peter", "i_peter.json"), ("2 Peter", "ii_peter.json"), ("1 John", "i_john.json"),
    ("2 John", "ii_john.json"), ("3 John", "iii_john.json"), ("Jude", "jude.json"), ("Revelation", "revelation.json")
]

processed_bible = []

for name, filename in books:
    if not os.path.exists(filename):
        print(f"Missing {filename}")
        continue
    
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    # data is a list of verses: {"id": "01001001", "verse": [{"text": "In the beginning", "number": "h7225", "word": "..."}, ...]}
    # Group by chapters
    chapters_dict = {}
    
    for v_data in data:
        vid = v_data['id'] # e.g. "01001001" -> Book 01, Chap 001, Verse 001
        chap = int(vid[2:5])
        verse = int(vid[5:8])
        
        # Build verse string
        v_str = ""
        for token in v_data['verse']:
            if 'text' in token and token['text']:
                if 'number' in token and token['number']:
                    # Remove 'h' or 'g' prefix if needed, or keep it
                    v_str += f"{token['text']}[{token['number']}] "
                else:
                    v_str += f"{token['text']} "
        
        if chap not in chapters_dict:
            chapters_dict[chap] = []
        chapters_dict[chap].append(v_str.strip())
        
    # Convert dict to list
    max_chap = max(chapters_dict.keys())
    chapters_list = []
    for c in range(1, max_chap + 1):
        if c in chapters_dict:
            chapters_list.append(chapters_dict[c])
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
        "abbrev": name[:3], # simple abbrev
        "chapters": chapters_list
    })

# Add Enoch (no strongs tags)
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

# Process Lexicons
strongs_dict = {}

try:
    with open('hebrew.json', 'r', encoding='utf-8') as f:
        heb = json.load(f)
        for entry in heb:
            s = entry.get('strongs', '').lower()
            if not s: continue
            strongs_dict[s] = {
                "word": entry.get('word', ''),
                "def": entry.get('data', {}).get('def', {}).get('short', '') or entry.get('data', {}).get('def', {}).get('long', [''])[0]
            }
except Exception as e:
    print("Error with hebrew:", e)

try:
    with open('greek.json', 'r', encoding='utf-8') as f:
        grk = json.load(f)
        for entry in grk:
            s = entry.get('strongs', '').lower()
            if not s: continue
            strongs_dict[s] = {
                "word": entry.get('word', ''),
                "def": entry.get('data', {}).get('def', {}).get('short', '') or entry.get('data', {}).get('def', {}).get('long', [''])[0]
            }
except Exception as e:
    print("Error with greek:", e)

with open("strongs_dictionary.json", "w", encoding='utf-8') as f:
    json.dump(strongs_dict, f)
print("Saved strongs_dictionary.json with", len(strongs_dict), "entries.")
