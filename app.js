let bibleData = [];
let lexiconDict = {};
let lexiconEnabled = false;
let musicEnabled = false;
let currentLoadedBookIndex = -1;
let currentLoadedChapterIndex = -1;
let ytPlayer;

window.onYouTubeIframeAPIReady = function() {
    ytPlayer = new YT.Player('ytplayer', {
        height: '0',
        width: '0',
        videoId: 'Ngb2gA8rX7g',
        playerVars: { 
            'autoplay': 0, 
            'loop': 1, 
            'playlist': 'Ngb2gA8rX7g',
            'start': 671,
            'controls': 0
        }
    });
}

document.addEventListener('DOMContentLoaded', async () => {
    const bookList = document.getElementById('book-list');
    const readerArea = document.getElementById('reader-area');
    const currentReference = document.getElementById('current-reference');
    const menuToggle = document.getElementById('menu-toggle');
    const sidebar = document.querySelector('.sidebar');
    
    const lexiconToggleBtn = document.getElementById('lexicon-toggle');
    const musicToggleBtn = document.getElementById('music-toggle');
    const scanBtn = document.getElementById('scan-btn');
    const footnoteModal = document.getElementById('footnote-modal');
    const errorOverlay = document.getElementById('error-overlay');
    const secretsModal = document.getElementById('secrets-modal');
    const secretsTitle = document.getElementById('secrets-title');
    const secretsContent = document.getElementById('secrets-content');
    const closeSecrets = document.getElementById('close-secrets');
    const ambientAudio = document.getElementById('ambient-audio');
    const closeFootnote = document.getElementById('close-footnote');
    const footnoteWord = document.getElementById('footnote-word');
    const footnoteStrongs = document.getElementById('footnote-strongs');
    const footnoteDef = document.getElementById('footnote-def');

    // Search Elements
    const openSearchBtn = document.getElementById('open-search-btn');
    const closeSearchBtn = document.getElementById('close-search');
    const searchWindow = document.getElementById('search-window');
    const minimizeSearchBtn = document.getElementById('minimize-search');
    const searchMinimizedTab = document.getElementById('search-minimized-tab');
    const searchInput = document.getElementById('search-input');
    const searchResults = document.getElementById('search-results');
    const statTotalVerses = document.getElementById('stat-total-verses');
    const statVersesFound = document.getElementById('stat-verses-found');
    const statWordCount = document.getElementById('stat-word-count');

    // Insight Elements
    const insightModal = document.getElementById('insight-modal');
    const closeInsightBtn = document.getElementById('close-insight');
    const insightContent = document.getElementById('insight-content');
    const insightTitle = document.getElementById('insight-title');

    let totalBibleVersesCount = 0;

    // Lexicon Toggle
    lexiconToggleBtn.addEventListener('click', () => {
        lexiconEnabled = !lexiconEnabled;
        if (lexiconEnabled) {
            lexiconToggleBtn.classList.add('active');
            lexiconToggleBtn.innerText = "Lexicon: ON";
        } else {
            lexiconToggleBtn.classList.remove('active');
            lexiconToggleBtn.innerText = "Lexicon: OFF";
        }
        
        // Re-render current chapter if available
        if (currentLoadedBookIndex !== -1 && currentLoadedChapterIndex !== -1) {
            loadChapter(currentLoadedBookIndex, currentLoadedChapterIndex);
        }
    });

    // Music Toggle
    musicToggleBtn.addEventListener('click', () => {
        musicEnabled = !musicEnabled;
        if (musicEnabled) {
            musicToggleBtn.classList.add('active');
            musicToggleBtn.innerText = "Music: ON";
            if (ytPlayer && typeof ytPlayer.playVideo === 'function') {
                ytPlayer.setVolume(50);
                ytPlayer.playVideo();
            }
        } else {
            musicToggleBtn.classList.remove('active');
            musicToggleBtn.innerText = "Music: OFF";
            if (ytPlayer && typeof ytPlayer.pauseVideo === 'function') {
                ytPlayer.pauseVideo();
            }
        }
    });

    // --- DYNAMIC ALGORITHMIC SCANNER ---
    scanBtn.addEventListener('click', () => {
        if (currentLoadedBookIndex === -1 || currentLoadedChapterIndex === -1) return;
        
        const book = bibleData[currentLoadedBookIndex];
        const chapter = book.chapters[currentLoadedChapterIndex];
        const isNT = currentLoadedBookIndex >= 39 && currentLoadedBookIndex <= 65;
        
        let foundSecret = null;
        let strongsFrequency = {};
        let alephTavVerse = -1;

        // 1. Analyze the chapter data
        chapter.forEach((verse, vIndex) => {
            // Find Aleph-Tav (H853)
            if (verse.includes('[H853]') && alephTavVerse === -1) {
                alephTavVerse = vIndex + 1;
            }

            // Extract all Strongs codes in the verse
            const matches = verse.match(/\[([hg][0-9]+)\]/gi);
            if (matches) {
                matches.forEach(m => {
                    const code = m.replace(/[\[\]]/g, '').toLowerCase();
                    // Ignore common conjunctions/particles to find meaningful words
                    // H853 is Aleph-Tav, H9000+ are usually morphological tags, G3588 is 'the'
                    if (code !== 'h853' && code !== 'g3588') {
                        strongsFrequency[code] = (strongsFrequency[code] || 0) + 1;
                    }
                });
            }
        });

        // 2. Check for Aleph-Tav Signature
        if (alephTavVerse !== -1) {
            foundSecret = {
                title: "The Signature of the Creator",
                content: `<p>A scan of the underlying ancient Hebrew text revealed an invisible signature in verse <strong>${alephTavVerse}</strong>!</p><p>Hidden in the grammar is the untranslated word <strong>Aleph-Tav (את)</strong> (Strong's H853).</p><p>These are the first and last letters of the Hebrew alphabet. It is the signature of the <em>Alpha and Omega</em> hidden silently in the text!</p>`
            };
        } 
        // 3. Check for Heptadic (7-Fold) Mathematical Perfection
        else {
            for (const [code, count] of Object.entries(strongsFrequency)) {
                if (count === 7) {
                    const lexData = lexiconDict[code];
                    if (lexData) {
                        foundSecret = {
                            title: "Heptadic Code Detected",
                            content: `<p>A scan of the underlying ancient text revealed a mathematical pattern of divine perfection!</p><p>The original ${isNT ? 'Greek' : 'Hebrew'} word <strong>${lexData.word}</strong> (meaning: <em>${lexData.def}</em>) was used exactly <strong>7 times</strong> in this chapter.</p><p>In biblical numerology, 7 is the number of divine completion and perfection, deliberately woven into the text by the author.</p>`
                        };
                        break; // Stop at the first 7-fold pattern found
                    }
                }
            }
        }

        // 4. Trigger UI based on results
        if (foundSecret) {
            // Success! Fire the confetti
            if (typeof confetti === 'function') {
                confetti({
                    particleCount: 150,
                    spread: 80,
                    origin: { y: 0.6 },
                    colors: ['#0ff', '#ff00ff', '#7e22ce'],
                    zIndex: 10000
                });
            }
            secretsTitle.innerText = foundSecret.title;
            secretsContent.innerHTML = foundSecret.content;
            secretsModal.classList.add('open');
        } else {
            // Error! No patterns detected
            errorOverlay.classList.add('active');
            setTimeout(() => {
                errorOverlay.classList.remove('active');
            }, 2000);
        }
    });

    closeSecrets.addEventListener('click', () => {
        secretsModal.classList.remove('open');
    });

    closeFootnote.addEventListener('click', () => {
        footnoteModal.classList.remove('open');
    });

    if (closeInsightBtn) {
        closeInsightBtn.addEventListener('click', () => {
            insightModal.classList.remove('open');
        });
    }

    menuToggle.addEventListener('click', () => {
        sidebar.classList.toggle('open');
    });

    // --- GLOBAL SEARCH ENGINE ---
    openSearchBtn.addEventListener('click', () => {
        searchWindow.classList.add('open');
        searchMinimizedTab.classList.remove('visible');
        searchInput.focus();
    });

    closeSearchBtn.addEventListener('click', () => {
        searchWindow.classList.remove('open');
        searchMinimizedTab.classList.remove('visible');
    });

    minimizeSearchBtn.addEventListener('click', () => {
        searchWindow.classList.remove('open');
        searchMinimizedTab.classList.add('visible');
    });

    searchMinimizedTab.addEventListener('click', () => {
        searchWindow.classList.add('open');
        searchMinimizedTab.classList.remove('visible');
    });

    let searchTimeout = null;
    
    searchInput.addEventListener('keyup', (e) => {
        clearTimeout(searchTimeout);
        const query = e.target.value.toLowerCase().trim();
        
        if (query.length < 3) {
            searchResults.innerHTML = '';
            statVersesFound.innerText = '0';
            statWordCount.innerText = '0';
            return;
        }

        // Add a loading indicator
        searchResults.innerHTML = '<div style="padding:1rem; text-align:center; color:#0ff;">Searching scriptures...</div>';

        searchTimeout = setTimeout(() => {
            let versesFound = 0;
            let wordCount = 0;
            let resultsHtml = '';

            // Iterate through entire Bible database
            bibleData.forEach((book, bIndex) => {
                book.chapters.forEach((chapter, cIndex) => {
                    chapter.forEach((verse, vIndex) => {
                        // Strip Strong's tags for clean searching
                        const cleanVerse = verse.replace(/\[[hg][0-9]+\]/gi, '');
                        const cleanVerseLower = cleanVerse.toLowerCase();
                        
                        if (cleanVerseLower.includes(query)) {
                            versesFound++;
                            
                            const matches = cleanVerseLower.split(query).length - 1;
                            wordCount += matches;

                            // Highlight the keyword in the clean text
                            // We must inject the Lexicon tags back into the result so they are clickable!
                            let finalVerseHtml = verse;
                            
                            // 1. Convert Lexicon tags into clickable spans
                            finalVerseHtml = finalVerseHtml.replace(/\[([hg][0-9]+)\]/gi, (match, strongsNum) => {
                                return `<span class="lexicon-code" data-strong="${strongsNum}">\u200B[${strongsNum.toUpperCase()}]</span>`;
                            });

                            // 2. Highlight keyword (careful not to highlight inside HTML tags)
                            // This simple approach replaces text outside of brackets/spans.
                            finalVerseHtml = finalVerseHtml.replace(new RegExp(`(?![^<]+>)(?![^\\[]+\\])(${query})`, 'gi'), '<span class="search-highlight">$1</span>');

                            resultsHtml += `
                                <div class="search-result-item">
                                    <div class="search-result-ref">${book.name} ${cIndex + 1}:${vIndex + 1}</div>
                                    <div class="search-result-text">${finalVerseHtml}</div>
                                    <button class="reveal-btn" data-book="${bIndex}" data-chap="${cIndex}" data-verse="${vIndex}">💡 Reveal Verse Insight</button>
                                </div>
                            `;
                        }
                    });
                });
            });

            if (versesFound === 0) {
                resultsHtml = '<div style="padding:1rem; text-align:center; color:#aaa;">No verses found.</div>';
            }

            searchResults.innerHTML = resultsHtml;
            statVersesFound.innerText = versesFound.toLocaleString();
            statWordCount.innerText = wordCount.toLocaleString();

            // Attach Lexicon click listeners to the newly generated search results!
            attachLexiconListeners(searchResults);
            attachInsightListeners(searchResults);
        }, 400); // 400ms debounce
    });

    try {
        const response = await fetch('bible.json');
        bibleData = await response.json();
        
        try {
            const lexResponse = await fetch('strongs_dictionary.json');
            lexiconDict = await lexResponse.json();
        } catch (lexErr) {
            console.error("Failed to load strongs dictionary", lexErr);
        }
        
        renderBookList();

        // Calculate total verses
        totalBibleVersesCount = 0;
        bibleData.forEach(b => {
            b.chapters.forEach(c => {
                totalBibleVersesCount += c.length;
            });
        });
        statTotalVerses.innerText = totalBibleVersesCount.toLocaleString();

    } catch (err) {
        console.error("Failed to load bible data", err);
        readerArea.innerHTML = `<div class="welcome-message">
            <h2>Error Loading Bible Data</h2>
            <p>Please ensure you are running this over a local server.</p>
        </div>`;
    }

    function renderBookList() {
        bookList.innerHTML = '';
        bibleData.forEach((book, bookIndex) => {
            const bookItem = document.createElement('div');
            bookItem.className = 'book-item';
            
            const bookName = document.createElement('div');
            bookName.className = 'book-name';
            bookName.innerHTML = `<span>${book.name}</span><span>▼</span>`;
            
            const chapterList = document.createElement('div');
            chapterList.className = 'chapter-list';
            
            book.chapters.forEach((_, chapterIndex) => {
                const btn = document.createElement('button');
                btn.className = 'chapter-btn';
                btn.innerText = chapterIndex + 1;
                btn.addEventListener('click', () => {
                    loadChapter(bookIndex, chapterIndex);
                    // Close sidebar on mobile
                    if(window.innerWidth <= 768) {
                        sidebar.classList.remove('open');
                    }
                    
                    // Update active states
                    document.querySelectorAll('.chapter-btn').forEach(b => b.classList.remove('active'));
                    btn.classList.add('active');
                });
                chapterList.appendChild(btn);
            });

            bookName.addEventListener('click', () => {
                const isOpen = chapterList.classList.contains('open');
                document.querySelectorAll('.chapter-list').forEach(list => list.classList.remove('open'));
                document.querySelectorAll('.book-name').forEach(bn => bn.classList.remove('active'));
                
                if (!isOpen) {
                    chapterList.classList.add('open');
                    bookName.classList.add('active');
                }
            });

            bookItem.appendChild(bookName);
            bookItem.appendChild(chapterList);
            bookList.appendChild(bookItem);
        });
    }

    function loadChapter(bookIndex, chapterIndex) {
        currentLoadedBookIndex = bookIndex;
        currentLoadedChapterIndex = chapterIndex;
        const book = bibleData[bookIndex];
        const chapter = book.chapters[chapterIndex];
        const isNT = bookIndex >= 39 && bookIndex <= 65;
        
        currentReference.innerText = `${book.name} ${chapterIndex + 1}`;
        
        let html = `<div class="chapter-content">`;
        
        if (chapter.length === 0) {
            html += `<p>No content available.</p>`;
        } else {
            chapter.forEach((verse, verseIndex) => {
                let parsedVerse = verse;
                if (lexiconEnabled) {
                    // Replace [h123] with a clickable span
                    parsedVerse = parsedVerse.replace(/\[([hg][0-9]+)\]/gi, (match, strongsNum) => {
                        return `<span class="lexicon-code" data-strong="${strongsNum}">\u200B[${strongsNum.toUpperCase()}]</span>`;
                    });
                } else {
                    // Strip out [h123] completely
                    parsedVerse = parsedVerse.replace(/\[[hg][0-9]+\]/gi, '');
                }
                
                html += `
                <div class="verse">
                    <span class="verse-num">${verseIndex + 1}</span>
                    <span class="verse-text">${parsedVerse}</span>
                </div>`;
            });
        }
        
        html += `</div>`;
        readerArea.innerHTML = html;
        readerArea.scrollTop = 0;
        
        // Add listeners to lexicon codes
        if (lexiconEnabled) {
            attachLexiconListeners(readerArea);
        }
    }

    function attachLexiconListeners(container) {
        container.querySelectorAll('.lexicon-code').forEach(codeEl => {
            codeEl.addEventListener('click', (e) => {
                const strongs = e.target.getAttribute('data-strong').toLowerCase();
                const data = lexiconDict[strongs];
                if (data) {
                    footnoteWord.innerText = data.word || strongs.toUpperCase();
                    footnoteStrongs.innerText = strongs.toUpperCase();
                    footnoteDef.innerText = data.def || "Definition not found.";
                    footnoteModal.classList.add('open');
                } else {
                    footnoteWord.innerText = strongs.toUpperCase();
                    footnoteStrongs.innerText = "";
                    footnoteDef.innerText = "Definition not found.";
                    footnoteModal.classList.add('open');
                }
            });
        });
    }

    function attachInsightListeners(container) {
        container.querySelectorAll('.reveal-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const bIndex = parseInt(e.target.getAttribute('data-book'));
                const cIndex = parseInt(e.target.getAttribute('data-chap'));
                const vIndex = parseInt(e.target.getAttribute('data-verse'));
                
                const book = bibleData[bIndex];
                const rawVerse = book.chapters[cIndex][vIndex];
                
                // Extract all strongs tags
                const tagMatches = [...rawVerse.matchAll(/\[([hg][0-9]+)\]/gi)];
                const tags = tagMatches.map(m => m[1].toLowerCase());
                
                if (tags.length === 0) {
                    insightContent.innerHTML = "<p>No ancient root words found for this verse.</p>";
                } else {
                    let html = `<div class="insight-intro">Structural breakdown of ${book.name} ${cIndex + 1}:${vIndex + 1}</div>`;
                    // Unique tags only
                    const uniqueTags = [...new Set(tags)];
                    uniqueTags.forEach(tag => {
                        const data = lexiconDict[tag];
                        if (data) {
                            html += `
                                <div class="insight-word-item">
                                    <h4>${data.word || tag.toUpperCase()} <span>${tag.toUpperCase()}</span></h4>
                                    <p>${data.def || "Definition not found."}</p>
                                </div>
                            `;
                        }
                    });
                    insightContent.innerHTML = html;
                }
                
                insightModal.classList.add('open');
            });
        });
    }
});
