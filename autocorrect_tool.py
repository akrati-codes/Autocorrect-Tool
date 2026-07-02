from tkinter import *
from spellchecker import SpellChecker

# creating spellchecker object
spell = SpellChecker()

# main window
window = Tk()
window.title("AI Autocorrect Tool")
window.geometry("700x600")
window.configure(bg="#eafaf1")   # light green background


#HEADING SECTION

heading = Label(window, text="🧠 AI Autocorrect Tool", font=("Arial", 30, "bold"),
                 bg="#eafaf1", fg="#1e5631")
heading.pack(pady=(20, 5))

subheading = Label(window, text="Type your text below and let AI find the mistakes!",
                    font=("Arial", 15), bg="#eafaf1", fg="#444444")
subheading.pack(pady=(0, 15))


# INPUT SECTION 

input_label = Label(window, text="✏️ Your Text", font=("Arial", 20, "bold"), bg="#eafaf1", fg="#1e5631")
input_label.pack(anchor="w", padx=30)

input_box = Text(window, height=6, width=65, font=("Arial", 15), wrap="word",
                  bd=2, relief="groove")
input_box.pack(pady=8, padx=30)
input_box.insert(END, "I recieved your message yesterday.")




# this function removes punctuation like . , ! ? from the start/end of a word

def clean_word(word):
    return word.strip(".,!?;:\"'()")


# this function checks the text and finds wrong words
def check_spelling():
    text = input_box.get("1.0", END)
    words = text.split()

    # first clean every word (remove punctuation) before checking
    clean_words = []
    for w in words:
        clean_words.append(clean_word(w))

    wrong_words = spell.unknown(clean_words)

    output_box.delete("1.0", END)

    if len(wrong_words) == 0:
        output_box.insert(END, "✅ No mistakes found! Your text looks correct.")
    else:
        output_box.insert(END, "⚠️ Mistakes found:\n\n")
        for w in wrong_words:
            correct_word = spell.correction(w)
            line = "   " + w + "  ➜  " + str(correct_word) + "\n"
            output_box.insert(END, line)


# this function fixes the whole text and shows the corrected version
def auto_correct():
    text = input_box.get("1.0", END)
    words = text.split()

    new_words = []

    for w in words:
        cleaned = clean_word(w)   # remove punctuation before checking spelling

        if cleaned.lower() in spell.unknown([cleaned]):
            fixed = spell.correction(cleaned)
            if fixed == None:
                fixed = w
            new_words.append(fixed)
        else:
            new_words.append(w)   # word was already correct, keep it as it is

    final_text = " ".join(new_words)

    output_box.delete("1.0", END)
    output_box.insert(END, "✅ Corrected Text:\n\n" + final_text)


# this function clears everything so user can start fresh
def clear_text():
    input_box.delete("1.0", END)
    output_box.delete("1.0", END)


# BUTTON SECTION

button_frame = Frame(window, bg="#eafaf1")
button_frame.pack(pady=15)

check_btn = Button(button_frame, text="🔍 Check Spelling", command=check_spelling,
                    bg="#2e8b57", fg="white", font=("Arial", 11, "bold"),
                    padx=14, pady=8, bd=0, activebackground="#256d45")
check_btn.grid(row=0, column=0, padx=8)

correct_btn = Button(button_frame, text="✅ Auto Correct", command=auto_correct,
                      bg="#3b7dd8", fg="white", font=("Arial", 11, "bold"),
                      padx=14, pady=8, bd=0, activebackground="#2f63ac")
correct_btn.grid(row=0, column=1, padx=8)

clear_btn = Button(button_frame, text="🗑️ Clear", command=clear_text,
                    bg="#888888", fg="white", font=("Arial", 11, "bold"),
                    padx=14, pady=8, bd=0, activebackground="#666666")
clear_btn.grid(row=0, column=2, padx=8)


# OUTPUT SECTION 

output_label = Label(window, text="📋 Result", font=("Arial", 20, "bold"), bg="#eafaf1", fg="#1e5631")
output_label.pack(anchor="w", padx=30)

output_box = Text(window, height=9, width=65, font=("Arial", 15), wrap="word",
                   bg="white", bd=2, relief="groove")
output_box.pack(pady=8, padx=30)




# keep the window open
window.mainloop()