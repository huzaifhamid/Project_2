import tkinter as tk
from tkinter import ttk, messagebox
import math
import datetime

#  COLOR THEME
BG        = "#1e1e2e"   
PANEL     = "#2a2a3d"
ACCENT    = "#7c6af7" 
ACCENT2   = "#f97316"   
TEXT      = "#e2e8f0"
SUBTEXT   = "#94a3b8"
BTN_NUM   = "#2d2d42"
BTN_OP    = "#3b3260"
BTN_EQ    = "#7c6af7"
BTN_CLR   = "#f97316"
ENTRY_BG  = "#13131f"
FONT_DISP = ("Consolas", 22, "bold")
FONT_BTN  = ("Segoe UI", 13, "bold")
FONT_SM   = ("Segoe UI", 10)
FONT_TAB  = ("Segoe UI", 10, "bold")

def make_btn(parent, text, bg, fg=TEXT, cmd=None, colspan=1, font=FONT_BTN, padx=4, pady=4):
    b = tk.Button(parent, text=text, bg=bg, fg=fg, font=font,
                  activebackground=ACCENT, activeforeground="white",
                  relief="flat", bd=0, cursor="hand2", command=cmd)
    return b

#  MAIN APP
class CalcApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Smart Calculator")
        self.configure(bg=BG)
        self.resizable(False, False)

        # ── Tab bar ──
        tab_frame = tk.Frame(self, bg=PANEL)
        tab_frame.pack(fill="x")

        self.tabs = ["Standard", "Scientific", "Unit Conv.", "Age Calc", "Currency"]
        self.tab_btns = []
        self.active_tab = tk.IntVar(value=0)

        for i, name in enumerate(self.tabs):
            b = tk.Button(tab_frame, text=name, bg=PANEL, fg=SUBTEXT,
                          font=FONT_TAB, relief="flat", bd=0, padx=10, pady=8,
                          cursor="hand2",
                          command=lambda idx=i: self.switch_tab(idx))
            b.pack(side="left")
            self.tab_btns.append(b)

        # ── Content area ──
        self.content = tk.Frame(self, bg=BG)
        self.content.pack(fill="both", expand=True, padx=12, pady=10)

        self.pages = []
        self.pages.append(StandardPage(self.content))
        self.pages.append(ScientificPage(self.content))
        self.pages.append(UnitPage(self.content))
        self.pages.append(AgePage(self.content))
        self.pages.append(CurrencyPage(self.content))

        self.switch_tab(0)

    def switch_tab(self, idx):
        for p in self.pages:
            p.pack_forget()
        self.pages[idx].pack(fill="both", expand=True)
        for i, b in enumerate(self.tab_btns):
            if i == idx:
                b.config(bg=ACCENT, fg="white")
            else:
                b.config(bg=PANEL, fg=SUBTEXT)
        self.active_tab.set(idx)

#  1. STANDARD CALCULATOR

class StandardPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG)
        self.expr = ""

        self.display_var = tk.StringVar(value="0")
        disp = tk.Entry(self, textvariable=self.display_var, font=FONT_DISP,
                        bg=ENTRY_BG, fg=TEXT, insertbackground=TEXT,
                        relief="flat", bd=8, justify="right", state="readonly")
        disp.pack(fill="x", pady=(0, 8))

        buttons = [
            ("C", BTN_CLR, self.clear),   ("⌫", BTN_OP,  self.backspace),
            ("%",  BTN_OP,  lambda: self.append("%")),  ("/", BTN_OP, lambda: self.append("/")),
            ("7",  BTN_NUM, lambda: self.append("7")),  ("8", BTN_NUM, lambda: self.append("8")),
            ("9",  BTN_NUM, lambda: self.append("9")),  ("*", BTN_OP,  lambda: self.append("*")),
            ("4",  BTN_NUM, lambda: self.append("4")),  ("5", BTN_NUM, lambda: self.append("5")),
            ("6",  BTN_NUM, lambda: self.append("6")),  ("-", BTN_OP,  lambda: self.append("-")),
            ("1",  BTN_NUM, lambda: self.append("1")),  ("2", BTN_NUM, lambda: self.append("2")),
            ("3",  BTN_NUM, lambda: self.append("3")),  ("+", BTN_OP,  lambda: self.append("+")),
            ("±",  BTN_NUM, self.negate),               ("0", BTN_NUM, lambda: self.append("0")),
            (".",  BTN_NUM, lambda: self.append(".")),   ("=", BTN_EQ,  self.calculate),
        ]

        grid = tk.Frame(self, bg=BG)
        grid.pack()
        cols = 4
        for idx, (label, color, cmd) in enumerate(buttons):
            r, c = divmod(idx, cols)
            b = tk.Button(grid, text=label, bg=color, fg=TEXT, font=FONT_BTN,
                          width=5, height=2, relief="flat", bd=0,
                          activebackground=ACCENT, activeforeground="white",
                          cursor="hand2", command=cmd)
            b.grid(row=r, column=c, padx=3, pady=3)

    def append(self, ch):
        if self.expr == "Error":
            self.expr = ""
        self.expr += ch
        self.display_var.set(self.expr)

    def clear(self):
        self.expr = ""
        self.display_var.set("0")

    def backspace(self):
        self.expr = self.expr[:-1]
        self.display_var.set(self.expr if self.expr else "0")

    def negate(self):
        try:
            val = float(eval(self.expr))
            self.expr = str(-val)
            self.display_var.set(self.expr)
        except:
            pass

    def calculate(self):
        try:
            result = eval(self.expr.replace("%", "/100"))
            result = int(result) if result == int(result) else round(result, 10)
            self.expr = str(result)
            self.display_var.set(self.expr)
        except:
            self.display_var.set("Error")
            self.expr = "Error"

