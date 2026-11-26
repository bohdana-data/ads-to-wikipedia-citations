# ads-to-wikipedia-citations

Generate ready-to-paste Wikipedia citations from NASA ADS records.

Given a Bibcode from the NASA Astrophysics Data System (ADS), the script collects the publication details and returns a `<ref>` with a citation template in Wikipedia markup.

## Background
Built for an educational Wikipedia project (CSF) to find scientific sources on NASA ADS that can be cited in Wikipedia articles.

## What it extracts
Title, authors (last and first names), year, journal, volume, pages, language, DOI, arXiv ID and a link to the ADS record.

## How it works
1. Opens the ADS abstract page for the Bibcode (`https://ui.adsabs.harvard.edu/abs/<Bibcode>/abstract`).
2. Reads publication metadata from the page HTML.
3. Assembles `<ref name=":<Bibcode>">{{Cite book|title=...|url=...|last=...}}</ref>`.

## Usage
Requirements: Python 3 (standard library only).

1. Find a publication on [NASA ADS](https://ui.adsabs.harvard.edu/) and copy its Bibcode (for example `2014EPSC....9..560H`).
2. Put the Bibcode in the last lines of `bibcode_to_wiki.py`.
3. Run `python bibcode_to_wiki.py`.
4. Copy the printed `<ref>...</ref>` into your Wikipedia draft and check it in the preview.

## Limitations and next steps
- Relies on the HTML structure of ADS pages, so it can break if the page changes. Plan: switch to the official ADS API.
- Uses the `Cite book` template for every record. Journal articles and conference papers fit `Cite journal` and `Cite conference` better.
- No error handling or tests yet.
- Always review the generated citation before publishing.
