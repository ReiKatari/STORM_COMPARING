import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
import shutil
import filecmp
import threading

# Проверка наличия библиотеки Drag-and-Drop
try:
    from tkinterdnd2 import DND_FILES, TkinterDnD
except ImportError:
    import tkinter.messagebox
    root = tk.Tk()
    root.withdraw()
    tkinter.messagebox.showerror("Ошибка", "Не установлена библиотека tkinterdnd2!\n\nВыполните: pip install tkinterdnd2")
    exit()

class StormComparingApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("900x650") 
        self.root.overrideredirect(True) 
        self.center_window(self.root, 900, 650)

        # === ЦВЕТОВАЯ ПАЛИТРА ===
        self.colors = {
            "header_bg": "#1e1e1e",
            "bg": "#252526",          
            "panel_bg": "#333333",    
            "input_bg": "#3c3c3c",    
            "input_fg": "#ffffff",
            "select_bg": "#007acc",   
            "select_fg": "#ffffff",   
            "text_main": "#ffffff",
            "text_dim": "#cccccc",
            "accent": "#007acc",      
            "accent_hover": "#0098ff",
            "success": "#4caf50",     
            "success_hover": "#43a047",
            "close_btn": "#e81123",
            "close_hover": "#b80d1b",
            "modal_bg": "#2d2d30",
            "list_bg": "#1e1e1e",     
            "list_fg": "#00ff99"      
        }

        self.root.configure(bg=self.colors["bg"])
        
        self.path_left = tk.StringVar()
        self.path_middle = tk.StringVar()
        self.path_right = tk.StringVar()
        self.diff_files = [] 
        self.is_details_open = False

        # === HEADER ===
        self.create_custom_header()

        # === ОСНОВНОЙ КОНТЕЙНЕР ===
        
        # 1. КОНТЕЙНЕР ДЛЯ ПАПОК (Фиксированная высота)
        self.folders_container = tk.Frame(self.root, bg=self.colors["bg"], height=160)
        self.folders_container.pack(fill=tk.X, padx=20, pady=(20, 0))
        self.folders_container.pack_propagate(False) 

        self.create_dnd_block(self.folders_container, "1. Оригинал (Left)", 0, self.path_left)
        self.create_dnd_block(self.folders_container, "2. Изменения (Middle)", 0.34, self.path_middle)
        self.create_dnd_block(self.folders_container, "3. Итог (Final)", 0.68, self.path_right, is_locked=True)

        # 2. ПАНЕЛЬ УПРАВЛЕНИЯ
        control_frame = tk.Frame(self.root, bg=self.colors["bg"], height=60)
        control_frame.pack(fill=tk.X, padx=20, pady=20)

        self.btn_compare = self.create_button(control_frame, "Сравнить папки", self.start_compare_thread)
        self.btn_compare.pack(side=tk.LEFT)

        self.lbl_status = tk.Label(control_frame, text="Ожидание действий...", 
                                   font=("Segoe UI", 10), bg=self.colors["bg"], fg=self.colors["text_dim"])
        self.lbl_status.pack(side=tk.LEFT, padx=20)

        self.btn_assemble = self.create_button(control_frame, "Собрать данные", self.start_assemble_thread, state="disabled")
        self.btn_assemble.pack(side=tk.RIGHT)

        # 3. СПИСОК ФАЙЛОВ
        # Исправлено: padx/pady перенесены из Frame() в pack()
        self.details_container = tk.Frame(self.root, bg=self.colors["bg"])
        self.details_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        # Кнопка спойлера
        self.btn_toggle = tk.Button(self.details_container, text="▼ Показать список изменений", 
                                    command=self.toggle_details,
                                    bg=self.colors["bg"], fg=self.colors["accent"], 
                                    bd=0, font=("Segoe UI", 9, "bold"), cursor="hand2",
                                    activebackground=self.colors["bg"], activeforeground="white")
        # Кнопка появится после сравнения

        # Текстовое поле списка
        self.list_frame = tk.Frame(self.details_container, bg=self.colors["list_bg"], bd=1, relief=tk.SOLID)
        
        self.list_text = tk.Text(self.list_frame, bg=self.colors["list_bg"], fg=self.colors["list_fg"],
                                 font=("Consolas", 9), bd=0, padx=10, pady=10, state="disabled",
                                 selectbackground=self.colors["select_bg"], selectforeground="white")
        
        self.scrollbar = ttk.Scrollbar(self.list_frame, orient="vertical", command=self.list_text.yview)
        self.list_text.configure(yscrollcommand=self.scrollbar.set)
        
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.list_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.progress = ttk.Progressbar(self.root, mode='indeterminate')

    def center_window(self, window, width, height):
        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        window.geometry(f'{width}x{height}+{x}+{y}')

    def create_custom_header(self):
        header = tk.Frame(self.root, bg=self.colors["header_bg"], height=40)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)

        title_lbl = tk.Label(header, text="STORM COMPARING", bg=self.colors["header_bg"], fg=self.colors["accent"], font=("Segoe UI", 11, "bold"))
        title_lbl.pack(side=tk.LEFT, padx=15)

        close_btn = tk.Button(header, text="✕", bg=self.colors["header_bg"], fg="white",
                              bd=0, font=("Arial", 12), cursor="hand2", activebackground=self.colors["close_hover"],
                              activeforeground="white", width=4, command=self.root.destroy)
        close_btn.pack(side=tk.RIGHT, fill=tk.Y)

        close_btn.bind("<Enter>", lambda e: close_btn.config(bg=self.colors["close_btn"]))
        close_btn.bind("<Leave>", lambda e: close_btn.config(bg=self.colors["header_bg"]))

        def start_move(event):
            self.x = event.x
            self.y = event.y
        def do_move(event):
            x = self.root.winfo_x() + (event.x - self.x)
            y = self.root.winfo_y() + (event.y - self.y)
            self.root.geometry(f"+{x}+{y}")

        header.bind("<Button-1>", start_move)
        header.bind("<B1-Motion>", do_move)
        title_lbl.bind("<Button-1>", start_move)
        title_lbl.bind("<B1-Motion>", do_move)

    def create_dnd_block(self, parent, title, x_rel, path_var, is_locked=False):
        frame = tk.Frame(parent, bg=self.colors["panel_bg"])
        frame.place(relx=x_rel, rely=0, relwidth=0.32, height=140) 
        
        inner_frame = tk.Frame(frame, bg=self.colors["panel_bg"], padx=10, pady=10)
        inner_frame.pack(fill=tk.BOTH, expand=True)

        tk.Label(inner_frame, text=title, bg=self.colors["panel_bg"], fg=self.colors["accent"], 
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(0, 5))

        entry = tk.Entry(inner_frame, textvariable=path_var, state="readonly",
                         bg=self.colors["input_bg"], fg=self.colors["input_fg"],        
                         readonlybackground=self.colors["input_bg"], 
                         disabledbackground=self.colors["input_bg"],
                         selectbackground=self.colors["select_bg"], 
                         selectforeground=self.colors["select_fg"],
                         insertbackground="white", relief=tk.FLAT, font=("Consolas", 9))
        entry.pack(fill=tk.X, pady=(0, 10), ipady=6)

        btn = tk.Button(inner_frame, text="Обзор папки...", 
                        bg="#454545", fg=self.colors["text_dim"],
                        bd=0, cursor="hand2", activebackground="#555555", activeforeground="white",
                        font=("Segoe UI", 9), command=lambda: self.select_folder(path_var))
        btn.pack(fill=tk.X, ipady=6)

        for widget in [inner_frame, entry, btn]:
            widget.drop_target_register(DND_FILES)
            widget.dnd_bind('<<Drop>>', lambda e, v=path_var: self.handle_drop(e, v))

        if is_locked:
            btn.config(state="disabled", cursor="arrow", bg="#3a3a3a", fg="#555555")
            self.btn_right_widget = btn 
        return frame

    def handle_drop(self, event, string_var):
        if string_var == self.path_right and self.btn_right_widget['state'] == 'disabled':
            return
        data = event.data
        if data.startswith('{') and data.endswith('}'): data = data[1:-1]
        first_path = data.split('} {')[0].replace('{', '').replace('}', '')
        if os.path.isdir(first_path):
            string_var.set(first_path)
            if string_var in [self.path_left, self.path_middle]:
                self.reset_ui_state()
        else:
            self.show_custom_modal("Ошибка", "Перетащите папку!", is_error=True)

    def show_custom_modal(self, title, message, is_error=False):
        modal = tk.Toplevel(self.root)
        modal.overrideredirect(True) 
        modal.attributes('-topmost', True) 
        modal.configure(bg=self.colors["modal_bg"])
        
        w, h = 400, 200
        sw, sh = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
        modal.geometry(f'{w}x{h}+{(sw//2)-(w//2)}+{(sh//2)-(h//2)}')
        
        border_col = self.colors["close_btn"] if is_error else self.colors["success"]
        cont = tk.Frame(modal, bg=self.colors["modal_bg"], highlightbackground=border_col, highlightthickness=2)
        cont.pack(fill=tk.BOTH, expand=True)

        tk.Label(cont, text=title, font=("Segoe UI", 14, "bold"), bg=self.colors["modal_bg"], fg="white").pack(pady=(20, 10))
        tk.Label(cont, text=message, font=("Segoe UI", 11), wraplength=350, bg=self.colors["modal_bg"], fg="#dddddd").pack(pady=10)

        btn_bg = self.colors["close_btn"] if is_error else self.colors["success"]
        btn = tk.Button(cont, text="OK", command=modal.destroy, bg=btn_bg, fg="white", font=("Segoe UI", 10, "bold"),
                        bd=0, padx=30, pady=5, cursor="hand2")
        btn.pack(pady=20)
        
        modal.lift()
        modal.focus_force()
        modal.grab_set()
        self.root.wait_window(modal)

    def create_button(self, parent, text, command, state="normal"):
        btn = tk.Button(parent, text=text, command=command, state=state,
                        bg=self.colors["accent"], fg="white", font=("Segoe UI", 10, "bold"),
                        bd=0, padx=25, pady=10, cursor="hand2", disabledforeground="#aaaaaa")
        if state == "disabled": btn.config(bg="#3a3a3a", cursor="arrow")
        
        def on_e(e): 
            if e.widget['state'] == 'normal': e.widget.config(bg=self.colors["accent_hover"])
        def on_l(e): 
            if e.widget['state'] == 'normal': e.widget.config(bg=self.colors["accent"])
        btn.bind("<Enter>", on_e)
        btn.bind("<Leave>", on_l)
        return btn

    def select_folder(self, string_var):
        folder = filedialog.askdirectory()
        if folder:
            string_var.set(folder)
            if string_var in [self.path_left, self.path_middle]:
                self.reset_ui_state()

    def reset_ui_state(self):
        self.btn_right_widget.config(state="disabled", bg="#3a3a3a", cursor="arrow")
        self.btn_assemble.config(state="disabled", bg="#3a3a3a", cursor="arrow")
        self.path_right.set("")
        self.lbl_status.config(text="Папки изменены. Нажмите 'Сравнить'.", fg=self.colors["text_dim"])
        self.diff_files = []
        self.is_details_open = False
        self.btn_toggle.pack_forget()
        self.list_frame.pack_forget()

    # === ЛОГИКА СРАВНЕНИЯ ===
    def start_compare_thread(self):
        if not self.path_left.get() or not self.path_middle.get():
            self.show_custom_modal("Внимание", "Выберите Оригинал и Изменения!", is_error=True)
            return
        self.toggle_loading(True)
        threading.Thread(target=self.compare_folders, daemon=True).start()

    def compare_folders(self):
        left_dir = self.path_left.get()   
        middle_dir = self.path_middle.get() 
        differing = []

        try:
            for root, dirs, files in os.walk(middle_dir):
                for file in files:
                    full_path_middle = os.path.join(root, file)
                    rel_path = os.path.relpath(full_path_middle, middle_dir)
                    full_path_left = os.path.join(left_dir, rel_path)

                    is_different = False
                    
                    if not os.path.exists(full_path_left):
                        is_different = True 
                    else:
                        if not filecmp.cmp(full_path_middle, full_path_left, shallow=False):
                            is_different = True 
                    
                    if is_different:
                        differing.append(rel_path)

            self.diff_files = differing
            self.root.after(0, self.on_compare_finished)

        except Exception as e:
            self.root.after(0, lambda: self.show_custom_modal("Ошибка", str(e), is_error=True))
            self.root.after(0, lambda: self.toggle_loading(False))

    def on_compare_finished(self):
        self.toggle_loading(False)
        count = len(self.diff_files)
        
        if count == 0:
            self.lbl_status.config(text="Различий не найдено.", fg="#4caf50")
        else:
            self.lbl_status.config(text=f"Найдено изменений: {count}", fg=self.colors["accent"])
            
            self.list_text.config(state="normal")
            self.list_text.delete(1.0, tk.END)
            for f in self.diff_files:
                self.list_text.insert(tk.END, f"• {f}\n")
            self.list_text.config(state="disabled")

            self.btn_toggle.config(text=f"▼ Показать список файлов ({count})")
            self.btn_toggle.pack(anchor="w", pady=5)
        
        self.btn_right_widget.config(state="normal", bg="#454545", cursor="hand2")
        self.path_right.trace_add("write", lambda *args: self.check_assemble_ready())

    def toggle_details(self):
        if self.is_details_open:
            self.list_frame.pack_forget()
            self.btn_toggle.config(text=self.btn_toggle.cget("text").replace("▲", "▼").replace("Скрыть", "Показать"))
            self.is_details_open = False
        else:
            self.list_frame.pack(fill=tk.BOTH, expand=True, pady=5)
            self.btn_toggle.config(text=self.btn_toggle.cget("text").replace("▼", "▲").replace("Показать", "Скрыть"))
            self.is_details_open = True

    def check_assemble_ready(self):
        if self.path_right.get():
            self.btn_assemble.config(state="normal", bg=self.colors["accent"], cursor="hand2")
        else:
            self.btn_assemble.config(state="disabled", bg="#3a3a3a", cursor="arrow")

    # === ЛОГИКА СБОРКИ ===
    def start_assemble_thread(self):
        self.toggle_loading(True)
        threading.Thread(target=self.assemble_data, daemon=True).start()

    def assemble_data(self):
        try:
            mid = self.path_middle.get()
            left = self.path_left.get()
            fin = self.path_right.get()
            
            if not os.path.exists(fin): os.makedirs(fin)

            # 1. Копируем ВСЁ из Левой папки
            for root, _, files in os.walk(left):
                rel = os.path.relpath(root, left)
                dst_dir = os.path.join(fin, rel)
                if not os.path.exists(dst_dir): os.makedirs(dst_dir)
                for f in files:
                    shutil.copy2(os.path.join(root, f), os.path.join(dst_dir, f))
            
            # 2. Копируем ОТЛИЧИЯ из Средней папки с заменой
            for rel in self.diff_files:
                src = os.path.join(mid, rel)
                dst = os.path.join(fin, rel)
                
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(src, dst)

            self.root.after(0, lambda: self.show_custom_modal("Успех", "Файлы успешно собраны!"))
            self.root.after(0, lambda: self.toggle_loading(False))
        except Exception as e:
            self.root.after(0, lambda: self.show_custom_modal("Ошибка", str(e), is_error=True))
            self.root.after(0, lambda: self.toggle_loading(False))

    def toggle_loading(self, is_loading):
        if is_loading:
            self.progress.place(x=0, y=40, relwidth=1, height=2)
            self.progress.start(10)
            self.btn_compare.config(state="disabled", bg="#3a3a3a")
            self.btn_assemble.config(state="disabled", bg="#3a3a3a")
        else:
            self.progress.stop()
            self.progress.place_forget()
            self.btn_compare.config(state="normal", bg=self.colors["accent"])
            if self.path_right.get():
                self.btn_assemble.config(state="normal", bg=self.colors["accent"])

if __name__ == "__main__":
    root = TkinterDnD.Tk()
    app = StormComparingApp(root)
    root.mainloop()