#  2. SCIENTIFIC CALCULATOR
class ScientificPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG)
        self.expr = ""

        self.display_var = tk.StringVar(value="0")
        disp = tk.Entry(self, textvariable=self.display_var, font=FONT_DISP,
                        bg=ENTRY_BG, fg=TEXT, insertbackground=TEXT,
                        relief="flat", bd=8, justify="right", state="readonly")
        disp.pack(fill="x", pady=(0, 8))

        buttons = [
            ("sin",  BTN_OP,  lambda: self.func("sin")),
            ("cos",  BTN_OP,  lambda: self.func("cos")),
            ("tan",  BTN_OP,  lambda: self.func("tan")),
            ("log",  BTN_OP,  lambda: self.func("log")),
            ("√",    BTN_OP,  lambda: self.func("sqrt")),
            ("x²",   BTN_OP,  lambda: self.append("**2")),
            ("xʸ",   BTN_OP,  lambda: self.append("**")),
            ("π",    BTN_OP,  lambda: self.append(str(math.pi))),
            ("e",    BTN_OP,  lambda: self.append(str(math.e))),
            ("(",    BTN_OP,  lambda: self.append("(")),
            (")",    BTN_OP,  lambda: self.append(")")),
            ("C",    BTN_CLR, self.clear),
            ("7",    BTN_NUM, lambda: self.append("7")),
            ("8",    BTN_NUM, lambda: self.append("8")),
            ("9",    BTN_NUM, lambda: self.append("9")),
            ("/",    BTN_OP,  lambda: self.append("/")),
            ("4",    BTN_NUM, lambda: self.append("4")),
            ("5",    BTN_NUM, lambda: self.append("5")),
            ("6",    BTN_NUM, lambda: self.append("6")),
            ("*",    BTN_OP,  lambda: self.append("*")),
            ("1",    BTN_NUM, lambda: self.append("1")),
            ("2",    BTN_NUM, lambda: self.append("2")),
            ("3",    BTN_NUM, lambda: self.append("3")),
            ("-",    BTN_OP,  lambda: self.append("-")),
            ("0",    BTN_NUM, lambda: self.append("0")),
            (".",    BTN_NUM, lambda: self.append(".")),
            ("⌫",   BTN_OP,  self.backspace),
            ("+",    BTN_OP,  lambda: self.append("+")),
            ("=",    BTN_EQ,  self.calculate),
        ]

        grid = tk.Frame(self, bg=BG)
        grid.pack()
        cols = 4
        # first 3 rows are sci functions (12 buttons), rest are normal
        for idx, (label, color, cmd) in enumerate(buttons):
            r, c = divmod(idx, cols)
            w = 5 if idx >= 12 else 5
            b = tk.Button(grid, text=label, bg=color, fg=TEXT, font=FONT_BTN,
                          width=w, height=2, relief="flat", bd=0,
                          activebackground=ACCENT, activeforeground="white",
                          cursor="hand2", command=cmd)
            b.grid(row=r, column=c, padx=3, pady=3)


    def append(self, ch):
        if self.expr == "Error":
            self.expr = ""
        self.expr += ch
        self.display_var.set(self.expr)

    def func(self, name):
        try:
            val = float(eval(self.expr)) if self.expr else 0
            if name == "sqrt":
                result = math.sqrt(val)
            elif name == "log":
                result = math.log10(val)
            elif name == "sin":
                result = math.sin(math.radians(val))
            elif name == "cos":
                result = math.cos(math.radians(val))
            elif name == "tan":
                result = math.tan(math.radians(val))
            result = round(result, 10)
            self.expr = str(result)
            self.display_var.set(self.expr)
        except:
            self.display_var.set("Error")
            self.expr = "Error"

    def clear(self):
        self.expr = ""
        self.display_var.set("0")

    def backspace(self):
        self.expr = self.expr[:-1]
        self.display_var.set(self.expr if self.expr else "0")

    def calculate(self):
        try:
            result = eval(self.expr)
            result = int(result) if result == int(result) else round(result, 10)
            self.expr = str(result)
            self.display_var.set(self.expr)
        except:
            self.display_var.set("Error")
            self.expr = "Error"

