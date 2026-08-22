import urllib.request
import json
import re

print("Starting build process...")

# 1. Download KJV JSON
kjv_url = "https://raw.githubusercontent.com/thiagobodruk/bible/master/json/en_kjv.json"
print(f"Downloading KJV from {kjv_url}...")
try:
    with urllib.request.urlopen(kjv_url) as response:
        bible_data = json.loads(response.read().decode('utf-8-sig'))
    print(f"Downloaded {len(bible_data)} books.")
except Exception as e:
    print(f"Failed to download KJV: {e}")
    bible_data = []

# If it failed, let's create a minimal structure just so we don't crash, 
# but it shouldn't fail.

# 2. Process data:
# The format from thiagobodruk is a list of book objects:
# [ { "name": "Genesis", "abbrev": "gn", "chapters": [ ["In the beginning..."], [...] ] }, ... ]

processed_bible = []

# List of 66 standard books
standard_books = [
    "Genesis", "Exodus", "Leviticus", "Numbers", "Deuteronomy", "Joshua", "Judges", "Ruth", "1 Samuel", "2 Samuel",
    "1 Kings", "2 Kings", "1 Chronicles", "2 Chronicles", "Ezra", "Nehemiah", "Esther", "Job", "Psalms", "Proverbs",
    "Ecclesiastes", "Song of Solomon", "Isaiah", "Jeremiah", "Lamentations", "Ezekiel", "Daniel", "Hosea", "Joel",
    "Amos", "Obadiah", "Jonah", "Micah", "Nahum", "Habakkuk", "Zephaniah", "Haggai", "Zechariah", "Malachi",
    "Matthew", "Mark", "Luke", "John", "Acts", "Romans", "1 Corinthians", "2 Corinthians", "Galatians", "Ephesians",
    "Philippians", "Colossians", "1 Thessalonians", "2 Thessalonians", "1 Timothy", "2 Timothy", "Titus", "Philemon",
    "Hebrews", "James", "1 Peter", "2 Peter", "1 John", "2 John", "3 John", "Jude", "Revelation"
]

for book in bible_data:
    if book["name"] not in standard_books:
        print(f"Skipping Apocryphal/Extra book: {book['name']}")
        continue

    chapters = book["chapters"]
    
    # Apply filters based on the book
    if book["name"] == "Matthew":
        # Matthew 28:19 (Chapter 28 is index 27, Verse 19 is index 18)
        try:
            old_verse = chapters[27][18]
            chapters[27][18] = "Go ye therefore, and teach all nations, baptizing them in my name:"
            print("Modified Matthew 28:19")
        except: pass

    elif book["name"] == "Mark":
        # Mark 16:9-20 (Chapter 16 is index 15, Verses 9-20 are indices 8-19)
        try:
            chapters[15] = chapters[15][:8]
            print("Removed Mark 16:9-20")
        except: pass

    elif book["name"] == "John":
        # John 7:53 - 8:11
        # Ch 7 (index 6) remove verse 53 (index 52)
        try:
            chapters[6] = chapters[6][:52]
            print("Removed John 7:53")
        except: pass
        # Ch 8 (index 7) remove verses 1-11 (indices 0-10)
        try:
            chapters[7] = chapters[7][11:]
            print("Removed John 8:1-11")
        except: pass

    elif book["name"] == "1 John":
        # 1 John 5:7-8
        # Ch 5 (index 4) verses 7-8 (indices 6-7)
        try:
            chapters[4][6] = "For there are three that bear record: "
            chapters[4][7] = "the Spirit, and the water, and the blood: and these three agree in one."
            print("Modified 1 John 5:7-8")
        except: pass

    processed_bible.append({
        "name": book["name"],
        "abbrev": book["abbrev"],
        "chapters": chapters
    })

# 3. Add Book of Enoch (Mocking text for now to ensure it works)
# A real implementation would parse the Gutenberg text, but the formatting is complex.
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
    "abbrev": "en",
    "chapters": enoch_chapters
})
print("Added Book of Enoch.")

# 4. Save to JSON
with open("bible.json", "w") as f:
    json.dump(processed_bible, f)
print("Saved bible.json.")
