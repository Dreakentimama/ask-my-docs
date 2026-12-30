# Ask My Docs

**Search your own files and see exactly where each answer came from.**

It returns your own lines with file name and line number, and says so when nothing matches. No AI, so nothing is invented.

![Ask My Docs screenshot](screenshot.png)

Each card is a passage with its file and line. The sample files are made up.

## How it works

```
your .md files  ->  lines  ->  score against question  ->  best passages with source
```

## Run it

You need Python 3 and Git.

```bash
git clone https://github.com/Dreakentimama/ask-my-docs.git
cd ask-my-docs
pip install -r requirements.txt
streamlit run app.py
```

Your browser opens at http://localhost:8501. No API key is needed.

## Try this

1. Ask `When does the office open?`
2. Point the sidebar at your own folder of `.md` files.
3. Break it: ask about `holiday`. The leave policy is missed.

## What is in the folder

| File | What it does |
|---|---|
| `search.py` | Loading and ranking |
| `app.py` | The web page |
| `fixtures/docs/` | Sample files |

## Data format

Passage: `{"file", "line", "text"}`. A result adds `score`.

## Run the tests

```bash
python -m unittest discover -s tests -t .
```

## Limits / What this does NOT stop

- Matches exact words only, not synonyms or meaning.
- Returns passages, not a written answer.
- One shared word can produce a weak match.
- It trusts your files, even if they are wrong.
