"""Desktop interface for graph analysis and live demonstrations."""

import sys
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, font as tkfont, messagebox, ttk
from tkinter.scrolledtext import ScrolledText

from .core import analyze_details
from . import i18n
from .i18n import t
from .presentation import AMBER, LIMIT, RED, TEAL, diagram, display_label, diagram_note, evidence_legend, printable_report
from .report import describe, inspect_details, inspect_text

BASE = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[1]))
NEW_JSON = '{\n  "vertices": [],\n  "edges": []\n}\n'
DEMOS = {
    "demo_tree": "examples/branching-tree.json",
    "demo_even": "example.json",
    "demo_odd": "examples/pentagon.json",
    "demo_triangle": "examples/triangle-and-isolate.json",
    "demo_forest": "examples/forest.json",
    "demo_empty": "examples/empty.json",
    "demo_invalid": "examples/invalid/loop.json",
}


def button(parent, label, action, primary=False):
    normal = TEAL if primary else "#e7eeeb"
    hover = "#0d6b61" if primary else "#cfe3dc"
    widget = tk.Button(parent, text=label, command=action, font=("TkDefaultFont", 11),
                       bg=normal, fg="white" if primary else "#203d39",
                       activebackground="#0a544c" if primary else "#bfdbd3",
                       activeforeground="white" if primary else "#203d39",
                       relief="flat", padx=12, pady=6, cursor="hand2")
    widget.bind("<Enter>", lambda e: widget.cget("state") == "normal" and widget.configure(bg=hover))
    widget.bind("<Leave>", lambda e: widget.configure(bg=normal))
    return widget


def highlight_on_hover(listbox):
    def follow(event):
        index = listbox.nearest(event.y)
        bounds = listbox.bbox(index)
        if bounds and bounds[1] <= event.y < bounds[1] + bounds[3]:
            listbox.selection_clear(0, "end")
            listbox.selection_set(index)
            listbox.activate(index)
    listbox.configure(selectforeground="white", highlightthickness=0)
    listbox.bind("<Motion>", follow)


