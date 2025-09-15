import tkinter as tk
from tkinter import ttk, scrolledtext
from googletrans import Translator

def translate_text():
    source_text = text_entry.get("1.0", tk.END).strip()  # Get input text
    if not source_text:
        result_text.config(state=tk.NORMAL)
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, "Please enter some text to translate!")
        result_text.config(state=tk.DISABLED)
        return

    target_language = languages[language_var.get()]  # Selected language code
    translator = Translator()
    try:
        translated = translator.translate(source_text, dest=target_language)
        result_text.config(state=tk.NORMAL)
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, translated.text)
        result_text.config(state=tk.DISABLED)
    except Exception as e:
        result_text.config(state=tk.NORMAL)
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, f"Error: {str(e)}")
        result_text.config(state=tk.DISABLED)

# --- Main window ---
root = tk.Tk()
root.title("Multilingual Dialogue Assistant")
root.geometry("700x500")
root.configure(bg="#f0f0f5")

# --- Title ---
title_label = tk.Label(root, text="Multilingual Dialogue Assistant", font=("Helvetica", 20, "bold"), bg="#f0f0f5", fg="#333")
title_label.pack(pady=15)

# --- Input text ---
text_entry = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=8, font=("Helvetica", 12))
text_entry.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

# --- Language selection ---
language_var = tk.StringVar(root)
language_var.set("English")  # default

languages = {
    'English': 'en',
    'Spanish': 'es',
    'French': 'fr',
    'German': 'de',
    'Hindi': 'hi',
    'Chinese': 'zh-cn',
    'Japanese': 'ja',
    'Korean': 'ko',
    'Telugu': 'te'
}

lang_label = tk.Label(root, text="Select Target Language:", font=("Helvetica", 12), bg="#f0f0f5")
lang_label.pack(pady=(10, 0))

language_menu = ttk.Combobox(root, textvariable=language_var, values=list(languages.keys()), font=("Helvetica", 12))
language_menu.pack(pady=5)

# --- Translate button ---
translate_button = tk.Button(root, text="Translate", command=translate_text, font=("Helvetica", 14, "bold"), bg="#4CAF50", fg="white", padx=10, pady=5)
translate_button.pack(pady=15)

# --- Result text ---
result_text = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=8, font=("Helvetica", 12), bg="#e6f7ff", state=tk.DISABLED)
result_text.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

# --- Run app ---
root.mainloop()
