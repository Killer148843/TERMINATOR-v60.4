import os, threading, webbrowser, tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
from queue import Queue
import time, colorsys

class TerminatorExtendedFinal:
    def __init__(self, root):
        self.root = root
        self.root.title("TERMINATOR v60.4 — FULL TG ACCESS")
        self.root.geometry("1050x900")
        self.root.configure(bg="#0a0a0a")
        
        self.log_queue = Queue()
        self.target_var = tk.StringVar()
        self.snos_text_var = tk.StringVar(value="Illegal activities and scamming.")
        self.hue = 0

        self.frames = {}
        for name in ["main", "osint", "snos", "region"]:
            self.frames[name] = tk.Frame(self.root, bg="#0a0a0a")

        self.setup_ui()
        self.show_frame("main")
        self._watcher()
        self.update_rainbow_logo()

    def show_frame(self, name):
        for f in self.frames.values(): f.pack_forget()
        self.frames[name].pack(fill="both", expand=True)

    def log(self, t, g="INFO"): self.log_queue.put(f"[{datetime.now().strftime('%H:%M:%S')}] [{g}] {t}")

    def update_rainbow_logo(self):
        rgb = colorsys.hsv_to_rgb(self.hue, 1.0, 1.0)
        color = '#%02x%02x%02x' % (int(rgb[0]*255), int(rgb[1]*255), int(rgb[2]*255))
        for lbl in self.support_labels: lbl.config(fg=color)
        self.hue += 0.01
        self.root.after(50, self.update_rainbow_logo)

    def setup_ui(self):
        self.support_labels = []
        for name, frame in self.frames.items():
            sup = tk.Label(frame, text="Поддержка: @beverlixils", bg="#0a0a0a", font=("Arial", 10, "bold"))
            sup.place(x=830, y=10); self.support_labels.append(sup)
            
            if name == "main": self.build_main(frame)
            elif name == "osint": self.build_osint(frame)
            elif name == "snos": self.build_snos(frame)
            elif name == "region": self.build_region(frame)

    def build_main(self, f):
        tk.Label(f, text="TERMINATOR ULTIMATE v60.4", fg="#0ef000", bg="#0a0a0a", font=("Courier", 26, "bold")).pack(pady=30)
        tk.Entry(f, textvariable=self.target_var, width=95, font=("Consolas", 11), bg="#111", fg="#fff", bd=1).pack(ipady=5)
        
        grid = tk.Frame(f, bg="#0a0a0a"); grid.pack(pady=20)
        b_s = {"font": ("Arial", 9, "bold"), "width": 32, "height": 2, "bg": "#111", "bd": 1}
        
        tk.Button(grid, text="🔵 ULTRA DORKS (14 SITES)", fg="#3399ff", command=lambda: self.ask_mode("DORKS"), **b_s).grid(row=0, column=0, padx=10, pady=10)
        tk.Button(grid, text="🟢 ПРОБИВ НОМЕРА (GEO)", fg="#0ef000", command=lambda: self.show_region_menu("PHONE"), **b_s).grid(row=0, column=1, padx=10, pady=10)
        tk.Button(grid, text="🔍 ПОИСК ПОДРОБНЫЙ", fg="#ffcc00", command=lambda: self.show_frame("osint"), **b_s).grid(row=1, column=0, padx=10, pady=10)
        tk.Button(grid, text="✉ ПОИСК ПО EMAIL", fg="#cc66ff", command=lambda: self.ask_mode("EMAIL"), **b_s).grid(row=1, column=1, padx=10, pady=10)
        
        tk.Button(f, text="🔥 ПЕРЕЙТИ К СНОСУ", fg="#ff3333", bg="#111", font=("Arial", 11, "bold"), width=68, height=2, command=lambda: self.show_frame("snos")).pack(pady=10)

        self.console = scrolledtext.ScrolledText(f, width=125, height=20, bg="black", fg="#0ef000", font=("Consolas", 9))
        self.console.pack(pady=10)

    def build_osint(self, f):
        tk.Label(f, text="🔍 ПОИСК ПОДРОБНЫЙ (MAXIMUM)", fg="#ffcc00", bg="#0a0a0a", font=("Courier", 24, "bold")).pack(pady=30)
        grid = tk.Frame(f, bg="#0a0a0a"); grid.pack(pady=10)
        b_o = {"font": ("Arial", 8, "bold"), "width": 24, "height": 2, "bg": "#111", "bd": 1}

        btns = [
            ("✈ TELEGRAM (FULL)", "#3399ff", "TG"), ("🎬 TIKTOK", "#ff3366", "TT"), ("👥 VKONTAKTE", "#4c75a3", "VK"),
            ("🎮 DISCORD", "#7289da", "DS"), ("🐦 TWITTER (X)", "#fff", "X"), ("📘 FACEBOOK", "#3b5998", "FB"),
            ("🚗 АВТО-НОМЕР", "#fff", "CAR"), ("🟢 IP-АДРЕС / LOGGER", "#0ef000", "IP"), ("📍 КООРДИНАТЫ", "#ffcc00", "GEO"),
            ("💬 WHATSAPP", "#25d366", "WA"), ("📞 VIBER", "#665cac", "VB"), ("👤 ПО ЛИЦУ (PIMEYES)", "#ff4444", "FACE")
        ]

        for i, (name, clr, mod) in enumerate(btns):
            tk.Button(grid, text=name, fg=clr, command=lambda m=mod: self.ask_mode(m), **b_o).grid(row=i//3, column=i%3, padx=5, pady=5)

        tk.Button(f, text="⬅ НАЗАД", fg="#fff", bg="#111", width=20, command=lambda: self.show_frame("main")).pack(pady=30)

    def build_snos(self, f):
        tk.Label(f, text="☢ ATTACK MODE: RED ZONE ☢", fg="#ff3333", bg="#0a0a0a", font=("Courier", 26, "bold")).pack(pady=40)
        tk.Entry(f, textvariable=self.snos_text_var, width=80, font=("Consolas", 12), bg="#111", fg="#ff4444", bd=2).pack(ipady=30, pady=10)
        tk.Button(f, text="🚀 ЗАПУСТИТЬ 8 ВЕКТОРОВ", fg="#fff", bg="#b30000", font=("Arial", 12, "bold"), width=45, height=2, command=self.run_snos_viz).pack(pady=20)
        tk.Button(f, text="⬅ НАЗАД", fg="#fff", bg="#0a0a0a", font=("Arial", 10, "underline"), bd=0, command=lambda: self.show_frame("main")).pack()

    def build_region(self, f):
        tk.Label(f, text="🌍 ВЫБОР РЕГИОНА ДАННЫХ", fg="#fff", bg="#0a0a0a", font=("Courier", 22, "bold")).pack(pady=60)
        tk.Button(f, text="🇷🇺 РОССИЯ (RF)", fg="#fff", bg="#222", width=40, height=3, font=("Arial", 12, "bold"), command=lambda: self.set_geo("RF")).pack(pady=10)
        tk.Button(f, text="🇺🇦 УКРАИНА (UA)", fg="#fff", bg="#222", width=40, height=3, font=("Arial", 12, "bold"), command=lambda: self.set_geo("UA")).pack(pady=10)

    def ask_mode(self, module):
        self.active_module = module
        win = tk.Toplevel(self.root); win.title("Режим поиска"); win.geometry("350x180"); win.configure(bg="#111")
        tk.Label(win, text="ВЫБЕРИТЕ РЕЖИМ:", fg="#fff", bg="#111", font=("Arial", 10, "bold")).pack(pady=15)
        tk.Button(win, text="🚀 АВТО (ОТКРЫТЬ САЙТЫ)", command=lambda: [win.destroy(), self.execute_final("AUTO")], bg="#222", fg="#0ef000", width=30).pack(pady=5)
        tk.Button(win, text="📝 РУЧНОЙ (ССЫЛКИ)", command=lambda: [win.destroy(), self.execute_final("MANUAL")], bg="#222", fg="#3399ff", width=30).pack(pady=5)

    def show_region_menu(self, module):
        self.active_module = module
        self.show_frame("region")

    def set_geo(self, geo):
        self.active_geo = geo
        self.show_frame("main")
        self.ask_mode(self.active_module)

    def execute_final(self, mode):
        t = self.target_var.get().strip()
        m = self.active_module
        self.log(f">>> МОДУЛЬ: {m} | РЕЖИМ: {mode}", "PROCESS")
        
        links = []
        if m == "PHONE":
            if self.active_geo == "RF":
                links = [
                    "https://getcontact.com/", "https://numbuster.com/", "https://spravnik.com/", 
                    f"https://go.mail.ru/search?q={t}", "https://www.emobiletracker.com", 
                    "https://mobile-location.com", "https://smsc.ru/testhlr"
                ]
            else:
                links = ["https://ua-check.com/", "https://tel-search.com.ua/", "https://numbuster.com/", "https://baza-ua.com/"]
        
        elif m == "DORKS":
            links = [
                f"https://www.google.com/search?q=site:t.me+\"{t}\"", f"https://www.google.com/search?q=site:pastebin.com+\"{t}\"",
                f"https://www.google.com/search?q=site:github.com+\"{t}\"", f"https://www.google.com/search?q=site:telegra.ph+\"{t}\"",
                f"https://www.google.com/search?q=site:vk.com+\"{t}\"", f"https://www.google.com/search?q=site:twitter.com+\"{t}\"",
                f"https://www.google.com/search?q=site:instagram.com+\"{t}\"", f"https://www.google.com/search?q=site:tiktok.com+\"{t}\"",
                f"https://www.google.com/search?q=site:reddit.com+\"{t}\"", f"https://www.google.com/search?q=site:youtube.com+\"{t}\"",
                f"https://www.google.com/search?q=site:docs.google.com+\"{t}\"", f"https://yandex.ru/search/?text=\"{t}\"",
                "http://belinf.net", "https://search.brave.com"
            ]
            
        elif m == "EMAIL":
            links = [
                "https://leakcheck.io/", "https://intelx.io/", f"https://epieos.com/?q={t}", 
                f"https://haveibeenpwned.com/account/{t}", "https://dehash.adviser.com/",
                "https://app.netlas.io", "https://avatarapi.com"
            ]
            
        elif m == "TG":
            links = [
                f"https://t.me/{t}", f"https://tgstat.ru/search?q={t}", f"https://telemetr.me/channels/?search={t}", 
                "https://anonimov.net", "https://osintkit.net/search-main", 
                "https://d4n13l3k00.ru/#leakedtg", "https://etlgr.me", "https://matrix.org",
                "https://tgstat.com", "https://telemetr.io", "https://combots.org"
            ]
            
        elif m == "FB":
            links = [f"https://www.facebook.com/search/people/?q={t}", f"https://lookup-id.com/", "https://facebook-search.com"]
            
        elif m == "WA":
            links = [f"https://wa.me/{t}", f"https://watools.io/check-whatsapp-number", "https://checkchat.io/whatsapp"]
            
        elif m == "VB":
            links = [f"viber://chat?number={t}", f"https://viber.click/{t}", "https://checkchat.io/viber"]
            
        elif m == "VK": links = [f"https://vk.com/search?c%5Bq%5D={t}", f"https://220vk.com/search?q={t}", "https://vk.watch/"]
        elif m == "IP":
            links = [f"https://ipinfo.io/{t}", "https://grabify.link/", f"https://iknowwhatyoudownload.com/en/peer/?ip={t}"]
        elif m == "CAR": links = [f"https://nomerogram.ru/n/{t}/", "https://avtocod.ru/"]
        elif m == "FACE": links = ["https://pimeyes.com/", "https://search4faces.com/", "https://findclone.ru/"]
        elif m == "GEO": links = [f"https://www.google.com/maps/search/{t}", f"https://yandex.ru/maps/?text={t}"]
        elif m == "X": links = [f"https://twitter.com/search?q={t}", f"https://twitter.com/{t}"]

        if mode == "AUTO":
            for u in links: webbrowser.open(u)
        else:
            for u in links: self.log(f"🔗 ССЫЛКА: {u}", "LINK")

    def run_snos_viz(self):
        def run():
            self.show_frame("main")
            self.log("🔥 ИНИЦИАЦИЯ СНОСА RED ZONE...", "ATTACK")
            for i in range(11):
                self.log_queue.put(f"\r[SYSTEM] ОТПРАВКА ВЕКТОРОВ: {'█'*i}{'░'*(10-i)} {i*10}%")
                time.sleep(0.12)
            self.log("✅ АТАКА ЗАВЕРШЕНА. ПОДТВЕРДИТЕ В ПОЧТЕ.", "SUCCESS")
            webbrowser.open(f"mailto:abuse@telegram.org?subject=Abuse&body={self.snos_text_var.get()}\nTarget: {self.target_var.get()}")
        threading.Thread(target=run).start()

    def _watcher(self):
        while not self.log_queue.empty():
            msg = self.log_queue.get()
            if msg.startswith("\r"):
                self.console.delete("insert linestart", "insert lineend")
                self.console.insert(tk.END, "\n" + msg[1:])
            else: self.console.insert(tk.END, msg + "\n")
            self.console.see(tk.END)
        self.root.after(100, self._watcher)

if __name__ == "__main__":
    root = tk.Tk(); app = TerminatorExtendedFinal(root); root.mainloop()
