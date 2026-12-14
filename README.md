PySeek 🔍A fast, zero-dependency local Command-Line Interface (CLI) search engine built strictly with Python 3 built-in libraries, Sets, and Dictionaries—no classes, no external packages, and no databases.✨ FeaturesO(1) Inverted Index: Maps normalized vocabulary terms to Python set collections of document IDs for instant lookup.Boolean Query Algebra: Supports AND, OR, and NOT operators using native Python set operations (&=, |=, -=).TF-IDF Relevance Ranking: Scores and sorts matching documents using Term Frequency–Inverse Document Frequency (math.log).Highlighted Context Snippets: Automatically extracts the highest-matching line from each document and highlights search terms in the terminal.JSON Disk Caching: Serializes Python sets into sorted lists in index_cache.json for near-instant startup on subsequent runs.Zero Merge-Conflict Architecture: Modularized into 8 single-responsibility functional files with strict dict and set input/output contracts.📁 Project Structure & Team Rosterpyseek/
├── index_engine.py        # Core inverted index builder & boolean set engine
├── loader.py              # Recursive .txt / .md file scanner & deduplicator
├── tokenizer.py           # Case folding, regex tokenization & stopword filter
├── query_parser.py        # Boolean AND / OR / NOT query bucketer
├── ranker.py              # TF-IDF relevance scorer
├── snippet_extractor.py   # Best-line context window & ANSI highlighter
├── storage.py             # Set ↔ JSON disk persistence
├── cli.py                 # Interactive terminal REPL & latency profiler
└── sample_docs/           # Local corpus directory
OrderTeam MemberModuleCore Data Structures1 (Lead)Mohammed Aliindex_engine.pydict[str, set[str]], nested term-frequency dict2Sadeq Alaaloader.pydict[str, str], deduplication set[str]3Anas Sarmadtokenizer.pyFrozen STOPWORDS set[str], token list[str]4Hassan Aliquery_parser.pydict[str, set[str]] (include, optional, exclude)5Karrar Haiderranker.pyCandidate set[str], score dict[str, float]6Hasan Salahsnippet_extractor.pyActive query term set[str]7Abdulrahman Ahmedstorage.pyset ↔ sorted list JSON serialization8Ali Ridacli.pyEnd-to-end REPL pipeline orchestration🚀 Getting StartedPrerequisitesPython 3.8+ (Standard Library only—no pip install required)Quick Setup & RunCreate a sample corpus folder (or point to any folder with .txt / .md files):mkdir -p sample_docs

cat << 'EOF' > sample_docs/architecture.md
# PySeek Architecture
An inverted index maps every normalized word to a Python set of document IDs.
Set intersection powers fast boolean search without external databases like SQLite.
EOF

cat << 'EOF' > sample_docs/python_notes.txt
Python dictionaries provide O(1) average lookup time for vocabulary terms.
Combining TF-IDF ranking with set operations makes local CLI search instantaneous.
EOF
Launch PySeek:python3 cli.py ./sample_docs
💻 CLI Commands & Query SyntaxOnce inside the pyseek> interactive prompt, you can run boolean searches or built-in meta-commands:Command / QueryDescriptionpython indexImplicit AND search for documents containing both wordspython AND index NOT sqliteMust include python and index, excluding any doc with sqlitearchitecture OR dictionariesMatches documents containing either term:statsDisplays total indexed documents and unique vocabulary size:reindexRe-scans the target directory and refreshes index_cache.json:exitExits the CLI sessionExample Session$ python3 cli.py ./sample_docs
Indexed 2 documents in 1.14 ms

pyseek> python AND index NOT sqlite
1. architecture.md (score: 2.0) -> An inverted [index] maps every normalized word to a [Python] set of document IDs.
Found 1 matching docs in 0.28 ms

pyseek> :stats
Docs: 2 | Unique terms: 28

pyseek> :exit
🛠️ Design ConstraintsStrictly Procedural / Functional: Built using plain Python functions without custom classes or OOP boilerplate.Built-In Collections Only: Relies exclusively on native Python dict and set primitives alongside standard library modules (os, re, math, json, sys, time).