#  3. UNIT CONVERTER
UNIT_CATEGORIES = {
    "Length": {
        "units": ["Meter", "Kilometer", "Mile", "Foot", "Inch", "Centimeter", "Yard"],
        "to_base": {"Meter":1, "Kilometer":1000, "Mile":1609.34,
                    "Foot":0.3048, "Inch":0.0254, "Centimeter":0.01, "Yard":0.9144}
    },
    "Weight": {
        "units": ["Kilogram", "Gram", "Pound", "Ounce", "Tonne"],
        "to_base": {"Kilogram":1, "Gram":0.001, "Pound":0.453592,
                    "Ounce":0.0283495, "Tonne":1000}
    },
    "Temperature": {
        "units": ["Celsius", "Fahrenheit", "Kelvin"],
        "to_base": {}   # handled specially
    },
    "Speed": {
        "units": ["m/s", "km/h", "mph", "knot"],
        "to_base": {"m/s":1, "km/h":1/3.6, "mph":0.44704, "knot":0.514444}
    },
    "Area": {
        "units": ["m²", "km²", "ft²", "acre", "hectare"],
        "to_base": {"m²":1, "km²":1e6, "ft²":0.092903, "acre":4046.86, "hectare":10000}
    },
}

class UnitPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG)

        tk.Label(self, text="Unit Converter", bg=BG, fg=TEXT,
                 font=("Segoe UI", 14, "bold")).pack(pady=(4, 2))

        # Category
        cat_frame = tk.Frame(self, bg=BG)
        cat_frame.pack(fill="x", pady=4)
        tk.Label(cat_frame, text="Category:", bg=BG, fg=SUBTEXT, font=FONT_SM).pack(side="left", padx=4)
        self.cat_var = tk.StringVar(value="Length")
        cat_cb = ttk.Combobox(cat_frame, textvariable=self.cat_var,
                              values=list(UNIT_CATEGORIES.keys()), state="readonly", width=14)
        cat_cb.pack(side="left", padx=4)
        cat_cb.bind("<<ComboboxSelected>>", self.on_cat_change)

        # From / To
        conv_frame = tk.Frame(self, bg=BG)
        conv_frame.pack(fill="x", pady=6)

        left = tk.Frame(conv_frame, bg=BG)
        left.pack(side="left", expand=True, fill="x", padx=6)
        tk.Label(left, text="From", bg=BG, fg=SUBTEXT, font=FONT_SM).pack()
        self.from_var = tk.StringVar()
        self.from_cb = ttk.Combobox(left, textvariable=self.from_var, state="readonly", width=13)
        self.from_cb.pack()
        self.from_entry = tk.Entry(left, font=FONT_DISP, bg=ENTRY_BG, fg=TEXT,
                                   insertbackground=TEXT, relief="flat", bd=6, justify="right")
        self.from_entry.pack(fill="x", pady=4)
        self.from_entry.insert(0, "1")

        tk.Label(conv_frame, text="→", bg=BG, fg=ACCENT, font=("Segoe UI", 20, "bold")).pack(side="left", pady=10)

        right = tk.Frame(conv_frame, bg=BG)
        right.pack(side="left", expand=True, fill="x", padx=6)
        tk.Label(right, text="To", bg=BG, fg=SUBTEXT, font=FONT_SM).pack()
        self.to_var = tk.StringVar()
        self.to_cb = ttk.Combobox(right, textvariable=self.to_var, state="readonly", width=13)
        self.to_cb.pack()
        self.result_var = tk.StringVar(value="—")
        tk.Entry(right, textvariable=self.result_var, font=FONT_DISP, bg=ENTRY_BG,
                 fg=ACCENT, relief="flat", bd=6, justify="right", state="readonly").pack(fill="x", pady=4)

        tk.Button(self, text="Convert", bg=ACCENT, fg="white", font=FONT_BTN,
                  relief="flat", bd=0, padx=20, pady=8, cursor="hand2",
                  activebackground=ACCENT2, command=self.convert).pack(pady=6)

        self.on_cat_change()

    def on_cat_change(self, event=None):
        cat = self.cat_var.get()
        units = UNIT_CATEGORIES[cat]["units"]
        self.from_cb["values"] = units
        self.to_cb["values"] = units
        self.from_var.set(units[0])
        self.to_var.set(units[1] if len(units) > 1 else units[0])
        self.result_var.set("—")

    def convert(self):
        cat = self.cat_var.get()
        frm = self.from_var.get()
        to  = self.to_var.get()
        try:
            val = float(self.from_entry.get())
        except:
            self.result_var.set("Invalid input")
            return
        if cat == "Temperature":
            result = self._temp_convert(val, frm, to)
        else:
            base = val * UNIT_CATEGORIES[cat]["to_base"][frm]
            result = base / UNIT_CATEGORIES[cat]["to_base"][to]
        self.result_var.set(f"{round(result, 6)}")

    def _temp_convert(self, val, frm, to):
        # to Celsius first
        if frm == "Celsius":    c = val
        elif frm == "Fahrenheit": c = (val - 32) * 5/9
        else:                    c = val - 273.15
        if to == "Celsius":     return c
        elif to == "Fahrenheit": return c * 9/5 + 32
        else:                    return c + 273.15

