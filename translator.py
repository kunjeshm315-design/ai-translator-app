from deep_translator import GoogleTranslator
import tkinter as tk
from tkinter import ttk, messagebox

# Language list
LANGUAGES = {
    "English": "en", "Hindi": "hi", "French": "fr",
    "Spanish": "es", "German": "de", "Chinese": "zh-CN",
    "Japanese": "ja", "Arabic": "ar", "Russian": "ru",
    "Gujarati": "gu", "Marathi": "mr", "Tamil": "ta"
}

def translate_text():
    input_text = input_box.get("1.0", tk.END).strip()
    if not input_text:
        messagebox.showwarning("Warning", "Please enter text to translate!")
        return
    try:
        src = LANGUAGES[src_lang.get()]
        tgt = LANGUAGES[tgt_lang.get()]
        result = GoogleTranslator(source=src, target=tgt).translate(input_text)
        output_box.config(state="normal")
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, result)
        output_box.config(state="disabled")
    except Exception as e:
        messagebox.showerror("Error", f"Translation failed: {e}")

def clear_all():
    input_box.delete("1.0", tk.END)
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.config(state="disabled")

# Main Window
root = tk.Tk()
root.title("AI Translator App")
root.geometry("650x500")
root.resizable(False, False)
root.configure(bg="#f0f4f8")

# Title
tk.Label(root, text="🌐 AI Translator App", font=("Arial", 18, "bold"),
         bg="#f0f4f8", fg="#2c3e50").pack(pady=10)

# Language Selection
lang_frame = tk.Frame(root, bg="#f0f4f8")
lang_frame.pack(pady=5)

tk.Label(lang_frame, text="From:", font=("Arial", 11), bg="#f0f4f8").grid(row=0, column=0, padx=5)
src_lang = ttk.Combobox(lang_frame, values=list(LANGUAGES.keys()), width=12, state="readonly")
src_lang.set("English")
src_lang.grid(row=0, column=1, padx=5)

tk.Label(lang_frame, text="➡️  To:", font=("Arial", 11), bg="#f0f4f8").grid(row=0, column=2, padx=5)
tgt_lang = ttk.Combobox(lang_frame, values=list(LANGUAGES.keys()), width=12, state="readonly")
tgt_lang.set("Hindi")
tgt_lang.grid(row=0, column=3, padx=5)

# Input Box
tk.Label(root, text="Enter Text:", font=("Arial", 11, "bold"),
         bg="#f0f4f8").pack(anchor="w", padx=30)
input_box = tk.Text(root, height=6, width=72, font=("Arial", 11),
                    relief="solid", bd=1)
input_box.pack(padx=30, pady=5)

# Buttons
btn_frame = tk.Frame(root, bg="#f0f4f8")
btn_frame.pack(pady=8)

tk.Button(btn_frame, text="🌐 Translate", command=translate_text,
          bg="#3498db", fg="white", font=("Arial", 11, "bold"),
          padx=20, pady=5).grid(row=0, column=0, padx=10)

tk.Button(btn_frame, text="🗑️ Clear", command=clear_all,
          bg="#e74c3c", fg="white", font=("Arial", 11, "bold"),
          padx=20, pady=5).grid(row=0, column=1, padx=10)

# Output Box
tk.Label(root, text="Translation:", font=("Arial", 11, "bold"),
         bg="#f0f4f8").pack(anchor="w", padx=30)
output_box = tk.Text(root, height=6, width=72, font=("Arial", 11),
                     relief="solid", bd=1, state="disabled", bg="#eafaf1")
output_box.pack(padx=30, pady=5)

root.mainloop()