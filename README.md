# Attic Greek Sounds

A mobile-first web app for learning restored Attic Greek pronunciation with Donald Mastronarde's recordings.

## What's in it

- **Letter cards** for all 24 letters, with Mastronarde's descriptions, example words and notes from his Pronunciation Guide
- **Female, male or both voices** for every clip
- **Ear trainer**: vowel contrasts (ε ει η, ο ου ω), short and long vowels, diphthongs, voiced, plain and aspirated stops, classical against later θ and φ, a word-recognition quiz, and synthesized accent pitch shapes
- **Speaking drill**: hear his recording, record yourself with the microphone, then play his version and yours back to back. Words you miss come back sooner
- **Write the alphabet**: write each letter in order with your finger in one box. It checks your shape against Greek letterforms (and your own saved samples) on the phone; a right letter plays its sound and an example word, a wrong one sends you back to alpha. "Mine was right, learn it" teaches it your handwriting
- **All 113 practice words** from Units 3 to 8, with glosses
- **Vowel and consonant charts**

Progress is saved in the browser on your device.

## Run it

It is a static site with no build step. Open `index.html` through any web server, for example:

```
python3 -m http.server 8000
```

To publish with GitHub Pages: go to **Settings > Pages**, choose **Deploy from a branch**, pick `main` and `/ (root)`, and save.

Microphone recording needs the page served over https (GitHub Pages is). Where the microphone isn't available, the Record button falls back to picking an audio file.

## Files

- `index.html`: the whole app
- `data.json`: letters, clips, notes and practice words, extracted from the AtticGreek.org pages
- `audio/`: 324 MP3 recordings (each sound in a female `…f.mp3` and male `…m.mp3` voice)
- `templates.json`: letter-shape templates (thin outlines of each letter in 15 Greek fonts) used by the writing check
- `tools/extract.py`: the script that built `data.json` from the saved AtticGreek.org pages
- `tools/build_templates.py`: the script that built `templates.json`

## Credits and licensing

The recordings, descriptions and notes are by **Donald J. Mastronarde**, from the Pronunciation Guide and Pronunciation Practice modules at [AtticGreek.org](https://atticgreek.org/), companion to his *Introduction to Attic Greek* (University of California Press). They are used with his permission for non-commercial study.

The `LICENSE` file (CC0) applies to the app's own code only, not to Mastronarde's audio or text.
