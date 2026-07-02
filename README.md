# AI Autocorrect Tool 

A simple desktop application built with Python (Tkinter) that detects spelling mistakes in typed text and suggests corrections — built as part of my Pinnacle Labs AI/ML Internship.

## Features
- Type or paste any text into the app
- Check Spelling — highlights misspelled words along with suggestions
- Auto Correct — instantly fixes the whole passage in one click
- Clear — reset the input/output boxes
- Clean, simple GUI made with Tkinter

##  Built With
- Python 3
- Tkinter (for the GUI)
- [pyspellchecker](https://pypi.org/project/pyspellchecker/) — for spelling detection and correction, based on word frequency and edit-distance matching

## How to Run

1. Clone this repository
   ```bash
   git clone https://github.com/your-username/Autocorrect-Tool.git
   cd Autocorrect-Tool
   ```

2. Install the required library
   ```bash
   pip install pyspellchecker
   ```

3. Run the app
   ```bash
   python autocorrect_final.py
   ```

##  How it works
1. Type a sentence with spelling mistakes (e.g. "I recieved your message yesterday.")
2. Click Check Spelling to see which words are wrong and what the suggested corrections are
3. Click Auto Correct to instantly get the corrected sentence

##  Future Improvements
- Highlight misspelled words directly inside the text box
- Add grammar/context checking (not just spelling) using NLP
- Support for multiple languages

##  About
Made by [Akrati Khandelwal] as part of the Pinnacle Labs Internship Program (2026).