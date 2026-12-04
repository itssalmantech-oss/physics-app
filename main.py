"""Tkinter interface for Smart Physics Numerical Solver."""

import tkinter as tk
from tkinter import messagebox, ttk

from physics_formulas import CATEGORIES, FORMULAS, GRAVITY, PhysicsInputError, format_number, solve
from physics_tools import (
    CONVERSIONS,
    CONVERSION_BY_LABEL,
    QUIZ_QUESTIONS,
    convert_value,
    scientific_notation,
    score_quiz,
)

APP_NAME = "Smart Physics Numerical Solver"
APP_VERSION = "1.0.0"
DEVELOPER_NAME = "Muhammad Salman"
DEVELOPER_DISPLAY_NAME = "Salman"
APPLICATION_PURPOSE = (
    "A physics learning application that helps students understand formulas, "
    "solve numerical problems step by step, convert units, and practise questions."
)
TECHNOLOGIES = "Python · Tkinter/ttk"

COLORS = {
    "background": "#f3f6fb",
    "surface": "#ffffff",
    "nav": "#17263c",
    "nav_selected": "#284467",
    "primary": "#1769aa",
    "primary_dark": "#105381",
    "text": "#284467",
    "muted": "#617184",
    "border": "#dce4ee",
    "accent": "#e8f3fb",
    "white": "#ffffff",
    "text_surface": "#f7f9fc",
    "nav_brand": "#9ec9eb",
    "nav_divider": "#34465e",
    "nav_text": "#e8eef6",
    "nav_muted": "#b9c7d6",
    "nav_hover": "#203854",
    "button_hover": "#d7eaf7",
}

FONT_FAMILY = "Segoe UI"
FONTS = {
    "small": (FONT_FAMILY, 9),
    "body": (FONT_FAMILY, 10),
    "body_bold": (FONT_FAMILY, 10, "bold"),
    "button": (FONT_FAMILY, 10),
    "button_bold": (FONT_FAMILY, 11, "bold"),
    "card_title": (FONT_FAMILY, 12, "bold"),
    "heading": (FONT_FAMILY, 15, "bold"),
    "brand": (FONT_FAMILY, 16, "bold"),
    "title": (FONT_FAMILY, 22, "bold"),
}


def font(size, weight="normal"):
    return (FONT_FAMILY, size, weight)


CATEGORY_LABELS = {
    "Motion": "Motion",
    "Force": "Force",
    "Work, Energy & Power": "Work & Energy",
    "Electricity": "Electricity",
    "Density & Pressure": "Density & Pressure",
}

CATEGORY_DESCRIPTIONS = {
    "Motion": "Explore speed, distance, time, and changing velocity.",
    "Force": "Find how pushes, pulls, mass, and acceleration are related.",
    "Work, Energy & Power": "Calculate work done, energy, and how quickly energy moves.",
    "Electricity": "Explore voltage, current, resistance, power, and energy.",
    "Density & Pressure": "Compare how much matter fills a space and how force spreads.",
}

class PhysicsSolverApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_NAME)
        self.geometry("1180x790")
        self.minsize(900, 650)
        self.configure(bg=COLORS["background"])
        self.category = None
        self.formula = None
        self.input_vars = {}
        self._configure_styles()
        self._build_shell()
        self.show_home()
        self.protocol("WM_DELETE_WINDOW", self.destroy)

    def _configure_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background=COLORS["background"])
        style.configure("Panel.TFrame", background=COLORS["surface"])
        style.configure("Card.TFrame", background=COLORS["surface"], bordercolor=COLORS["border"], borderwidth=1, relief="solid")
        style.configure("TLabel", background=COLORS["background"], foreground=COLORS["text"], font=FONTS["body"])
        style.configure("Card.TLabel", background=COLORS["surface"], foreground=COLORS["text"], font=FONTS["body"])
        style.configure("Muted.TLabel", background=COLORS["surface"], foreground=COLORS["muted"], font=FONTS["small"])
        style.configure("Answer.TFrame", background=COLORS["accent"], bordercolor=COLORS["border"], borderwidth=1, relief="solid")
        style.configure("AnswerCaption.TLabel", background=COLORS["accent"], foreground=COLORS["primary"], font=font(9, "bold"))
        style.configure("AnswerValue.TLabel", background=COLORS["accent"], foreground=COLORS["primary_dark"], font=font(15, "bold"))
        style.configure("Title.TLabel", background=COLORS["background"], foreground=COLORS["text"], font=FONTS["title"])
        style.configure("Heading.TLabel", background=COLORS["surface"], foreground=COLORS["text"], font=FONTS["heading"])
        style.configure("CardTitle.TLabel", background=COLORS["surface"], foreground=COLORS["primary"], font=FONTS["card_title"])
        style.configure("Section.TLabel", background=COLORS["surface"], foreground=COLORS["text"], font=font(11, "bold"))
        style.configure(
            "TButton",
            font=FONTS["button"],
            padding=(12, 9),
            background=COLORS["accent"],
            foreground=COLORS["primary_dark"],
            bordercolor=COLORS["border"],
            lightcolor=COLORS["border"],
            darkcolor=COLORS["border"],
            borderwidth=1,
            relief="solid",
            focusthickness=1,
            focuscolor=COLORS["primary"],
        )
        style.map(
            "TButton",
            background=[("pressed", COLORS["primary_dark"]), ("active", COLORS["button_hover"])],
            foreground=[("pressed", COLORS["white"]), ("active", COLORS["primary_dark"])],
        )
        style.configure(
            "Primary.TButton",
            font=FONTS["button_bold"],
            padding=(16, 11),
            background=COLORS["primary"],
            foreground=COLORS["white"],
            bordercolor=COLORS["primary_dark"],
            lightcolor=COLORS["primary"],
            darkcolor=COLORS["primary_dark"],
            borderwidth=1,
            relief="solid",
        )
        style.map(
            "Primary.TButton",
            background=[("pressed", COLORS["primary_dark"]), ("active", COLORS["primary_dark"])],
            foreground=[("pressed", COLORS["white"]), ("active", COLORS["white"])],
        )
        style.configure(
            "TEntry",
            padding=(9, 8),
            fieldbackground=COLORS["surface"],
            foreground=COLORS["text"],
            insertcolor=COLORS["text"],
            bordercolor=COLORS["border"],
            lightcolor=COLORS["border"],
            darkcolor=COLORS["border"],
            borderwidth=1,
            relief="solid",
        )
        style.map("TEntry", bordercolor=[("focus", COLORS["primary"])], lightcolor=[("focus", COLORS["primary"])])
        style.configure(
            "TCombobox",
            padding=(9, 8),
            fieldbackground=COLORS["surface"],
            foreground=COLORS["text"],
            background=COLORS["accent"],
            bordercolor=COLORS["border"],
            lightcolor=COLORS["border"],
            darkcolor=COLORS["border"],
            borderwidth=1,
            arrowsize=14,
        )
        style.map(
            "TCombobox",
            fieldbackground=[("readonly", COLORS["surface"]), ("focus", COLORS["surface"])],
            bordercolor=[("focus", COLORS["primary"])],
            lightcolor=[("focus", COLORS["primary"])],
        )

    def _build_shell(self):
        self.columnconfigure(0, weight=0)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        self.sidebar = tk.Frame(self, bg=COLORS["nav"], width=225)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        tk.Label(self.sidebar, text="SMART PHYSICS", bg=COLORS["nav"], fg=COLORS["nav_brand"], font=FONTS["body_bold"]).pack(anchor="w", padx=22, pady=(26, 4))
        tk.Label(self.sidebar, text="Numerical Solver", bg=COLORS["nav"], fg=COLORS["white"], font=FONTS["brand"]).pack(anchor="w", padx=22, pady=(0, 25))

        self.nav_buttons = {}
        self._nav_button("Dashboard", self.show_home)
        self._nav_button("Physics Topics", self.show_topics)
        self._nav_button("Unit Converter", self.show_converter)
        self._nav_button("Formula Library", self.show_reference)
        self._nav_button("Practice Quiz", self.show_quiz)
        self._nav_button("Scientific Notation", self.show_scientific_notation)
        self._nav_button("About Project", self.show_about)
        tk.Frame(self.sidebar, bg=COLORS["nav_divider"], height=1).pack(fill="x", padx=18, pady=16)
        self._nav_button("Exit", self._exit)
        tk.Label(self.sidebar, text="SI units  |  Step by step", bg=COLORS["nav"], fg=COLORS["nav_muted"], font=FONTS["small"]).pack(side="bottom", anchor="w", padx=20, pady=18)

        self.main_area = ttk.Frame(self, padding=(26, 20))
        self.main_area.grid(row=0, column=1, sticky="nsew")
        self.main_area.rowconfigure(1, weight=1)
        self.main_area.columnconfigure(0, weight=1)
        header = ttk.Frame(self.main_area)
        header.grid(row=0, column=0, sticky="ew", pady=(0, 15))
        header.columnconfigure(0, weight=1)
        ttk.Label(header, text="Smart Physics Numerical Solver", style="Title.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(header, text="Learn Physics Through Step-by-Step Calculations", foreground=COLORS["muted"]).grid(row=1, column=0, sticky="w", pady=(3, 0))
        self.content = ttk.Frame(self.main_area)
        self.content.grid(row=1, column=0, sticky="nsew")
        self.content.rowconfigure(0, weight=1)
        self.content.columnconfigure(0, weight=1)

    def _nav_button(self, label, command):
        button = tk.Button(
            self.sidebar,
            text=label,
            command=command,
            anchor="w",
            relief="flat",
            bd=0,
            bg=COLORS["nav"],
            fg=COLORS["nav_text"],
            activebackground=COLORS["nav_selected"],
            activeforeground=COLORS["white"],
            font=FONTS["button"],
            padx=20,
            pady=11,
            cursor="hand2",
        )
        button.pack(fill="x", padx=10, pady=2)
        self.nav_buttons[label] = button

    def _select_nav(self, selected):
        selected_label = CATEGORY_LABELS.get(selected, selected)
        for label, button in self.nav_buttons.items():
            active = label == selected_label
            button.configure(
                bg=COLORS["nav_selected"] if active else COLORS["nav"],
                fg=COLORS["white"] if active else COLORS["nav_text"],
                font=font(10, "bold" if active else "normal"),
                activebackground=COLORS["nav_selected"] if active else COLORS["nav_hover"],
            )

    def _clear_content(self):
        # Reset the active page before drawing the next one.
        self.unbind_all("<MouseWheel>")
        for child in self.content.winfo_children():
            child.destroy()

    def _make_topic_cards(self, parent):
        for column in range(3):
            parent.columnconfigure(column, weight=1, uniform="topic-card")
        for index, (category, label) in enumerate(CATEGORY_LABELS.items()):
            row, column = divmod(index, 3)
            card = ttk.Frame(parent, style="Card.TFrame", padding=16)
            card.grid(row=row, column=column, sticky="nsew", padx=7, pady=7)
            ttk.Label(card, text=label, style="CardTitle.TLabel", wraplength=215).pack(anchor="w")
            ttk.Label(card, text=CATEGORY_DESCRIPTIONS[category], style="Muted.TLabel", wraplength=220, justify="left").pack(anchor="w", fill="x", expand=True, pady=(9, 13))
            ttk.Button(card, text="Choose topic", command=lambda selected=category: self.show_category(selected)).pack(anchor="w")
        parent.rowconfigure(0, weight=1)
        parent.rowconfigure(1, weight=1)

    def show_home(self):
        self.formula = None
        self._select_nav("Dashboard")
        self._clear_content()
        page = ttk.Frame(self.content)
        page.grid(row=0, column=0, sticky="nsew")
        page.columnconfigure(0, weight=1)
        intro = ttk.Frame(page, style="Card.TFrame", padding=(22, 17))
        intro.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        ttk.Label(intro, text="Welcome to Smart Physics", style="Heading.TLabel").pack(anchor="w")
        ttk.Label(
            intro,
            text="Explore the ideas behind Physics, solve numerical questions step by step, and build confidence as you learn.",
            style="Muted.TLabel",
            wraplength=850,
            justify="left",
        ).pack(anchor="w", pady=(5, 0))

        grid = ttk.Frame(page)
        grid.grid(row=1, column=0, sticky="nsew")
        self._make_topic_cards(grid)

        how = ttk.Frame(page, style="Card.TFrame", padding=(16, 12))
        how.grid(row=2, column=0, sticky="ew", pady=(8, 0))
        ttk.Label(how, text="How it works", style="Section.TLabel").pack(anchor="w")
        ttk.Label(
            how,
            text="1. Choose a Physics topic.   2. Select the quantity to find.   3. Enter known values in SI units.   4. Review each step.",
            style="Muted.TLabel",
            wraplength=850,
            justify="left",
        ).pack(anchor="w", pady=(4, 0))

        footer = ttk.Frame(page)
        footer.grid(row=3, column=0, sticky="ew", pady=(8, 0))
        ttk.Label(footer, text=f"Gravitational calculations use g = {GRAVITY} m/s².").pack(side="left", anchor="w")
        ttk.Button(footer, text="Start Solving", style="Primary.TButton", command=self.show_topics).pack(side="right")

    def show_topics(self):
        self.formula = None
        self._select_nav("Physics Topics")
        self._clear_content()
        page = ttk.Frame(self.content)
        page.grid(row=0, column=0, sticky="nsew")
        page.columnconfigure(0, weight=1)
        page.rowconfigure(1, weight=1)
        header = ttk.Frame(page, style="Card.TFrame", padding=18)
        header.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        ttk.Label(header, text="Choose a topic", style="Heading.TLabel").pack(anchor="w")
        ttk.Label(header, text="Pick the Physics area you are studying.", style="Muted.TLabel").pack(anchor="w", pady=(4, 0))
        grid = ttk.Frame(page)
        grid.grid(row=1, column=0, sticky="nsew")
        self._make_topic_cards(grid)
        ttk.Button(page, text="Home", command=self.show_home).grid(row=2, column=0, sticky="w", pady=(8, 0))

    def show_category(self, category, formula_key=None):
        if category not in CATEGORIES:
            return
        self._select_nav("Physics Topics")
        self._clear_content()
        formulas = [item for item in FORMULAS if item.category == category]

        viewport = ttk.Frame(self.content)
        viewport.grid(row=0, column=0, sticky="nsew")
        viewport.rowconfigure(0, weight=1)
        viewport.columnconfigure(0, weight=1)
        scroll_canvas = tk.Canvas(
            viewport,
            bg=COLORS["background"],
            highlightthickness=0,
            borderwidth=0,
        )
        scroll_canvas.grid(row=0, column=0, sticky="nsew")
        page = ttk.Frame(scroll_canvas)
        page_window = scroll_canvas.create_window(0, 0, window=page, anchor="nw")
        scroll_bar = ttk.Scrollbar(viewport, orient="vertical", command=scroll_canvas.yview)
        scroll_bar.grid(row=0, column=1, sticky="ns")
        scroll_canvas.configure(yscrollcommand=scroll_bar.set)
        page.bind(
            "<Configure>",
            lambda _event: scroll_canvas.configure(scrollregion=scroll_canvas.bbox("all")),
        )
        scroll_canvas.bind(
            "<Configure>",
            lambda event: scroll_canvas.itemconfigure(page_window, width=event.width),
        )
        scroll_canvas.bind_all(
            "<MouseWheel>",
            lambda event: scroll_canvas.yview_scroll(int(-event.delta / 120), "units")
            if scroll_canvas.winfo_exists()
            else None,
        )
        page.columnconfigure(0, weight=1)
        page.rowconfigure(2, weight=1)

        navigation = ttk.Frame(page)
        navigation.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        ttk.Button(navigation, text="Home", command=self.show_home).pack(side="left")
        ttk.Button(navigation, text="Back to Topics", command=self.show_topics).pack(side="left", padx=(8, 0))
        ttk.Label(navigation, text=CATEGORY_DESCRIPTIONS[category]).pack(side="right", padx=8)

        formula_card = ttk.Frame(page, style="Card.TFrame", padding=16)
        formula_card.grid(row=1, column=0, sticky="ew", pady=(0, 10))
        formula_card.columnconfigure(0, weight=1)
        ttk.Label(formula_card, text="A. Choose what to find", style="Section.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(
            formula_card,
            text="Choose the quantity you need to calculate.",
            style="Muted.TLabel",
        ).grid(row=1, column=0, sticky="w", pady=(4, 0))
        self.formula_var = tk.StringVar()
        self.formula_combo = ttk.Combobox(formula_card, state="readonly", textvariable=self.formula_var, values=[item.name for item in formulas], width=36)
        self.formula_combo.grid(row=2, column=0, sticky="ew", pady=(7, 8))
        self.formula_combo.bind("<<ComboboxSelected>>", self._on_formula_selected)
        self.formula_by_name = {item.name: item for item in formulas}
        self.formula_description = ttk.Label(formula_card, text="", style="Muted.TLabel", wraplength=800, justify="left")
        self.formula_description.grid(row=3, column=0, sticky="w")

        body = ttk.Frame(page)
        body.grid(row=2, column=0, sticky="nsew")
        body.columnconfigure(0, weight=1, uniform="solver")
        body.columnconfigure(1, weight=1, uniform="solver")
        body.rowconfigure(0, weight=1)

        input_card = ttk.Frame(body, style="Card.TFrame", padding=16)
        input_card.grid(row=0, column=0, sticky="nsew", padx=(0, 7))
        input_card.columnconfigure(0, weight=1)
        ttk.Label(input_card, text="B. Enter Your Values", style="Section.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(input_card, text="Fill in the known values. Units and examples are shown for each one.", style="Muted.TLabel", wraplength=400).grid(row=1, column=0, sticky="w", pady=(4, 10))
        self.fields_frame = ttk.Frame(input_card, style="Panel.TFrame")
        self.fields_frame.grid(row=2, column=0, sticky="new")
        self.fields_frame.columnconfigure(1, weight=1)
        ttk.Label(input_card, text="C. Solve", style="Section.TLabel").grid(row=3, column=0, sticky="w", pady=(16, 6))
        controls = ttk.Frame(input_card, style="Panel.TFrame")
        controls.grid(row=4, column=0, sticky="ew")
        controls.columnconfigure(0, weight=1)
        controls.columnconfigure(1, weight=1)
        ttk.Button(controls, text="Calculate Answer", style="Primary.TButton", command=self.calculate).grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 7))
        ttk.Button(controls, text="Try Example", command=self.load_example).grid(row=1, column=0, sticky="ew", padx=(0, 4), pady=3)
        ttk.Button(controls, text="Clear Inputs", command=self.clear).grid(row=1, column=1, sticky="ew", padx=(4, 0), pady=3)
        ttk.Button(controls, text="Formula Information", command=self.show_formula_information).grid(row=2, column=0, columnspan=2, sticky="ew", pady=3)

        result_card = ttk.Frame(body, style="Card.TFrame", padding=16)
        result_card.grid(row=0, column=1, sticky="nsew", padx=(7, 0))
        result_card.rowconfigure(1, weight=1)
        result_card.columnconfigure(0, weight=1)
        ttk.Label(result_card, text="D. View Your Solution", style="Section.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 8))
        self.result_text = tk.Text(
            result_card,
            wrap="word",
            height=18,
            relief="flat",
            bd=0,
            padx=12,
            pady=12,
            bg=COLORS["text_surface"],
            fg=COLORS["text"],
            font=FONTS["body"],
            state="disabled",
        )
        self.result_text.grid(row=1, column=0, sticky="nsew")
        scrollbar = ttk.Scrollbar(result_card, orient="vertical", command=self.result_text.yview)
        scrollbar.grid(row=1, column=1, sticky="ns")
        self.result_text.configure(yscrollcommand=scrollbar.set)
        self.result_text.tag_configure("step", font=FONTS["body_bold"], foreground=COLORS["primary"])
        self.answer_card = ttk.Frame(result_card, style="Answer.TFrame", padding=(13, 10))
        self.answer_card.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(10, 0))
        ttk.Label(self.answer_card, text="FINAL ANSWER", style="AnswerCaption.TLabel").pack(anchor="w")
        self.answer_value = ttk.Label(self.answer_card, text="", style="AnswerValue.TLabel", wraplength=420)
        self.answer_value.pack(anchor="w", pady=(3, 0))
        self.input_card = input_card
        self.result_card = result_card
        body.bind("<Configure>", self._responsive_solver)
        self._write_result("Choose a formula, enter the values you know, and select Calculate Answer. Your solution will appear here.")

        selected_index = next(
            (index for index, item in enumerate(formulas) if item.key == formula_key),
            0,
        )
        self.formula_combo.current(selected_index)
        self._on_formula_selected()

    def _responsive_solver(self, event):
        body = event.widget
        if not hasattr(self, "input_card") or not self.input_card.winfo_exists():
            return
        if body.winfo_width() < 760:
            self.input_card.grid_configure(row=0, column=0, padx=0, pady=(0, 10))
            self.result_card.grid_configure(row=1, column=0, padx=0, pady=0)
            body.columnconfigure(0, weight=1, uniform="")
            body.columnconfigure(1, weight=0, uniform="", minsize=0)
            body.rowconfigure(0, weight=0)
            body.rowconfigure(1, weight=1)
        else:
            self.input_card.grid_configure(row=0, column=0, padx=(0, 7), pady=0)
            self.result_card.grid_configure(row=0, column=1, padx=(7, 0), pady=0)
            body.columnconfigure(0, weight=1, uniform="solver")
            body.columnconfigure(1, weight=1, uniform="solver")
            body.rowconfigure(0, weight=1)
            body.rowconfigure(1, weight=0)

    def _on_formula_selected(self, _event=None):
        self.formula = self.formula_by_name.get(self.formula_var.get())
        for child in self.fields_frame.winfo_children():
            child.destroy()
        self.input_vars.clear()
        if not self.formula:
            return
        description = f"Formula: {self.formula.equation}  |  Find: {self.formula.target.name} ({self.formula.target.unit}). {self.formula.description}"
        self.formula_description.configure(text=description)

        for index, variable in enumerate(self.formula.inputs):
            example = format_number(self.formula.example[index])
            label = ttk.Frame(self.fields_frame, style="Panel.TFrame")
            label.grid(row=index, column=0, sticky="w", pady=7, padx=(0, 8))
            ttk.Label(label, text=f"{variable.name} ({variable.symbol})", style="Card.TLabel", font=FONTS["body_bold"]).pack(anchor="w")
            ttk.Label(label, text=variable.meaning, style="Muted.TLabel", wraplength=155).pack(anchor="w", pady=(2, 0))

            entry_var = tk.StringVar()
            entry = ttk.Entry(self.fields_frame, textvariable=entry_var)
            entry.grid(row=index, column=1, sticky="ew", pady=7)
            unit_hint = ttk.Frame(self.fields_frame, style="Panel.TFrame")
            unit_hint.grid(row=index, column=2, sticky="w", padx=(8, 0), pady=7)
            ttk.Label(unit_hint, text=variable.unit, style="Card.TLabel", font=font(9, "bold")).pack(anchor="w")
            ttk.Label(unit_hint, text=f"Example: {example}", style="Muted.TLabel").pack(anchor="w", pady=(2, 0))
            self.input_vars[variable.symbol] = entry_var
        self.clear_result()

    def _write_result(self, text, answer=None):
        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", "end")
        for line in text.splitlines(keepends=True):
            if line.startswith(
                (
                    "1. Given",
                    "2. Required",
                    "3. Formula",
                    "4. Put Values",
                    "5. Calculation",
                    "6. Final Answer",
                )
            ):
                self.result_text.insert("end", line, "step")
            else:
                self.result_text.insert("end", line)
        self.result_text.configure(state="disabled")
        if answer is not None:
            self.answer_value.configure(text=answer)
            self.answer_card.grid()
        else:
            self.answer_card.grid_remove()

    def _friendly_error(self, error):
        message = str(error)
        lowered = message.lower()
        for variable in self.formula.inputs:
            name = variable.name.lower()
            if f"enter a value for {name}" in lowered:
                return f"Please enter the {name}."
            if f"{name} must be a number" in lowered or f"{name} must be a finite number" in lowered:
                return f"Please enter a valid number for {name}."
            if f"{name} cannot be zero" in lowered:
                if self.formula.key == "speed":
                    return "Time cannot be zero when calculating speed."
                return f"{variable.name} cannot be zero for this calculation. Please check your values and try again."
            if f"{name} cannot be negative" in lowered or f"{name} must be greater than zero" in lowered:
                return f"Please check the {name}. It must be a positive value."
        return "Please check your values and try again."

    def calculate(self):
        if not self.formula:
            return
        try:
            solution = solve(self.formula.key, {key: variable.get() for key, variable in self.input_vars.items()})
        except PhysicsInputError as error:
            self._write_result("No answer was calculated. Please check the values and try again.")
            messagebox.showwarning("Please check your values", self._friendly_error(error), parent=self)
            return

        formula = solution["formula"]
        answer = f"{formula.target.name} = {format_number(solution['result'])} {formula.target.unit}"
        result = self._format_solution(solution)
        self._write_result(result, answer)

    @staticmethod
    def _format_solution(solution):
        formula = solution["formula"]
        answer = f"{formula.target.name} = {format_number(solution['result'])} {formula.target.unit}"
        return (
            f"1. Given\n{solution['given']}\n\n"
            f"2. Required\n{formula.target.name} ({formula.target.symbol}) = ? {formula.target.unit}\n\n"
            f"3. Formula\n{formula.equation}\n\n"
            f"4. Put Values\n{solution['substitution']}\n\n"
            f"5. Calculation\n{solution['calculation']}\n\n"
            f"6. Final Answer\n{answer}\n{solution['explanation']}"
        )

    def load_example(self):
        if not self.formula:
            return
        for variable, value in zip(self.formula.inputs, self.formula.example):
            self.input_vars[variable.symbol].set(format_number(value))
        self._write_result("Example values are ready. Review them, then choose Calculate Answer to see the full solution.")

    def show_formula_information(self):
        if not self.formula:
            return
        details = [self.formula.name, "", f"Formula: {self.formula.equation}", "", "What the values mean:"]
        for variable in (*self.formula.inputs, self.formula.target):
            details.append(f"{variable.name} ({variable.symbol}), in {variable.unit}: {variable.meaning}.")
        details.extend(("", f"In simple terms: {self.formula.description}"))
        if self.formula.key in {"weight", "potential_energy"}:
            details.append(f"Use g = {GRAVITY} m/s² for gravity.")
        messagebox.showinfo("Formula Information", "\n".join(details), parent=self)

    def clear(self):
        for variable in self.input_vars.values():
            variable.set("")
        self.clear_result()

    def clear_result(self):
        if hasattr(self, "result_text") and self.result_text.winfo_exists():
            self._write_result("Your solution will appear here. Try an example or enter your own values, then select Calculate Answer.")

    def show_reference(self):
        self._select_nav("Formula Library")
        self._clear_content()
        page = ttk.Frame(self.content)
        page.grid(row=0, column=0, sticky="nsew")
        page.columnconfigure(0, weight=1)
        page.rowconfigure(1, weight=1)
        header = ttk.Frame(page, style="Card.TFrame", padding=18)
        header.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        ttk.Label(header, text="Formula Library", style="Heading.TLabel").pack(anchor="w")
        ttk.Label(
            header,
            text="Browse equations by Physics topic. Choose a formula to see its variables, SI units, and explanation.",
            style="Muted.TLabel",
            wraplength=850,
        ).pack(anchor="w", pady=(4, 0))

        body = ttk.Frame(page, style="Card.TFrame", padding=18)
        body.grid(row=1, column=0, sticky="nsew")
        body.columnconfigure(0, weight=1)
        body.rowconfigure(1, weight=1)
        self.library_var = tk.StringVar()
        self.library_combo = ttk.Combobox(
            body,
            textvariable=self.library_var,
            state="readonly",
            values=[f"{formula.category} — {formula.name}" for formula in FORMULAS],
        )
        self.library_combo.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        self.library_combo.bind("<<ComboboxSelected>>", self._show_library_formula)
        self.library_detail = ttk.Frame(body, style="Panel.TFrame", padding=12)
        self.library_detail.grid(row=1, column=0, sticky="new")
        self.library_detail.columnconfigure(0, weight=1)
        self.library_text = ttk.Label(
            self.library_detail,
            text="",
            style="Muted.TLabel",
            wraplength=850,
            justify="left",
        )
        self.library_text.grid(row=0, column=0, sticky="ew")
        self.library_open_button = ttk.Button(
            self.library_detail,
            text="Open this formula in the solver",
            style="Primary.TButton",
            command=self._open_library_formula,
        )
        self.library_open_button.grid(row=1, column=0, sticky="w", pady=(14, 0))
        self.library_combo.current(0)
        self._show_library_formula()

    def _show_library_formula(self, _event=None):
        index = self.library_combo.current()
        if index < 0:
            return
        self.library_formula = FORMULAS[index]
        formula = self.library_formula
        details = [
            f"{formula.name}  ·  {formula.category}",
            "",
            f"Expression: {formula.equation}",
            "",
            "Variables and SI units:",
        ]
        for variable in (*formula.inputs, formula.target):
            details.append(
                f"{variable.name} ({variable.symbol}) — {variable.unit}: {variable.meaning}."
            )
        details.extend(("", f"Explanation: {formula.description}"))
        self.library_text.configure(text="\n".join(details))

    def _open_library_formula(self):
        formula = getattr(self, "library_formula", None)
        if formula:
            self.show_category(formula.category, formula.key)

    def show_converter(self):
        self._select_nav("Unit Converter")
        self._clear_content()
        page = ttk.Frame(self.content)
        page.grid(row=0, column=0, sticky="nsew")
        page.columnconfigure(0, weight=1)
        page.rowconfigure(1, weight=1)
        header = ttk.Frame(page, style="Card.TFrame", padding=18)
        header.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        ttk.Label(header, text="Unit Converter", style="Heading.TLabel").pack(anchor="w")
        ttk.Label(
            header,
            text="Convert common Physics measurements with clear units and accurate conversion rules.",
            style="Muted.TLabel",
            wraplength=850,
        ).pack(anchor="w", pady=(4, 0))

        card = ttk.Frame(page, style="Card.TFrame", padding=20)
        card.grid(row=1, column=0, sticky="new")
        card.columnconfigure(1, weight=1)
        ttk.Label(card, text="Choose a conversion", style="Section.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 10)
        )
        self.conversion_var = tk.StringVar()
        self.conversion_combo = ttk.Combobox(
            card,
            textvariable=self.conversion_var,
            state="readonly",
            values=[item.label for item in CONVERSIONS],
        )
        self.conversion_combo.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 14))
        self.conversion_combo.current(0)
        ttk.Label(card, text="Value", style="Card.TLabel").grid(row=2, column=0, sticky="w", padx=(0, 18))
        self.conversion_input = tk.StringVar()
        self.conversion_entry = ttk.Entry(card, textvariable=self.conversion_input)
        self.conversion_entry.grid(row=2, column=1, sticky="ew")
        self.conversion_entry.bind("<Return>", lambda _event: self.convert_units())
        self.conversion_button = ttk.Button(
            card,
            text="Convert",
            style="Primary.TButton",
            command=self.convert_units,
        )
        self.conversion_button.grid(row=3, column=1, sticky="e", pady=(12, 0))
        self.conversion_result = ttk.Label(
            card,
            text="Enter a value to see the converted result.",
            style="Muted.TLabel",
            wraplength=700,
        )
        self.conversion_result.grid(row=4, column=0, columnspan=2, sticky="w", pady=(18, 0))
        self.conversion_input.trace_add("write", self._convert_units_automatically)
        self.conversion_combo.bind("<<ComboboxSelected>>", self._convert_units_automatically)

    def convert_units(self):
        conversion = CONVERSION_BY_LABEL.get(self.conversion_var.get())
        if conversion is None:
            self.conversion_result.configure(text="Choose a conversion, then try again.")
            return
        try:
            converted = convert_value(self.conversion_input.get(), conversion)
        except ValueError as error:
            self.conversion_result.configure(text=f"{error} Please check your input and try again.")
            return
        original = self.conversion_input.get().strip()
        self.conversion_result.configure(
            text=f"{original} {conversion.display_source} = {format_number(converted)} {conversion.display_target}"
        )

    def _convert_units_automatically(self, *_args):
        self.convert_units()

    def show_scientific_notation(self):
        self._select_nav("Scientific Notation")
        self._clear_content()
        page = ttk.Frame(self.content)
        page.grid(row=0, column=0, sticky="nsew")
        page.columnconfigure(0, weight=1)
        header = ttk.Frame(page, style="Card.TFrame", padding=18)
        header.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        ttk.Label(header, text="Scientific Notation", style="Heading.TLabel").pack(anchor="w")
        ttk.Label(
            header,
            text="Enter a number to see it in ordinary and scientific notation. Scientific notation writes a number as a value times a power of ten.",
            style="Muted.TLabel",
            wraplength=850,
        ).pack(anchor="w", pady=(4, 0))
        card = ttk.Frame(page, style="Card.TFrame", padding=20)
        card.grid(row=1, column=0, sticky="new")
        card.columnconfigure(1, weight=1)
        ttk.Label(card, text="Number", style="Section.TLabel").grid(row=0, column=0, sticky="w", padx=(0, 12))
        self.scientific_input = tk.StringVar()
        ttk.Entry(card, textvariable=self.scientific_input).grid(row=0, column=1, sticky="ew")
        ttk.Button(card, text="Try example", command=lambda: self.scientific_input.set("0.00042")).grid(
            row=0, column=2, padx=(8, 0)
        )
        self.scientific_result = ttk.Label(
            card,
            text="Enter a number to see both forms.",
            style="Muted.TLabel",
            wraplength=700,
            justify="left",
        )
        self.scientific_result.grid(row=1, column=0, columnspan=3, sticky="w", pady=(16, 0))
        self.scientific_input.trace_add("write", self._update_scientific_result)

    def _update_scientific_result(self, *_args):
        raw_value = self.scientific_input.get().strip()
        if not raw_value:
            self.scientific_result.configure(text="Enter a number to see both forms.")
            return
        try:
            standard, scientific = scientific_notation(raw_value)
        except ValueError as error:
            self.scientific_result.configure(text=str(error))
            return
        self.scientific_result.configure(
            text=f"Ordinary form: {standard}\nScientific notation: {scientific}"
        )

    def show_quiz(self):
        self._select_nav("Practice Quiz")
        self._clear_content()
        page = ttk.Frame(self.content)
        page.grid(row=0, column=0, sticky="nsew")
        page.columnconfigure(0, weight=1)
        page.rowconfigure(1, weight=1)
        header = ttk.Frame(page, style="Card.TFrame", padding=18)
        header.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        ttk.Label(header, text="Practice Quiz", style="Heading.TLabel").pack(anchor="w")
        ttk.Label(
            header,
            text="Practice offline with short Physics questions. Choose a level, answer each question, and review the explanations.",
            style="Muted.TLabel",
            wraplength=850,
        ).pack(anchor="w", pady=(4, 0))

        self.quiz_card = ttk.Frame(page, style="Card.TFrame", padding=20)
        self.quiz_card.grid(row=1, column=0, sticky="nsew")
        self.quiz_card.columnconfigure(0, weight=1)
        ttk.Label(self.quiz_card, text="Difficulty", style="Section.TLabel").grid(row=0, column=0, sticky="w")
        self.quiz_level_var = tk.StringVar(value="Beginner")
        self.quiz_level_combo = ttk.Combobox(
            self.quiz_card,
            textvariable=self.quiz_level_var,
            state="readonly",
            values=tuple(QUIZ_QUESTIONS),
            width=20,
        )
        self.quiz_level_combo.grid(row=1, column=0, sticky="w", pady=(6, 14))
        self.quiz_level_combo.bind("<<ComboboxSelected>>", self._restart_quiz)
        self.quiz_question_label = ttk.Label(
            self.quiz_card,
            text="",
            style="Section.TLabel",
            wraplength=800,
            justify="left",
        )
        self.quiz_question_label.grid(row=2, column=0, sticky="w", pady=(4, 10))
        self.quiz_options_frame = ttk.Frame(self.quiz_card, style="Panel.TFrame")
        self.quiz_options_frame.grid(row=3, column=0, sticky="ew")
        self.quiz_options_frame.columnconfigure(0, weight=1)
        self.quiz_feedback = ttk.Label(
            self.quiz_card,
            text="",
            style="Muted.TLabel",
            wraplength=800,
            justify="left",
        )
        self.quiz_feedback.grid(row=4, column=0, sticky="w", pady=(12, 0))
        self.quiz_action = ttk.Button(
            self.quiz_card,
            text="Check Answer",
            style="Primary.TButton",
            command=self._check_quiz_answer,
        )
        self.quiz_action.grid(row=5, column=0, sticky="w", pady=(16, 0))
        self._restart_quiz()

    def _restart_quiz(self, _event=None):
        self.quiz_answers = [None] * len(QUIZ_QUESTIONS[self.quiz_level_var.get()])
        self.quiz_index = 0
        self.quiz_submitted = False
        self._render_quiz_question()

    def _render_quiz_question(self):
        question = QUIZ_QUESTIONS[self.quiz_level_var.get()][self.quiz_index]
        self.quiz_question_label.configure(
            text=f"Question {self.quiz_index + 1} of {len(self.quiz_answers)}\n{question['question']}"
        )
        for child in self.quiz_options_frame.winfo_children():
            child.destroy()
        self.quiz_answer_var = tk.StringVar(value="")
        for index, option in enumerate(question["options"]):
            ttk.Radiobutton(
                self.quiz_options_frame,
                text=option,
                value=str(index),
                variable=self.quiz_answer_var,
            ).grid(row=index, column=0, sticky="w", padx=10, pady=5)
        self.quiz_feedback.configure(text="")
        self.quiz_action.configure(text="Check Answer", command=self._check_quiz_answer)
        self.quiz_submitted = False

    def _check_quiz_answer(self):
        if self.quiz_submitted:
            if self.quiz_index < len(self.quiz_answers) - 1:
                self.quiz_index += 1
                self._render_quiz_question()
            else:
                self._finish_quiz()
            return
        selected = self.quiz_answer_var.get()
        if not selected:
            self.quiz_feedback.configure(text="Choose an answer before continuing.")
            return
        selected_index = int(selected)
        self.quiz_answers[self.quiz_index] = selected_index
        question = QUIZ_QUESTIONS[self.quiz_level_var.get()][self.quiz_index]
        correct = selected_index == question["answer"]
        heading = "That’s correct!" if correct else f"Not quite. The correct answer is {question['options'][question['answer']]}."
        self.quiz_feedback.configure(text=f"{heading}\n{question['explanation']}")
        self.quiz_action.configure(
            text="Next Question" if self.quiz_index < len(self.quiz_answers) - 1 else "See Results"
        )
        self.quiz_submitted = True

    def _finish_quiz(self):
        result = score_quiz(self.quiz_answers, self.quiz_level_var.get())
        self.quiz_question_label.configure(
            text=f"Quiz complete — you scored {result['score']} out of {result['total']}."
        )
        for child in self.quiz_options_frame.winfo_children():
            child.destroy()
        review = []
        for index, (question, feedback) in enumerate(
            zip(QUIZ_QUESTIONS[self.quiz_level_var.get()], result["feedback"]), start=1
        ):
            status = "Correct" if feedback["correct"] else "Review"
            correct_option = question["options"][feedback["correct_index"]]
            review.append(f"{index}. {status}: {correct_option} — {feedback['explanation']}")
        self.quiz_feedback.configure(text="\n\n".join(review))
        self.quiz_action.configure(text="Restart Quiz", command=self._restart_quiz)
        self.quiz_action.focus_set()

    def show_about(self):
        self._select_nav("About Project")
        self._clear_content()
        page = ttk.Frame(self.content)
        page.grid(row=0, column=0, sticky="nsew")
        page.columnconfigure(0, weight=1)
        card = ttk.Frame(page, style="Card.TFrame", padding=22)
        card.grid(row=0, column=0, sticky="new")
        ttk.Label(card, text=f"About {APP_NAME}", style="Heading.TLabel").pack(anchor="w")
        ttk.Label(
            card,
            text=(
                f"Application: {APP_NAME}\n"
                f"Version: {APP_VERSION}\n"
                f"Developer: {DEVELOPER_NAME}\n"
                f"Developed by {DEVELOPER_DISPLAY_NAME}\n\n"
                f"Purpose: {APPLICATION_PURPOSE}"
            ),
            style="Muted.TLabel",
            wraplength=850,
            justify="left",
        ).pack(anchor="w", pady=(10, 14))
        ttk.Label(card, text="Topics included", style="Section.TLabel").pack(anchor="w")
        ttk.Label(
            card,
            text="Motion · Force · Work and Energy · Electricity · Density and Pressure",
            style="Muted.TLabel",
            wraplength=850,
        ).pack(anchor="w", pady=(5, 14))
        ttk.Label(
            card,
            text=f"All solver inputs use SI units. Gravitational calculations use g = {GRAVITY} m/s².",
            style="Muted.TLabel",
        ).pack(anchor="w", pady=(0, 14))
        ttk.Label(card, text="Technologies used", style="Section.TLabel").pack(anchor="w")
        ttk.Label(
            card,
            text=TECHNOLOGIES,
            style="Muted.TLabel",
        ).pack(anchor="w", pady=(5, 0))

    def _exit(self):
        if messagebox.askyesno("Exit", "Close Smart Physics Numerical Solver?", parent=self):
            self.destroy()


if __name__ == "__main__":
    PhysicsSolverApp().mainloop()