class GraphWindow:
    def __init__(self, root):
        self.root = root
        self.graph = self.result = None
        self.visits = []
        self.step = 0
        self.has_attempted_load = False
        self.json_path = None
        self.saved_json = NEW_JSON
        self.tested_json = None
        self.demo_key = None
        self.report_error = None
        self.report_mode = "welcome"
        self.legend_kind = "none"
        root.geometry("1040x680")
        root.minsize(760, 500)
        root.configure(bg="#edf2ef")
        ttk.Style(root).map("TButton", background=[("active", "#cfe3dc")])
        header = tk.Frame(root, bg="#193a39", padx=20, pady=12)
        header.pack(fill="x")
        self.title_label = tk.Label(header, bg="#193a39", fg="white", font=("TkDefaultFont", 20, "bold"))
        self.title_label.pack(side="left")
        self.full_button = button(header, "", self.toggle_fullscreen)
        self.full_button.pack(side="right")
        self.language_button = ttk.Button(header, command=self.toggle_languages, width=12)
        self.language_button.pack(side="right", padx=(0, 12))
        self.language_button.bind("<Down>", self.open_languages)
        self.languages = tk.Listbox(root, height=len(i18n.LANGUAGES), exportselection=False,
                                    activestyle="underline", selectbackground=TEAL)
        self.languages.insert("end", *i18n.LANGUAGES.values())
        self.languages.bind("<ButtonRelease-1>", self.choose_language)
        self.languages.bind("<Return>", self.choose_language)
        self.languages.bind("<space>", self.choose_language)
        highlight_on_hover(self.languages)
        toolbar = tk.Frame(root, bg="#edf2ef", padx=16, pady=10)
        toolbar.pack(fill="x")
        self.open_button = button(toolbar, "", self.choose_file, True)
        self.open_button.pack(side="left", padx=4, anchor="n")
        picker = tk.Frame(toolbar, bg="#edf2ef")
        picker.pack(side="left", padx=8, anchor="n")
        self.demo_button = ttk.Button(picker, command=self.toggle_examples, width=30)
        self.demo_button.pack(fill="x")
        self.demo_button.bind("<Down>", self.open_examples)
        self.examples = tk.Listbox(root, height=len(DEMOS), exportselection=False,
                                   activestyle="underline", selectbackground=TEAL)
        self.examples.bind("<ButtonRelease-1>", self.choose_example)
        self.examples.bind("<Return>", self.choose_example)
        self.examples.bind("<space>", self.choose_example)
        highlight_on_hover(self.examples)
        root.bind("<ButtonPress-1>", self.dismiss_examples, add="+")
        self.save_button = button(toolbar, "", self.save_report)
        self.save_button.pack(side="right", padx=4, anchor="n")
        self.save_button.configure(state="disabled")

        families = set(tkfont.families(root))
        self.diagram_font = next((family for family in ("Noto Sans Armenian", "DejaVu Sans")
                                  if family in families), tkfont.nametofont("TkDefaultFont").actual("family"))
        self.caption_font = tkfont.Font(root=root, family=self.diagram_font, size=11)
        self.value_font = tkfont.Font(root=root, family=self.diagram_font, size=17, weight="bold")
        height = self.caption_font.metrics("linespace") + self.value_font.metrics("linespace") + 24
        self.metrics = tk.Canvas(root, height=height, bg="#edf2ef", highlightthickness=0)
        self.metrics.pack(fill="x", padx=19)
        self.metrics.bind("<Configure>", self.draw_metrics)

        body = tk.Frame(root, bg="#edf2ef", padx=16, pady=12)
        body.pack(fill="both", expand=True)
        body.columnconfigure(0, weight=3, uniform="pane")
        body.columnconfigure(1, weight=2, uniform="pane")
        body.rowconfigure(0, weight=1)
        board = tk.Frame(body, bg="white", padx=10, pady=10)
        board.grid(row=0, column=0, sticky="nsew", padx=(3, 8))
        self.filename = tk.StringVar(value="")
        tk.Label(board, textvariable=self.filename, bg="white", fg="#254946",
                 anchor="w", width=1, font=("TkDefaultFont", 12, "bold")).pack(fill="x")
        self.canvas = tk.Canvas(board, bg="white", highlightthickness=0, width=100, height=100)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self.draw)
        self.legend = tk.Label(board, bg="white", fg="#39534f")
        self.legend.pack()
        controls = tk.Frame(board, bg="white")
        controls.pack(pady=(6, 0))
        self.step_button = button(controls, "", self.advance)
        self.step_button.pack(side="left", padx=4)
        self.step_button.configure(state="disabled")
        self.finish_button = button(controls, "", self.end_steps)
        self.finish_button.pack(side="left", padx=4)
        self.finish_button.configure(state="disabled")
        self.tabs = ttk.Notebook(body)
        self.tabs.grid(row=0, column=1, sticky="nsew")
        views = []
        for _ in range(2):
            frame = ttk.Frame(self.tabs)
            self.tabs.add(frame, text="")
            view = ScrolledText(frame, wrap="word", width=15, height=5, padx=12, pady=12,
                                font=("TkDefaultFont", 12), relief="flat", spacing3=5,
                                background="white", foreground="#193a39", state="disabled")
            view.pack(fill="both", expand=True)
            views.append(view)
        self.report, self.method_view = views
        self.report.tag_configure("error", foreground=RED)

        json_frame = ttk.Frame(self.tabs)
        self.tabs.add(json_frame, text="")
        json_actions = ttk.Frame(json_frame, padding=(8, 8, 8, 4))
        json_actions.pack(fill="x")
        self.new_button = ttk.Button(json_actions, command=self.new_json)
        self.new_button.pack(side="left", padx=(0, 4))
        self.check_button = button(json_actions, "", self.test_json, True)
        self.check_button.pack(side="left", padx=4)
        self.save_json_button = ttk.Button(json_actions, command=self.save_json)
        self.save_json_button.pack(side="left", padx=4)
        self.save_as_button = ttk.Button(json_actions, command=self.save_json_as)
        self.save_as_button.pack(side="left", padx=4)
        self.hint_label = tk.Label(json_frame, bg="#edf2ef", fg="#465e59", anchor="w", padx=10)
        self.hint_label.pack(fill="x")
        self.json_editor = ScrolledText(
            json_frame,
            wrap="none",
            width=15,
            height=5,
            padx=10,
            pady=10,
            font=("TkFixedFont", 11),
            undo=True,
            maxundo=-1,
            relief="flat",
            background="white",
            foreground="#193a39",
        )
        self.json_editor.pack(fill="both", expand=True, padx=8, pady=(4, 8))
        self.json_editor.insert("1.0", NEW_JSON)
        self.json_editor.edit_modified(False)
        self.json_editor.bind("<<Modified>>", self.on_json_modified)
        root.bind("<Control-s>", self.save_json)
        self.apply_language()
        root.bind("<Control-o>", self.choose_file)
        if root.tk.call("tk", "windowingsystem") == "aqua":
            root.bind("<Command-o>", self.choose_file)
        root.bind("<F11>", self.toggle_fullscreen)
        root.bind("<Escape>", self.escape)

    def apply_language(self):
        root = self.root
        root.title(t("app_title"))
        self.title_label.configure(text=t("app_title"))
        self.open_button.configure(text=t("open_json"))
        self.save_button.configure(text=t("save_report"))
        self.step_button.configure(text=t("step_button"))
        self.finish_button.configure(text=t("finish_steps"))
        self.check_button.configure(text=t("check"))
        self.new_button.configure(text=t("new_json"))
        self.save_json_button.configure(text=t("save"))
        self.save_as_button.configure(text=t("save_as"))
        self.hint_label.configure(text=t("structure_hint"))
        for index, key in enumerate(("tab_result", "tab_algorithm", "tab_json")):
            self.tabs.tab(index, text=t(key))
        self.method_view.configure(state="normal")
        self.method_view.delete("1.0", "end")
        self.method_view.insert("end", t("method"))
        self.method_view.configure(state="disabled")
        self.examples.delete(0, "end")
        self.examples.insert("end", *(t(key) for key in DEMOS))
        self.update_demo_label()
        self.fullscreen(self.root.tk.getboolean(root.attributes("-fullscreen")))
        self.language_button.configure(text=f"{i18n.LANGUAGES[i18n.language()]} ▾")
        self.render_report()
        self.refresh_legend()
        self.update_document_title()
        self.draw_metrics()
        self.draw()

    def change_language(self, code):
        i18n.set_language(code)
        i18n.save_preference(code)
        self.apply_language()

    def open_languages(self, event=None):
        self.examples.place_forget()
        self.languages.place(in_=self.language_button, x=0, rely=1, relwidth=1, bordermode="outside")
        self.languages.lift()
        index = list(i18n.LANGUAGES).index(i18n.language())
        self.languages.selection_clear(0, "end")
        self.languages.selection_set(index)
        self.languages.activate(index)
        self.languages.focus_set()
        return "break"

    def toggle_languages(self):
        if self.languages.winfo_manager():
            self.languages.place_forget()
        else:
            self.open_languages()

    def choose_language(self, event):
        if event.type == tk.EventType.ButtonRelease:
            index = self.languages.nearest(event.y)
            bounds = self.languages.bbox(index)
            if not bounds or not (0 <= event.x < self.languages.winfo_width()
                                  and bounds[1] <= event.y < bounds[1] + bounds[3]):
                return "break"
        else:
            index = self.languages.index("active")
        self.languages.place_forget()
        self.language_button.focus_set()
        self.change_language(list(i18n.LANGUAGES)[index])
        return "break"

    def update_demo_label(self):
        name = t(self.demo_key) if self.demo_key else t("examples")
        self.demo_button.configure(text=name + "  ▾")

    def render_report(self):
        report = self.report
        report.configure(state="normal")
        report.delete("1.0", "end")
        if self.report_mode == "welcome":
            report.insert("end", t("welcome_text"))
        elif self.report_mode == "welcome_edit":
            report.insert("end", t("welcome_edit_text"))
        elif self.report_error is not None:
            report.insert("end", t("error_prefix", message=self.report_error), "error")
        elif self.result is not None:
            report.insert("end", describe(self.result))
        report.configure(state="disabled")

    def refresh_legend(self):
        if self.legend_kind == "evidence" and self.result is not None:
            text = evidence_legend(self.result)
        elif self.legend_kind == "changed":
            text = t("json_changed")
        elif self.legend_kind == "step" and self.step and self.visits:
            current, color = self.visits[self.step - 1]
            text = t("step_legend", step=self.step, total=len(self.visits),
                     vertex=display_label(current), color=color + 1)
        else:
            text = ""
        self.legend.configure(text=text, wraplength=max(120, self.canvas.winfo_width() - 20))

    def open_examples(self, event=None):
        self.languages.place_forget()
        self.examples.place(in_=self.demo_button, x=0, rely=1, relwidth=1, bordermode="outside")
        self.examples.lift()
        names = list(DEMOS)
        index = names.index(self.demo_key) if self.demo_key in DEMOS else 0
        self.examples.selection_clear(0, "end")
        self.examples.selection_set(index)
        self.examples.activate(index)
        self.examples.focus_set()
        return "break"

    def toggle_examples(self):
        if self.examples.winfo_manager():
            self.examples.place_forget()
        else:
            self.open_examples()

    def choose_example(self, event):
        if event.type == tk.EventType.ButtonRelease:
            index = self.examples.nearest(event.y)
            bounds = self.examples.bbox(index)
            if not bounds or not (0 <= event.x < self.examples.winfo_width()
                                  and bounds[1] <= event.y < bounds[1] + bounds[3]):
                return "break"
        else:
            index = self.examples.index("active")
        self.load(BASE / DEMOS[list(DEMOS)[index]])
        self.demo_button.focus_set()
        return "break"

    def dismiss_examples(self, event):
        if event.widget not in (self.demo_button, self.examples):
            self.examples.place_forget()
        if event.widget not in (self.language_button, self.languages):
            self.languages.place_forget()

    def escape(self, event):
        if self.languages.winfo_manager():
            self.languages.place_forget()
            self.language_button.focus_set()
        elif self.examples.winfo_manager():
            self.examples.place_forget()
            self.demo_button.focus_set()
        else:
            self.fullscreen(False)
        return "break"

    def draw_metrics(self, event=None):
        strip = self.metrics
        strip.delete("all")
        titles = [t(key) for key in ("metric_vertices", "metric_edges", "metric_components",
                                     "metric_tree", "metric_bipartite")]
        r = self.result
        if r is None:
            values = ["—"] * 5
        else:
            values = [r.vertices, r.edges, r.components, t("yes" if r.tree else "no"),
                      t("yes" if r.sides is not None else "no")]
        width = strip.winfo_width()
        for i, (title, value) in enumerate(zip(titles, values)):
            left, right = i * width / 5, (i + 1) * width / 5
            strip.create_rectangle(left + 2, 0, right - 2, strip.winfo_height(), fill="white", outline="")
            strip.create_text(left + 12, 7, anchor="nw", text=title, fill="#465e59", font=self.caption_font)
            strip.create_text(left + 12, 11 + self.caption_font.metrics("linespace"), anchor="nw",
                              text=value, fill=TEAL, font=self.value_font)

    def fullscreen(self, enabled):
        self.root.attributes("-fullscreen", enabled)
        self.full_button.configure(text=t("exit_fullscreen") if enabled else t("fullscreen"))

    def toggle_fullscreen(self, event=None):
        self.fullscreen(not self.root.tk.getboolean(self.root.attributes("-fullscreen")))

    def choose_file(self, event=None):
        filename = filedialog.askopenfilename(parent=self.root, title=t("choose_file_title"),
                                               filetypes=[("JSON", "*.json"), (t("all_files"), "*")])
        if filename:
            self.load(Path(filename))

    def json_text(self):
        return self.json_editor.get("1.0", "end-1c")

    def json_is_dirty(self):
        return self.json_text() != self.saved_json

    def on_json_modified(self, event=None):
        if self.json_editor.edit_modified():
            self.update_document_title()
            if self.tested_json != self.json_text():
                self.visits.clear()
                self.step = 0
                self.finish_button.configure(state="disabled")
                self.legend_kind = "changed"
                self.refresh_legend()
                self.update_analysis_controls()
            self.json_editor.edit_modified(False)

    def update_analysis_controls(self):
        current = self.result is not None and self.tested_json == self.json_text()
        can_step = current and self.graph is not None and 0 < len(self.graph) <= LIMIT
        if can_step and self.visits and self.step >= len(self.visits):
            can_step = False
        self.step_button.configure(state="normal" if can_step else "disabled")
        self.finish_button.configure(state="normal" if current and self.step else "disabled")
        self.save_button.configure(state="normal" if current else "disabled")

    def update_document_title(self):
        name = self.json_path.name if self.json_path is not None else t("untitled")
        self.filename.set(name + (" *" if self.json_is_dirty() else ""))

    def set_json_text(self, text):
        self.json_editor.delete("1.0", "end")
        self.json_editor.insert("1.0", text)
        self.json_editor.edit_modified(False)

    def confirm_pending_changes(self):
        if not self.json_is_dirty():
            return True
        answer = messagebox.askyesnocancel(
            t("unsaved_title"),
            t("unsaved_question"),
            parent=self.root,
        )
        if answer is None:
            return False
        return self.save_json() if answer else True

    def new_json(self):
        if not self.confirm_pending_changes():
            return
        self.json_path = None
        self.saved_json = NEW_JSON
        self.set_json_text(NEW_JSON)
        self.demo_key = None
        self.update_demo_label()
        self.reset_analysis()
        self.update_document_title()
        self.tabs.select(2)

    def reset_analysis(self):
        self.has_attempted_load = False
        self.graph = self.result = None
        self.tested_json = None
        self.visits.clear()
        self.step = 0
        self.finish_button.configure(state="disabled")
        self.step_button.configure(state="disabled")
        self.save_button.configure(state="disabled")
        self.report_mode = "welcome_edit"
        self.report_error = None
        self.legend_kind = "none"
        self.draw_metrics()
        self.refresh_legend()
        self.render_report()
        self.draw()

    def test_json(self):
        text = self.json_text()
        self.has_attempted_load = True
        self.visits.clear()
        self.step = 0
        self.tested_json = text
        self.finish_button.configure(state="disabled")
        self.show_analysis(lambda: inspect_text(text))
        self.tabs.select(0)
        self.draw()

    def save_json(self, event=None):
        if self.json_path is None:
            return self.save_json_as()
        return self.write_json(self.json_path)

    def save_json_as(self):
        initialfile = self.json_path.name if self.json_path is not None else "graph.json"
        filename = filedialog.asksaveasfilename(
            parent=self.root,
            title=t("save_json_title"),
            defaultextension=".json",
            filetypes=[("JSON", "*.json")],
            initialfile=initialfile,
        )
        if not filename:
            return False
        return self.write_json(Path(filename))

    def write_json(self, path):
        text = self.json_text()
        try:
            path.write_text(text, encoding="utf-8")
        except OSError as exc:
            messagebox.showerror(t("save_error"), str(exc), parent=self.root)
            return False
        self.json_path = path
        self.saved_json = text
        self.update_document_title()
        return True

    def show_analysis(self, analyze):
        """Run an analysis and refresh every widget that depends on its outcome."""
        self.report_mode = "analysis"
        try:
            self.graph, self.result = analyze()
        except ValueError as exc:
            self.graph = self.result = None
            self.report_error = exc
            self.legend_kind = "none"
        else:
            self.report_error = None
            self.legend_kind = "evidence"
        self.render_report()
        self.refresh_legend()
        self.draw_metrics()
        self.update_analysis_controls()

    def load(self, path):
        if not self.confirm_pending_changes():
            return
        self.json_path = path
        try:
            text = path.read_text(encoding="utf-8-sig", errors="replace")
        except OSError:
            text = ""
        self.saved_json = text
        self.set_json_text(text)
        self.has_attempted_load = True
        self.visits.clear()
        self.step = 0
        self.finish_button.configure(state="disabled")
        self.demo_key = next((key for key, file in DEMOS.items()
                              if BASE / file == path.resolve()), None)
        self.examples.place_forget()
        self.update_demo_label()
        self.tabs.select(0)
        self.show_analysis(lambda: inspect_details(path))
        self.tested_json = self.json_text() if self.result is not None else None
        self.update_analysis_controls()
        self.update_document_title()
        self.draw()

    def advance(self):
        if not self.visits:
            analyze_details(self.graph, lambda vertex, color: self.visits.append((vertex, color)))
        self.step += 1
        self.legend_kind = "step"
        self.refresh_legend()
        self.finish_button.configure(state="normal")
        if self.step == len(self.visits):
            self.step_button.configure(state="disabled")
        self.draw()

    def end_steps(self):
        self.step = 0
        self.legend_kind = "evidence"
        self.refresh_legend()
        self.finish_button.configure(state="disabled")
        self.step_button.configure(state="normal")
        self.draw()

    def draw(self, event=None):
        canvas = self.canvas
        canvas.delete("all")
        if self.graph is None:
            if not self.has_attempted_load:
                w, h = canvas.winfo_width(), canvas.winfo_height()
                canvas.create_text(
                    w / 2, h / 2 - 16,
                    text=t("welcome_title"),
                    fill="#193a39",
                    font=(self.diagram_font, 18, "bold"),
                )
                canvas.create_text(
                    w / 2, h / 2 + 20,
                    text=t("welcome_hint"),
                    fill="#61716d",
                    font=(self.diagram_font, 12),
                )
            return
        w, h = canvas.winfo_width(), canvas.winfo_height()
        radius = max(15, min(35, round(min(w, h) * 0.055)))
        # Inset the layout to leave room for enlarged fullscreen vertices.
        inset = max(0, radius + 14 - 32)
        nodes, edges = diagram(self.graph, self.result, w-2*inset, h-2*inset)
        nodes = {v: (x+inset, y+inset, fill, label) for v, (x, y, fill, label) in nodes.items()}
        ring = radius + 4
        if not nodes:
            canvas.create_text(w/2, h/2, text=diagram_note(self.graph), width=max(30, w-20))
        for left, right, marked in edges:
            marked = marked and not self.step
            canvas.create_line(*nodes[left][:2], *nodes[right][:2], fill=RED if marked else "#82938e",
                               width=4 if marked else 2)
        visited = dict(self.visits[:self.step])
        for vertex, (x, y, fill, label) in nodes.items():
            if self.step:
                fill = "#61717a" if vertex not in visited else (AMBER if visited[vertex] else TEAL)
                if vertex == self.visits[self.step-1][0]:
                    canvas.create_oval(x-ring, y-ring, x+ring, y+ring, outline="#173b39", width=2)
            canvas.create_oval(x-radius, y-radius, x+radius, y+radius, fill=fill, outline="white", width=2)
            canvas.create_text(x, y, text=label, fill="white", font=(self.diagram_font, -int(radius * (0.7 if len(label) > 2 else 0.9)), "bold"))

    def save_report(self):
        if self.result is None:
            return
        filename = filedialog.asksaveasfilename(parent=self.root, defaultextension=".html",
                    filetypes=[("HTML", "*.html")], initialfile=Path(self.filename.get()).stem + ".html")
        if filename:
            try:
                Path(filename).write_text(printable_report(self.filename.get(), self.graph, self.result),
                                          encoding="utf-8")
            except OSError as exc:
                messagebox.showerror(t("save_error"), str(exc), parent=self.root)


def launch(path=None):
    try:
        root = tk.Tk()
    except tk.TclError as exc:
        print(t("gui_open_failed", detail=exc), file=sys.stderr)
        return 1
    window = GraphWindow(root)
    if path is not None:
        window.load(path)
    root.mainloop()
    return 0
