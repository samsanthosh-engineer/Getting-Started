"""A simple checklist desktop application for Windows.

Features:
- Add, check/uncheck, and remove checklist items
- Persistent storage via JSON file
- Clean tkinter-based GUI
"""

import json
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "checklist_data.json")


def load_items(path=DATA_FILE):
    """Load checklist items from a JSON file."""
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_items(items, path=DATA_FILE):
    """Save checklist items to a JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)


def main():
    import tkinter as tk
    from tkinter import messagebox

    class ChecklistApp:
        """Main application window for the checklist."""

        def __init__(self, root):
            self.root = root
            self.root.title("Checklist")
            self.root.geometry("420x520")
            self.root.minsize(320, 400)
            self.root.configure(bg="#f0f0f0")

            self.items = []       # list of {"text": str, "done": bool}
            self.check_vars = []  # parallel list of tk.BooleanVar

            self._build_ui()
            self._load()

        # ---- UI construction -----------------------------------------------

        def _build_ui(self):
            # --- Top frame: entry + add button ---
            top = tk.Frame(self.root, bg="#f0f0f0", padx=10, pady=10)
            top.pack(fill=tk.X)

            self.entry = tk.Entry(top, font=("Segoe UI", 12))
            self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4)
            self.entry.bind("<Return>", lambda e: self._add_item())

            add_btn = tk.Button(
                top, text="Add", font=("Segoe UI", 11), command=self._add_item,
                bg="#4CAF50", fg="white", relief=tk.FLAT, padx=12, pady=2,
            )
            add_btn.pack(side=tk.LEFT, padx=(8, 0))

            # --- Scrollable list area ---
            list_frame = tk.Frame(self.root, bg="#ffffff", bd=1, relief=tk.SUNKEN)
            list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 5))

            self.canvas = tk.Canvas(list_frame, bg="#ffffff", highlightthickness=0)
            scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.canvas.yview)
            self.scroll_frame = tk.Frame(self.canvas, bg="#ffffff")

            self.scroll_frame.bind(
                "<Configure>",
                lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")),
            )
            self.canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")
            self.canvas.configure(yscrollcommand=scrollbar.set)

            self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

            # Mouse-wheel scrolling
            self.canvas.bind_all(
                "<MouseWheel>",
                lambda e: self.canvas.yview_scroll(-1 * (e.delta // 120), "units"),
            )

            # --- Bottom frame: remove completed button ---
            bottom = tk.Frame(self.root, bg="#f0f0f0", padx=10, pady=8)
            bottom.pack(fill=tk.X)

            remove_btn = tk.Button(
                bottom, text="Remove Completed", font=("Segoe UI", 10),
                command=self._remove_completed, bg="#e53935", fg="white",
                relief=tk.FLAT, padx=10, pady=4,
            )
            remove_btn.pack(side=tk.RIGHT)

            count_label_frame = tk.Frame(bottom, bg="#f0f0f0")
            count_label_frame.pack(side=tk.LEFT)
            self.count_label = tk.Label(
                count_label_frame, text="0 / 0 done", font=("Segoe UI", 10),
                bg="#f0f0f0", fg="#555555",
            )
            self.count_label.pack()

        # ---- Data operations ------------------------------------------------

        def _load(self):
            self.items = load_items()
            self._rebuild_list()

        def _save(self):
            save_items(self.items)

        # ---- Item operations ------------------------------------------------

        def _add_item(self):
            text = self.entry.get().strip()
            if not text:
                return
            self.items.append({"text": text, "done": False})
            self.entry.delete(0, tk.END)
            self._save()
            self._rebuild_list()

        def _toggle_item(self, index):
            self.items[index]["done"] = self.check_vars[index].get()
            self._save()
            self._update_counter()

        def _remove_completed(self):
            completed = [i for i in self.items if i["done"]]
            if not completed:
                messagebox.showinfo("Checklist", "No completed items to remove.")
                return
            self.items = [i for i in self.items if not i["done"]]
            self._save()
            self._rebuild_list()

        # ---- Rendering ------------------------------------------------------

        def _rebuild_list(self):
            for widget in self.scroll_frame.winfo_children():
                widget.destroy()
            self.check_vars.clear()

            for idx, item in enumerate(self.items):
                var = tk.BooleanVar(value=item["done"])
                self.check_vars.append(var)

                row = tk.Frame(self.scroll_frame, bg="#ffffff")
                row.pack(fill=tk.X, padx=6, pady=2)

                cb = tk.Checkbutton(
                    row, variable=var, bg="#ffffff", activebackground="#ffffff",
                    command=lambda i=idx: self._toggle_item(i),
                )
                cb.pack(side=tk.LEFT)

                font_style = ("Segoe UI", 11, "overstrike") if item["done"] else ("Segoe UI", 11)
                fg_color = "#999999" if item["done"] else "#222222"
                label = tk.Label(
                    row, text=item["text"], font=font_style, fg=fg_color,
                    bg="#ffffff", anchor="w",
                )
                label.pack(side=tk.LEFT, fill=tk.X, expand=True)

            self._update_counter()

        def _update_counter(self):
            total = len(self.items)
            done = sum(1 for v in self.check_vars if v.get())
            self.count_label.config(text=f"{done} / {total} done")

    root = tk.Tk()
    ChecklistApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