#  4. AGE CALCULATOr
class AgePage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG)

        tk.Label(self, text="Age Calculator", bg=BG, fg=TEXT,
                 font=("Segoe UI", 14, "bold")).pack(pady=(4, 2))
        tk.Label(self, text="Enter your date of birth:", bg=BG, fg=SUBTEXT, font=FONT_SM).pack()

        date_frame = tk.Frame(self, bg=BG)
        date_frame.pack(pady=8)

        # Day
        tk.Label(date_frame, text="Day", bg=BG, fg=SUBTEXT, font=FONT_SM).grid(row=0, column=0, padx=6)
        self.day_var = tk.StringVar(value="1")
        tk.Spinbox(date_frame, textvariable=self.day_var, from_=1, to=31, width=4,
                   font=FONT_BTN, bg=ENTRY_BG, fg=TEXT, buttonbackground=PANEL,
                   relief="flat", bd=4).grid(row=1, column=0, padx=6)

        # Month
        tk.Label(date_frame, text="Month", bg=BG, fg=SUBTEXT, font=FONT_SM).grid(row=0, column=1, padx=6)
        self.month_var = tk.StringVar(value="1")
        tk.Spinbox(date_frame, textvariable=self.month_var, from_=1, to=12, width=4,
                   font=FONT_BTN, bg=ENTRY_BG, fg=TEXT, buttonbackground=PANEL,
                   relief="flat", bd=4).grid(row=1, column=1, padx=6)

        # Year
        tk.Label(date_frame, text="Year", bg=BG, fg=SUBTEXT, font=FONT_SM).grid(row=0, column=2, padx=6)
        self.year_var = tk.StringVar(value="2000")
        tk.Spinbox(date_frame, textvariable=self.year_var, from_=1900, to=2025, width=6,
                   font=FONT_BTN, bg=ENTRY_BG, fg=TEXT, buttonbackground=PANEL,
                   relief="flat", bd=4).grid(row=1, column=2, padx=6)

        tk.Button(self, text="Calculate Age", bg=ACCENT, fg="white", font=FONT_BTN,
                  relief="flat", bd=0, padx=20, pady=8, cursor="hand2",
                  activebackground=ACCENT2, command=self.calculate).pack(pady=10)

        self.result_frame = tk.Frame(self, bg=PANEL)
        self.result_frame.pack(fill="x", padx=10, pady=4)

        self.age_label   = tk.Label(self.result_frame, text="", bg=PANEL, fg=ACCENT,
                                    font=("Segoe UI", 22, "bold"))
        self.age_label.pack(pady=(8, 0))
        self.detail_label = tk.Label(self.result_frame, text="", bg=PANEL, fg=SUBTEXT, font=FONT_SM)
        self.detail_label.pack(pady=(0, 8))

    def calculate(self):
        try:
            d = int(self.day_var.get())
            m = int(self.month_var.get())
            y = int(self.year_var.get())
            dob = datetime.date(y, m, d)
        except:
            self.age_label.config(text="Invalid date")
            self.detail_label.config(text="")
            return

        today = datetime.date.today()
        if dob > today:
            self.age_label.config(text="Future date!")
            self.detail_label.config(text="")
            return

        years  = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        months_total = (today.year - dob.year) * 12 + (today.month - dob.month)
        if today.day < dob.day:
            months_total -= 1
        days_total = (today - dob).days
        next_bday  = datetime.date(today.year, dob.month, dob.day)
        if next_bday < today:
            next_bday = datetime.date(today.year + 1, dob.month, dob.day)
        days_until = (next_bday - today).days

        self.age_label.config(text=f"{years} Years Old")
        self.detail_label.config(
            text=f"{months_total} months  |  {days_total:,} days total\n"
                 f"Next birthday in {days_until} day{'s' if days_until != 1 else ''}"
        )

