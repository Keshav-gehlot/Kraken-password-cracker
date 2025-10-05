import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading

# Import your existing cracking modules
from modules import hash_cracker, web_cracker

class KrakenGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Kraken: The Ultimate Password Cracker")
        self.geometry("800x600")

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(expand=True, fill="both", padx=10, pady=10)

        # Hash Cracker Tab
        self.hash_cracker_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.hash_cracker_frame, text="Hash Cracker")
        self.setup_hash_cracker_tab()

        # Web Cracker Tab
        self.web_cracker_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.web_cracker_frame, text="Web Cracker")
        self.setup_web_cracker_tab()

    def setup_hash_cracker_tab(self):
        # Input: Hash value
        hash_frame = ttk.LabelFrame(self.hash_cracker_frame, text="Hash Input")
        hash_frame.pack(pady=10, padx=10, fill="x")
        ttk.Label(hash_frame, text="Hash Value:").pack(side="left", padx=5)
        self.hash_value_entry = ttk.Entry(hash_frame, width=50)
        self.hash_value_entry.pack(side="left", fill="x", expand=True, padx=5)

        # Dropdown: Algorithm
        algo_frame = ttk.LabelFrame(self.hash_cracker_frame, text="Algorithm")
        algo_frame.pack(pady=10, padx=10, fill="x")
        ttk.Label(algo_frame, text="Algorithm:").pack(side="left", padx=5)
        self.algorithm_combobox = ttk.Combobox(algo_frame, values=["md5", "sha256"], state="readonly")
        self.algorithm_combobox.set("sha256") # Default value
        self.algorithm_combobox.pack(side="left", padx=5)

        # File chooser: Wordlist
        wordlist_frame = ttk.LabelFrame(self.hash_cracker_frame, text="Wordlist")
        wordlist_frame.pack(pady=10, padx=10, fill="x")
        ttk.Label(wordlist_frame, text="Wordlist File:").pack(side="left", padx=5)
        self.wordlist_path_entry = ttk.Entry(wordlist_frame, width=40)
        self.wordlist_path_entry.pack(side="left", fill="x", expand=True, padx=5)
        ttk.Button(wordlist_frame, text="Browse", command=self.browse_wordlist).pack(side="left", padx=5)

        # Button: Start Crack
        ttk.Button(self.hash_cracker_frame, text="Start Crack", command=self.run_hash_crack).pack(pady=10)

        # Output box: Show live status/log
        output_frame = ttk.LabelFrame(self.hash_cracker_frame, text="Output Log")
        output_frame.pack(pady=10, padx=10, fill="both", expand=True)
        self.hash_output_text = tk.Text(output_frame, wrap="word", height=15)
        self.hash_output_text.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        hash_output_scrollbar = ttk.Scrollbar(output_frame, command=self.hash_output_text.yview)
        hash_output_scrollbar.pack(side="right", fill="y")
        self.hash_output_text.config(yscrollcommand=hash_output_scrollbar.set)

        # Button: Download results (placeholder for now)
        ttk.Button(self.hash_cracker_frame, text="Download Results").pack(pady=5)

    def setup_web_cracker_tab(self):
        # Web Cracker UI elements will go here
        ttk.Label(self.web_cracker_frame, text="Web Cracker Functionality").pack(pady=20)
        # ... existing code ...

    def browse_wordlist(self):
        file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if file_path:
            self.wordlist_path_entry.delete(0, tk.END)
            self.wordlist_path_entry.insert(0, file_path)

    def run_hash_crack(self):
        hash_value = self.hash_value_entry.get()
        algorithm = self.algorithm_combobox.get()
        wordlist_path = self.wordlist_path_entry.get()

        if not hash_value or not wordlist_path:
            messagebox.showerror("Input Error", "Please enter a hash value and select a wordlist.")
            return

        self.hash_output_text.delete(1.0, tk.END)
        self.hash_output_text.insert(tk.END, f"[INFO] Starting hash cracking for {hash_value} using {algorithm} with {wordlist_path}\n")

        # Run cracking in a separate thread to keep UI responsive
        threading.Thread(target=self._crack_hash_threaded, args=(hash_value, wordlist_path, algorithm)).start()

    def _crack_hash_threaded(self, hash_value, wordlist_path, algorithm):
        try:
            # Redirect print statements to the text widget
            import sys
            original_stdout = sys.stdout
            sys.stdout = TextRedirector(self.hash_output_text, "stdout")

            hash_cracker.crack_hash(hash_value, wordlist_path, algorithm)

        except Exception as e:
            self.hash_output_text.insert(tk.END, f"[ERROR] An error occurred: {e}\n")
        finally:
            # Restore stdout
            sys.stdout = original_stdout
            self.hash_output_text.insert(tk.END, "[INFO] Hash cracking finished.\n")

    def run_web_crack(self):
        # This function will call web_cracker.brute_force_http_login in a thread
        messagebox.showinfo("Kraken", "Web cracking started (placeholder).")

# Helper class to redirect print statements to Tkinter Text widget
class TextRedirector(object):
    def __init__(self, widget, tag="stdout"):
        self.widget = widget
        self.tag = tag

    def write(self, str):
        self.widget.insert(tk.END, str, (self.tag,))
        self.widget.see(tk.END) # Auto-scroll to the end

    def flush(self):
        pass # Required for file-like objects

if __name__ == "__main__":
    app = KrakenGUI()
    app.mainloop()