#  5. CURRENCY CONVERTER  (static rates vs USD)

CURRENCIES = {
    "USD": 1.0,    "EUR": 0.92,   "GBP": 0.79,   "INR": 83.12,
    "JPY": 149.5,  "CAD": 1.36,   "AUD": 1.53,   "CHF": 0.90,
    "CNY": 7.24,   "MXN": 17.15,  "BRL": 4.97,   "KRW": 1325.0,
    "SGD": 1.34,   "AED": 3.67,   "SAR": 3.75,
}

class CurrencyPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG)

        tk.Label(self, text="Currency Converter", bg=BG, fg=TEXT,
                 font=("Segoe UI", 14, "bold")).pack(pady=(4, 2))
        tk.Label(self, text="Static rates · USD base (offline)", bg=BG, fg=SUBTEXT,
                 font=FONT_SM).pack()

        row1 = tk.Frame(self, bg=BG)
        row1.pack(fill="x", pady=8)

        # Amount
        tk.Label(row1, text="Amount", bg=BG, fg=SUBTEXT, font=FONT_SM).grid(row=0, column=0, padx=8)
        self.amount_entry = tk.Entry(row1, font=FONT_DISP, bg=ENTRY_BG, fg=TEXT,
                                     insertbackground=TEXT, relief="flat", bd=6, width=10, justify="right")
        self.amount_entry.grid(row=1, column=0, padx=8)
        self.amount_entry.insert(0, "1")

        # From currency
        tk.Label(row1, text="From", bg=BG, fg=SUBTEXT, font=FONT_SM).grid(row=0, column=1, padx=8)
        self.from_var = tk.StringVar(value="USD")
        ttk.Combobox(row1, textvariable=self.from_var,
                     values=list(CURRENCIES.keys()), state="readonly", width=8).grid(row=1, column=1, padx=8)

        tk.Label(row1, text="→", bg=BG, fg=ACCENT,
                 font=("Segoe UI", 18, "bold")).grid(row=1, column=2, padx=4)

        # To currency
        tk.Label(row1, text="To", bg=BG, fg=SUBTEXT, font=FONT_SM).grid(row=0, column=3, padx=8)
        self.to_var = tk.StringVar(value="INR")
        ttk.Combobox(row1, textvariable=self.to_var,
                     values=list(CURRENCIES.keys()), state="readonly", width=8).grid(row=1, column=3, padx=8)

        tk.Button(self, text="Convert", bg=ACCENT, fg="white", font=FONT_BTN,
                  relief="flat", bd=0, padx=20, pady=8, cursor="hand2",
                  activebackground=ACCENT2, command=self.convert).pack(pady=8)

        result_box = tk.Frame(self, bg=PANEL)
        result_box.pack(fill="x", padx=10, pady=4)
        self.result_var = tk.StringVar(value="—")
        tk.Entry(result_box, textvariable=self.result_var, font=FONT_DISP,
                 bg=PANEL, fg=ACCENT, relief="flat", bd=8, justify="center",
                 state="readonly").pack(fill="x")

        # Rate table snippet
        tk.Label(self, text="Common rates vs 1 USD:", bg=BG, fg=SUBTEXT, font=FONT_SM).pack(pady=(10, 2))
        rate_frame = tk.Frame(self, bg=PANEL)
        rate_frame.pack(fill="x", padx=10)
        show = ["EUR","GBP","INR","JPY","CAD","AUD"]
        for i, cur in enumerate(show):
            r, c = divmod(i, 3)
            tk.Label(rate_frame, text=f"1 USD = {CURRENCIES[cur]} {cur}",
                     bg=PANEL, fg=TEXT, font=FONT_SM, padx=8, pady=4).grid(row=r, column=c, sticky="w")

    def convert(self):
        try:
            amt = float(self.amount_entry.get())
        except:
            self.result_var.set("Invalid amount")
            return
        frm = self.from_var.get()
        to  = self.to_var.get()
        usd_amount = amt / CURRENCIES[frm]
        result = usd_amount * CURRENCIES[to]
        self.result_var.set(f"{amt} {frm}  =  {result:,.4f} {to}")


if __name__ == "__main__":
    app = CalcApp()
    app.mainloop()
