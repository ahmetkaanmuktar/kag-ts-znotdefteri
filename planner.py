"""
Kağıtsız Günlük Planlayıcı (Paperless Daily Planner)
=====================================================

Modern, şık ve kullanıcı dostu masaüstü günlük planlayıcı uygulaması.

KURULUM:
--------
1. Gerekli kütüphaneleri yüklemek için:
   pip install -r requirements.txt

2. Uygulamayı çalıştırmak için:
   python planner.py

3. EXE dosyası oluşturmak için:
   pyinstaller --onefile --windowed --name "KagitsizGunlukPlanlayici" planner.py

KULLANIM:
---------
- Görev eklemek: Görev adını yazın, saat/öncelik/kategori seçin ve "Görev Ekle" butonuna basın
- Saat eklemek: Başlangıç ve bitiş saatlerini dropdown'lardan seçin
- Öncelik: Düşük, Orta veya Yüksek (renk kodlu gösterim)
- Kategori: İş, Kişisel, Alışveriş, Spor, Sağlık, Eğitim, Genel
- Tamamlama: Görevin yanındaki checkbox'ı işaretleyin
- Silme: Sil butonuna tıklayın
- Düzenleme: Görev kartına çift tıklayın veya düzenle butonuna tıklayın
- Sıralama: Yukarı/Aşağı ok tuşları ile görevleri taşıyın
- Günlük Alışkanlıklar: Tek tuşla tüm alışkanlıkları ekleyin
- Filtreleme: Tamamlanmışları gizle/göster
- Sıralama: Öncelik, Saat veya Kategori'ye göre

VERİ KAYDI:
-----------
Tüm görevler 'tasks.json' dosyasına otomatik kaydedilir.
Günlük alışkanlıklar 'habits.json' dosyasına kaydedilir.
"""

import customtkinter as ctk
import json
import os
import sys
from datetime import datetime
from typing import List, Dict, Optional
import tkinter as tk

def resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller"""
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


class Task:
    """Görev sınıfı"""
    
    def __init__(self, text: str, time_range: Optional[str] = None, completed: bool = False, 
                 priority: str = "Orta", category: str = "Genel"):
        self.text = text
        self.time_range = time_range
        self.completed = completed
        self.priority = priority
        self.category = category
        self.created_at = datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        return {
            'text': self.text,
            'time_range': self.time_range,
            'completed': self.completed,
            'priority': self.priority,
            'category': self.category,
            'created_at': self.created_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Task':
        task = cls(
            text=data.get('text', ''),
            time_range=data.get('time_range'),
            completed=data.get('completed', False),
            priority=data.get('priority', 'Orta'),
            category=data.get('category', 'Genel')
        )
        task.created_at = data.get('created_at', datetime.now().isoformat())
        return task


class Habit:
    """Günlük alışkanlık sınıfı"""
    
    def __init__(self, text: str, time_range: Optional[str] = None, priority: str = "Orta", category: str = "Genel"):
        self.text = text
        self.time_range = time_range
        self.priority = priority
        self.category = category
        self.created_at = datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        return {
            'text': self.text,
            'time_range': self.time_range,
            'priority': self.priority,
            'category': self.category,
            'created_at': self.created_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Habit':
        return cls(
            text=data.get('text', ''),
            time_range=data.get('time_range'),
            priority=data.get('priority', 'Orta'),
            category=data.get('category', 'Genel')
        )


class TaskManager:
    """Görev yönetimi ve veri kalıcılığı"""
    
    def __init__(self, filename: str = 'tasks.json'):
        self.filename = filename
        self.tasks: List[Task] = []
        self.load_tasks()
    
    def load_tasks(self) -> None:
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    today = datetime.now().date().isoformat()
                    if today in data:
                        self.tasks = [Task.from_dict(task_data) for task_data in data[today]]
                    else:
                        self.tasks = []
            else:
                self.tasks = []
        except Exception as e:
            print(f"Görev yükleme hatası: {e}")
            self.tasks = []
    
    def save_tasks(self) -> None:
        try:
            today = datetime.now().date().isoformat()
            all_data = {}
            
            if os.path.exists(self.filename):
                try:
                    with open(self.filename, 'r', encoding='utf-8') as f:
                        all_data = json.load(f)
                except:
                    all_data = {}
            
            all_data[today] = [task.to_dict() for task in self.tasks]
            
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(all_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Görev kaydetme hatası: {e}")
    
    def add_task(self, text: str, time_range: Optional[str] = None, 
                 priority: str = "Orta", category: str = "Genel") -> Task:
        task = Task(text, time_range, False, priority, category)
        self.tasks.append(task)
        self.save_tasks()
        return task
    
    def update_task(self, task: Task, text: str, time_range: Optional[str] = None,
                    priority: str = "Orta", category: str = "Genel") -> None:
        task.text = text
        task.time_range = time_range
        task.priority = priority
        task.category = category
        self.save_tasks()
    
    def remove_task(self, task: Task) -> None:
        if task in self.tasks:
            self.tasks.remove(task)
            self.save_tasks()
    
    def move_task(self, task: Task, direction: str) -> None:
        """Görevi yukarı veya aşağı taşır"""
        if task not in self.tasks:
            return
        
        index = self.tasks.index(task)
        if direction == "up" and index > 0:
            self.tasks[index], self.tasks[index - 1] = self.tasks[index - 1], self.tasks[index]
            self.save_tasks()
        elif direction == "down" and index < len(self.tasks) - 1:
            self.tasks[index], self.tasks[index + 1] = self.tasks[index + 1], self.tasks[index]
            self.save_tasks()
    
    def toggle_task(self, task: Task) -> None:
        if task in self.tasks:
            task.completed = not task.completed
            self.save_tasks()
    
    def get_completion_percentage(self) -> float:
        if not self.tasks:
            return 0.0
        completed = sum(1 for task in self.tasks if task.completed)
        return (completed / len(self.tasks)) * 100


class HabitManager:
    """Günlük alışkanlık yönetimi"""
    
    def __init__(self, filename: str = 'habits.json'):
        self.filename = filename
        self.habits: List[Habit] = []
        self.load_habits()
    
    def load_habits(self) -> None:
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.habits = [Habit.from_dict(h) for h in data.get('habits', [])]
            else:
                self.habits = []
        except Exception as e:
            print(f"Alışkanlık yükleme hatası: {e}")
            self.habits = []
    
    def save_habits(self) -> None:
        try:
            data = {'habits': [h.to_dict() for h in self.habits]}
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Alışkanlık kaydetme hatası: {e}")
    
    def add_habit(self, text: str, time_range: Optional[str] = None,
                   priority: str = "Orta", category: str = "Genel") -> Habit:
        habit = Habit(text, time_range, priority, category)
        self.habits.append(habit)
        self.save_habits()
        return habit
    
    def remove_habit(self, habit: Habit) -> None:
        if habit in self.habits:
            self.habits.remove(habit)
            self.save_habits()
    
    def update_habit(self, habit: Habit, text: str, time_range: Optional[str] = None,
                     priority: str = "Orta", category: str = "Genel") -> None:
        habit.text = text
        habit.time_range = time_range
        habit.priority = priority
        habit.category = category
        self.save_habits()
    
    def add_habits_from_text(self, text: str, default_time: Optional[str] = None,
                             default_priority: str = "Orta", default_category: str = "Genel") -> int:
        """Toplu alışkanlık ekleme - her satıra bir alışkanlık"""
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        count = 0
        for line in lines:
            # Madde işaretlerini temizle
            clean_line = line.strip()
            if clean_line.startswith('- ') or clean_line.startswith('* ') or clean_line.startswith('• '):
                clean_line = clean_line[2:].strip()
            elif clean_line and clean_line[0].isdigit() and len(clean_line) > 1 and clean_line[1] in ['.', ')', '-']:
                i = 1
                while i < len(clean_line) and clean_line[i] in ['.', ')', '-', ' ']:
                    i += 1
                clean_line = clean_line[i:].strip()
            
            if clean_line:
                self.add_habit(clean_line, default_time, default_priority, default_category)
                count += 1
        return count
    
    def add_all_to_tasks(self, task_manager: TaskManager, check_duplicates: bool = True) -> int:
        """Tüm alışkanlıkları bugünün görevlerine ekler"""
        count = 0
        existing_task_texts = {task.text for task in task_manager.tasks} if check_duplicates else set()
        
        for habit in self.habits:
            # Eğer alışkanlık metni çok satırlıysa (toplu eklenmiş), satırlara ayır
            if '\n' in habit.text:
                lines = [line.strip() for line in habit.text.split('\n') if line.strip()]
                for line in lines:
                    # Madde işaretlerini temizle
                    clean_line = line.strip()
                    if clean_line.startswith('- ') or clean_line.startswith('* ') or clean_line.startswith('• '):
                        clean_line = clean_line[2:].strip()
                    elif clean_line and clean_line[0].isdigit() and len(clean_line) > 1 and clean_line[1] in ['.', ')', '-']:
                        i = 1
                        while i < len(clean_line) and clean_line[i] in ['.', ')', '-', ' ']:
                            i += 1
                        clean_line = clean_line[i:].strip()
                    
                    if clean_line and (not check_duplicates or clean_line not in existing_task_texts):
                        task_manager.add_task(clean_line, habit.time_range, habit.priority, habit.category)
                        if check_duplicates:
                            existing_task_texts.add(clean_line)
                        count += 1
            else:
                # Tek alışkanlık
                if not check_duplicates or habit.text not in existing_task_texts:
                    task_manager.add_task(habit.text, habit.time_range, habit.priority, habit.category)
                    if check_duplicates:
                        existing_task_texts.add(habit.text)
                    count += 1
        return count


class ModernPlannerApp(ctk.CTk):
    """Ultra-Modern Planlayıcı Uygulaması"""
    
    # Modern renk paleti
    COLORS = {
        'bg_primary': '#0A0E27',
        'bg_secondary': '#151935',
        'bg_card': '#1A1F3A',
        'bg_input': '#242B4A',
        'accent_blue': '#6366F1',
        'accent_blue_hover': '#4F46E5',
        'accent_purple': '#8B5CF6',
        'accent_cyan': '#06B6D4',
        'success': '#10B981',
        'success_hover': '#059669',
        'warning': '#F59E0B',
        'danger': '#EF4444',
        'danger_hover': '#DC2626',
        'text_primary': '#F8FAFC',
        'text_secondary': '#94A3B8',
        'text_muted': '#64748B',
        'border': '#334155',
        'priority_high': '#EF4444',
        'priority_medium': '#F59E0B',
        'priority_low': '#10B981',
    }
    
    def __init__(self):
        super().__init__()
        
        self.title("📝 Kağıtsız Günlük Planlayıcı")
        self.geometry("900x750")
        
        # Uygulama ikonu
        try:
            icon_path = resource_path("icon.png")
            if os.path.exists(icon_path):
                # PNG dosyaları için wm_iconphoto kullanılır
                icon = tk.PhotoImage(file=icon_path)
                self.wm_iconphoto(True, icon)
        except Exception as e:
            print(f"İkon yüklenirken hata oluştu: {e}")
            
        self.resizable(True, True)
        self.minsize(800, 600)
        
        ctk.set_appearance_mode("dark")
        self.configure(fg_color=self.COLORS['bg_primary'])
        
        # Görev ve alışkanlık yöneticileri
        self.task_manager = TaskManager()
        self.habit_manager = HabitManager()
        
        # UI değişkenleri
        self.show_completed_var = None
        self.sort_var = None
        self.tasks_container = None
        self.add_mode = None
        self.bulk_text = None
        self.add_button = None
        self.selected_task = None
        self.task_widgets = {}  # Task -> widget mapping
        
        # Drag and drop değişkenleri
        self.drag_start_y = None
        self.dragged_task = None
        self.drag_placeholder = None
        
        # UI oluştur
        self.create_modern_ui()
        
        # Görevleri yükle
        self.refresh_task_list()
        
        # Klavye kısayolları
        self.bind_all("<Up>", self.handle_keyboard_navigation)
        self.bind_all("<Down>", self.handle_keyboard_navigation)
        self.bind_all("<Tab>", self.handle_tab_navigation)
    
    def create_modern_ui(self):
        """Not defteri tarzı - Sol: Form, Sağ: Liste"""
        # Ana container
        main_container = ctk.CTkFrame(self, fg_color="transparent")
        main_container.pack(fill="both", expand=True, padx=15, pady=15)
        
        # ============= HEADER BÖLÜMÜ =============
        header = self.create_header(main_container)
        header.pack(fill="x", pady=(0, 10))
        
        # ============= STATS CARDS =============
        stats = self.create_stats_section(main_container)
        stats.pack(fill="x", pady=(0, 10))
        
        # ============= ANA İÇERİK - İKİ KOLON =============
        content_frame = ctk.CTkFrame(main_container, fg_color="transparent")
        content_frame.pack(fill="both", expand=True)
        
        # Sol kolon - Küçük görev ekleme formu
        left_panel = self.create_quick_add_section(content_frame)
        left_panel.pack(side="left", fill="y", padx=(0, 10))
        
        # Sağ kolon - Görev listesi (scrollable)
        right_panel = self.create_tasks_section(content_frame)
        right_panel.pack(side="right", fill="both", expand=True)
    
    def create_header(self, parent):
        """Header bölümü"""
        header = ctk.CTkFrame(parent, fg_color="transparent")
        
        # Sol taraf - Başlık
        left_frame = ctk.CTkFrame(header, fg_color="transparent")
        left_frame.pack(side="left", fill="x", expand=True)
        
        title = ctk.CTkLabel(
            left_frame,
            text="📝 Günlük Planlayıcı",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=self.COLORS['text_primary']
        )
        title.pack(anchor="w")
        
        # Tarih
        today = datetime.now()
        months_tr = {1:'Ocak',2:'Şubat',3:'Mart',4:'Nisan',5:'Mayıs',6:'Haziran',
                    7:'Temmuz',8:'Ağustos',9:'Eylül',10:'Ekim',11:'Kasım',12:'Aralık'}
        days_tr = {0:'Pazartesi',1:'Salı',2:'Çarşamba',3:'Perşembe',4:'Cuma',5:'Cumartesi',6:'Pazar'}
        date_text = f"{today.day} {months_tr[today.month]} {today.year} • {days_tr[today.weekday()]}"
        
        date_label = ctk.CTkLabel(
            left_frame,
            text=date_text,
            font=ctk.CTkFont(size=12),
            text_color=self.COLORS['text_secondary']
        )
        date_label.pack(anchor="w", pady=(3, 0))
        
        return header
    
    def create_stats_section(self, parent):
        """İstatistik kartları"""
        stats_frame = ctk.CTkFrame(parent, fg_color="transparent")
        
        # Grid kolonlarını eşit genişlikte ayarla
        for i in range(4):
            stats_frame.grid_columnconfigure(i, weight=1, uniform="stats")
        
        # Toplam görevler
        self.total_card = self.create_stat_card(
            stats_frame, "📊 Toplam Görev", "0", 
            self.COLORS['accent_blue'], 0
        )
        
        # Tamamlananlar
        self.completed_card = self.create_stat_card(
            stats_frame, "✅ Tamamlanan", "0", 
            self.COLORS['success'], 1
        )
        
        # Bekleyenler
        self.pending_card = self.create_stat_card(
            stats_frame, "⏳ Bekleyen", "0", 
            self.COLORS['warning'], 2
        )
        
        # İlerleme
        self.progress_card = self.create_progress_card(stats_frame)
        
        return stats_frame
    
    def create_stat_card(self, parent, title, value, color, col):
        """Tek bir istatistik kartı"""
        card = ctk.CTkFrame(
            parent,
            fg_color=self.COLORS['bg_secondary'],
            corner_radius=16,
            border_width=2,
            border_color=self.COLORS['border']
        )
        card.grid(row=0, column=col, padx=10, sticky="nsew")
        
        # Üst accent çizgisi
        accent = ctk.CTkFrame(card, fg_color=color, height=4, corner_radius=16)
        accent.pack(fill="x")
        
        content = ctk.CTkFrame(card, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=12, pady=12)
        
        title_label = ctk.CTkLabel(
            content,
            text=title,
            font=ctk.CTkFont(size=11),
            text_color=self.COLORS['text_secondary']
        )
        title_label.pack(anchor="w")
        
        value_label = ctk.CTkLabel(
            content,
            text=value,
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=self.COLORS['text_primary']
        )
        value_label.pack(anchor="w", pady=(3, 0))
        
        card.value_label = value_label
        return card
    
    def create_progress_card(self, parent):
        """İlerleme kartı"""
        card = ctk.CTkFrame(
            parent,
            fg_color=self.COLORS['bg_secondary'],
            corner_radius=16,
            border_width=2,
            border_color=self.COLORS['border']
        )
        card.grid(row=0, column=3, padx=10, sticky="nsew")
        
        # Üst accent çizgisi
        accent = ctk.CTkFrame(card, fg_color=self.COLORS['accent_purple'], height=4, corner_radius=16)
        accent.pack(fill="x")
        
        content = ctk.CTkFrame(card, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=12, pady=12)
        
        title_label = ctk.CTkLabel(
            content,
            text="🎯 İlerleme",
            font=ctk.CTkFont(size=11),
            text_color=self.COLORS['text_secondary']
        )
        title_label.pack(anchor="w")
        
        self.progress_percentage = ctk.CTkLabel(
            content,
            text="0%",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=self.COLORS['text_primary']
        )
        self.progress_percentage.pack(anchor="w", pady=(3, 8))
        
        self.progress_bar = ctk.CTkProgressBar(
            content,
            height=6,
            corner_radius=3,
            progress_color=self.COLORS['accent_purple'],
            fg_color=self.COLORS['bg_input']
        )
        self.progress_bar.pack(fill="x")
        self.progress_bar.set(0)
        
        return card
    
    def create_quick_add_section(self, parent):
        """Küçük görev ekleme formu - Sol panel"""
        section = ctk.CTkFrame(
            parent,
            fg_color=self.COLORS['bg_secondary'],
            corner_radius=15,
            border_width=2,
            border_color=self.COLORS['border'],
            width=300  # Sabit genişlik
        )
        section.pack_propagate(False)  # Genişliği sabit tut
        
        # Accent bar
        accent = ctk.CTkFrame(section, fg_color=self.COLORS['accent_cyan'], height=3, corner_radius=15)
        accent.pack(fill="x")
        
        content = ctk.CTkFrame(section, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=12, pady=12)
        
        # Başlık (daha güzel)
        title_frame = ctk.CTkFrame(content, fg_color="transparent")
        title_frame.pack(fill="x", pady=(0, 12))
        
        title = ctk.CTkLabel(
            title_frame,
            text="➕ Yeni Görev",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color=self.COLORS['text_primary']
        )
        title.pack(side="left")
        
        # Accent çizgisi
        accent_line = ctk.CTkFrame(
            title_frame,
            fg_color=self.COLORS['accent_cyan'],
            height=2,
            corner_radius=1
        )
        accent_line.pack(side="left", fill="x", expand=True, padx=(10, 0))
        
        # Günlük Alışkanlıklar butonları
        habits_frame = ctk.CTkFrame(content, fg_color="transparent")
        habits_frame.pack(fill="x", pady=(0, 10))
        
        habits_btn = ctk.CTkButton(
            habits_frame,
            text="🔄 Alışkanlıkları Ekle",
            command=self.add_daily_habits,
            height=35,
            corner_radius=8,
            font=ctk.CTkFont(size=11, weight="bold"),
            fg_color=self.COLORS['accent_purple'],
            hover_color=self.COLORS['accent_blue']
        )
        habits_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        manage_habits_btn = ctk.CTkButton(
            habits_frame,
            text="⚙️ Yönet",
            command=self.open_habit_manager,
            height=35,
            width=60,
            corner_radius=8,
            font=ctk.CTkFont(size=11, weight="bold"),
            fg_color=self.COLORS['bg_input'],
            hover_color=self.COLORS['accent_blue']
        )
        manage_habits_btn.pack(side="right")
        
        # Mod seçimi (Tek / Toplu)
        mode_frame = ctk.CTkFrame(content, fg_color="transparent")
        mode_frame.pack(fill="x", pady=(0, 8))
        
        self.add_mode = ctk.StringVar(value="Tek")
        mode_single = ctk.CTkRadioButton(
            mode_frame,
            text="Tek Görev",
            variable=self.add_mode,
            value="Tek",
            font=ctk.CTkFont(size=11),
            command=self.switch_add_mode
        )
        mode_single.pack(side="left", padx=(0, 10))
        
        mode_bulk = ctk.CTkRadioButton(
            mode_frame,
            text="Toplu Görev",
            variable=self.add_mode,
            value="Toplu",
            font=ctk.CTkFont(size=11),
            command=self.switch_add_mode
        )
        mode_bulk.pack(side="left")
        
        # Tek görev input (varsayılan)
        self.task_entry = ctk.CTkEntry(
            content,
            placeholder_text="Görev yazın...",
            font=ctk.CTkFont(size=12),
            height=35,
            corner_radius=8,
            border_width=2,
            border_color=self.COLORS['border'],
            fg_color=self.COLORS['bg_input'],
            text_color=self.COLORS['text_primary']
        )
        self.task_entry.pack(fill="x", pady=(0, 8))
        self.task_entry.bind("<Return>", lambda e: self.add_task())
        self.task_entry.bind("<Tab>", self.handle_tab_navigation)
        
        # Toplu görev text area (başlangıçta gizli)
        self.bulk_text = ctk.CTkTextbox(
            content,
            font=ctk.CTkFont(size=11),
            height=120,
            corner_radius=8,
            border_width=2,
            border_color=self.COLORS['border'],
            fg_color=self.COLORS['bg_input'],
            text_color=self.COLORS['text_primary']
        )
        # Placeholder text
        self.bulk_text.insert("1.0", "Her satıra bir görev yazın:\n\n- Görev 1\n- Görev 2\n- Görev 3\n\nveya\n\n1. Görev 1\n2. Görev 2\n3. Görev 3")
        self.bulk_text.pack(fill="x", pady=(0, 8))
        self.bulk_text.pack_forget()  # Başlangıçta gizli
        
        # Placeholder'ı temizlemek için
        self.bulk_text.bind("<Button-1>", lambda e: self.clear_bulk_placeholder())
        self.bulk_text.bind("<FocusIn>", lambda e: self.clear_bulk_placeholder())
        
        # Saat seçimi - Kompakt
        time_label = ctk.CTkLabel(
            content,
            text="🕐 Saat:",
            font=ctk.CTkFont(size=11),
            text_color=self.COLORS['text_secondary']
        )
        time_label.pack(anchor="w", pady=(0, 5))
        
        time_frame = ctk.CTkFrame(content, fg_color="transparent")
        time_frame.pack(fill="x", pady=(0, 8))
        
        hours = [f"{i:02d}" for i in range(24)]
        minutes = ["00", "15", "30", "45"]
        
        self.start_hour_var = ctk.StringVar(value="09")
        self.start_min_var = ctk.StringVar(value="00")
        self.end_hour_var = ctk.StringVar(value="10")
        self.end_min_var = ctk.StringVar(value="00")
        
        # Başlangıç saati butonu
        def open_start_time_picker():
            def set_start_time(h, m):
                self.start_hour_var.set(h)
                self.start_min_var.set(m)
            self.show_iphone_time_picker(
                self,
                self.start_hour_var.get(),
                self.start_min_var.get(),
                set_start_time,
                True
            )
        
        start_time_btn = ctk.CTkButton(
            time_frame,
            text=f"{self.start_hour_var.get()}:{self.start_min_var.get()}",
            command=open_start_time_picker,
            width=50,
            height=28,
            corner_radius=6,
            fg_color=self.COLORS['bg_input'],
            hover_color=self.COLORS['accent_blue'],
            font=ctk.CTkFont(size=11, weight="bold")
        )
        start_time_btn.pack(side="left", padx=2)
        
        # Başlangıç saati değiştiğinde butonu güncelle
        def update_start_btn(*args):
            start_time_btn.configure(text=f"{self.start_hour_var.get()}:{self.start_min_var.get()}")
        self.start_hour_var.trace("w", update_start_btn)
        self.start_min_var.trace("w", update_start_btn)
        
        ctk.CTkLabel(time_frame, text="-", font=ctk.CTkFont(size=11)).pack(side="left", padx=3)
        
        # Bitiş saati butonu
        def open_end_time_picker():
            def set_end_time(h, m):
                self.end_hour_var.set(h)
                self.end_min_var.set(m)
            self.show_iphone_time_picker(
                self,
                self.end_hour_var.get(),
                self.end_min_var.get(),
                set_end_time,
                False
            )
        
        end_time_btn = ctk.CTkButton(
            time_frame,
            text=f"{self.end_hour_var.get()}:{self.end_min_var.get()}",
            command=open_end_time_picker,
            width=50,
            height=28,
            corner_radius=6,
            fg_color=self.COLORS['bg_input'],
            hover_color=self.COLORS['accent_blue'],
            font=ctk.CTkFont(size=11, weight="bold")
        )
        end_time_btn.pack(side="left", padx=2)
        
        # Bitiş saati değiştiğinde butonu güncelle
        def update_end_btn(*args):
            end_time_btn.configure(text=f"{self.end_hour_var.get()}:{self.end_min_var.get()}")
        self.end_hour_var.trace("w", update_end_btn)
        self.end_min_var.trace("w", update_end_btn)
        
        # Öncelik
        priority_label = ctk.CTkLabel(
            content,
            text="🎯 Öncelik:",
            font=ctk.CTkFont(size=11),
            text_color=self.COLORS['text_secondary']
        )
        priority_label.pack(anchor="w", pady=(0, 5))
        
        self.priority_var = ctk.StringVar(value="Orta")
        self.priority_menu = ctk.CTkOptionMenu(
            content,
            values=["Düşük", "Orta", "Yüksek"],
            variable=self.priority_var,
            width=270,
            height=30,
            corner_radius=6,
            fg_color=self.COLORS['bg_input'],
            button_color=self.COLORS['accent_blue'],
            button_hover_color=self.COLORS['accent_blue_hover'],
            font=ctk.CTkFont(size=11)
        )
        self.priority_menu.pack(fill="x", pady=(0, 8))
        
        # Kategori
        category_label = ctk.CTkLabel(
            content,
            text="📁 Kategori:",
            font=ctk.CTkFont(size=11),
            text_color=self.COLORS['text_secondary']
        )
        category_label.pack(anchor="w", pady=(0, 5))
        
        self.category_var = ctk.StringVar(value="Genel")
        self.category_menu = ctk.CTkOptionMenu(
            content,
            values=["İş", "Kişisel", "Alışveriş", "Spor", "Sağlık", "Eğitim", "Genel"],
            variable=self.category_var,
            width=270,
            height=30,
            corner_radius=6,
            fg_color=self.COLORS['bg_input'],
            button_color=self.COLORS['accent_blue'],
            button_hover_color=self.COLORS['accent_blue_hover'],
            font=ctk.CTkFont(size=11)
        )
        self.category_menu.pack(fill="x", pady=(0, 10))
        
        # Ekle butonu (dinamik metin)
        self.add_button = ctk.CTkButton(
            content,
            text="➕ Ekle",
            command=self.add_task,
            height=35,
            corner_radius=8,
            font=ctk.CTkFont(size=12, weight="bold"),
            fg_color=self.COLORS['accent_cyan'],
            hover_color=self.COLORS['accent_blue']
        )
        self.add_button.pack(fill="x")
        
        # Buton metnini güncelle
        self.update_add_button_text()
        
        return section
    
    def create_tasks_section(self, parent):
        """Görevler bölümü"""
        section = ctk.CTkFrame(
            parent,
            fg_color=self.COLORS['bg_secondary'],
            corner_radius=20,
            border_width=2,
            border_color=self.COLORS['border'],
            height=400  # Minimum yükseklik
        )
        
        # Accent bar
        accent = ctk.CTkFrame(section, fg_color=self.COLORS['accent_blue'], height=4, corner_radius=20)
        accent.pack(fill="x", expand=False)
        
        content = ctk.CTkFrame(section, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=30, pady=25)
        
        # Header
        header = ctk.CTkFrame(content, fg_color="transparent")
        header.pack(fill="x", pady=(0, 20))
        
        title = ctk.CTkLabel(
            header,
            text="📋 Bugünün Görevleri",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=self.COLORS['text_primary']
        )
        title.pack(side="left")
        
        # Kontroller
        controls = ctk.CTkFrame(header, fg_color="transparent")
        controls.pack(side="right")
        
        # Filtre
        self.show_completed_var = ctk.BooleanVar(value=True)
        filter_check = ctk.CTkCheckBox(
            controls,
            text="Tamamlanmışlar",
            variable=self.show_completed_var,
            command=self.refresh_task_list,
            font=ctk.CTkFont(size=13),
            checkbox_width=22,
            checkbox_height=22,
            corner_radius=6,
            fg_color=self.COLORS['accent_blue'],
            hover_color=self.COLORS['accent_blue_hover']
        )
        filter_check.pack(side="left", padx=(0, 15))
        
        # Sıralama
        self.sort_var = ctk.StringVar(value="Varsayılan")
        sort_menu = ctk.CTkOptionMenu(
            controls,
            values=["Varsayılan", "Öncelik", "Saat", "Kategori"],
            variable=self.sort_var,
            command=lambda x: self.refresh_task_list(),
            width=140,
            height=35,
            corner_radius=10,
            fg_color=self.COLORS['bg_input'],
            button_color=self.COLORS['accent_blue'],
            button_hover_color=self.COLORS['accent_blue_hover']
        )
        sort_menu.pack(side="left")
        
        # Görevler listesi - SCROLLABLE FRAME (sağ panel)
        self.tasks_container = ctk.CTkScrollableFrame(
            content,
            fg_color=self.COLORS['bg_primary'],
            corner_radius=15,
            scrollbar_button_color=self.COLORS['accent_blue'],
            scrollbar_button_hover_color=self.COLORS['accent_blue_hover']
        )
        self.tasks_container.pack(fill="both", expand=True, pady=(10, 0))
        
        return section
    
    def switch_add_mode(self):
        """Tek/Toplu görev modu değiştirir"""
        if self.add_mode.get() == "Tek":
            # Tek görev modu
            self.task_entry.pack(fill="x", pady=(0, 8))
            self.bulk_text.pack_forget()
        else:
            # Toplu görev modu
            self.task_entry.pack_forget()
            self.bulk_text.pack(fill="x", pady=(0, 8))
        
        self.update_add_button_text()
    
    def update_add_button_text(self):
        """Ekle butonunun metnini günceller"""
        if hasattr(self, 'add_button') and self.add_button:
            if self.add_mode.get() == "Toplu":
                self.add_button.configure(text="➕ Toplu Ekle")
            else:
                self.add_button.configure(text="➕ Ekle")
    
    def clear_bulk_placeholder(self):
        """Toplu görev text area'sındaki placeholder'ı temizler"""
        if self.bulk_text:
            current_text = self.bulk_text.get("1.0", "end-1c")
            placeholder = "Her satıra bir görev yazın:\n\n- Görev 1\n- Görev 2\n- Görev 3\n\nveya\n\n1. Görev 1\n2. Görev 2\n3. Görev 3"
            if current_text.strip() == placeholder:
                self.bulk_text.delete("1.0", "end")
    
    def clear_time(self):
        """Saat alanlarını temizler"""
        self.start_hour_var.set("09")
        self.start_min_var.set("00")
        self.end_hour_var.set("10")
        self.end_min_var.set("00")
    
    def add_daily_habits(self):
        """Günlük alışkanlıkları bugünün görevlerine ekler"""
        if not self.habit_manager.habits:
            # Alışkanlık yoksa, alışkanlık ekleme penceresi aç
            self.open_habit_manager()
            return
        
        # Bugün zaten eklenmiş alışkanlıkları kontrol et
        existing_habits = set()
        for task in self.task_manager.tasks:
            # Alışkanlık metinlerini topla
            for habit in self.habit_manager.habits:
                if '\n' in habit.text:
                    lines = [line.strip() for line in habit.text.split('\n') if line.strip()]
                    for line in lines:
                        clean_line = line.strip()
                        if clean_line.startswith('- ') or clean_line.startswith('* ') or clean_line.startswith('• '):
                            clean_line = clean_line[2:].strip()
                        elif clean_line and clean_line[0].isdigit() and len(clean_line) > 1 and clean_line[1] in ['.', ')', '-']:
                            i = 1
                            while i < len(clean_line) and clean_line[i] in ['.', ')', '-', ' ']:
                                i += 1
                            clean_line = clean_line[i:].strip()
                        if clean_line:
                            existing_habits.add(clean_line)
                else:
                    existing_habits.add(habit.text)
        
        # Eğer alışkanlıklar zaten eklenmişse, kullanıcıya seçenek sun
        if existing_habits:
            for task in self.task_manager.tasks:
                if task.text in existing_habits:
                    # Kullanıcıya seçenek sun
                    self.show_habit_add_dialog()
                    return
        
        # Alışkanlıkları ekle
        count = self.habit_manager.add_all_to_tasks(self.task_manager, check_duplicates=True)
        self.refresh_task_list()
        
        # Başarı mesajı
        if count > 0:
            self.show_notification(f"✅ {count} alışkanlık bugünün görevlerine eklendi!")
        else:
            self.show_notification("ℹ️ Tüm alışkanlıklar zaten bugünün görevlerinde!")
    
    def show_habit_add_dialog(self):
        """Alışkanlık ekleme dialogu"""
        dialog = ctk.CTkToplevel(self)
        dialog.title("Günlük Alışkanlıklar")
        dialog.geometry("400x200")
        dialog.configure(fg_color=self.COLORS['bg_primary'])
        dialog.transient(self)
        dialog.grab_set()
        
        content = ctk.CTkFrame(dialog, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=20, pady=20)
        
        message = ctk.CTkLabel(
            content,
            text="Günlük alışkanlıklar zaten bugünün görevlerinde.\nNe yapmak istersiniz?",
            font=ctk.CTkFont(size=14),
            text_color=self.COLORS['text_primary'],
            justify="center"
        )
        message.pack(pady=20)
        
        button_frame = ctk.CTkFrame(content, fg_color="transparent")
        button_frame.pack(fill="x", pady=10)
        
        def add_again():
            count = self.habit_manager.add_all_to_tasks(self.task_manager, check_duplicates=False)
            self.refresh_task_list()
            dialog.destroy()
            self.show_notification(f"✅ {count} alışkanlık tekrar eklendi!")
        
        def manage_habits():
            dialog.destroy()
            self.open_habit_manager()
        
        add_btn = ctk.CTkButton(
            button_frame,
            text="Yine de Ekle",
            command=add_again,
            height=35,
            fg_color=self.COLORS['accent_blue']
        )
        add_btn.pack(fill="x", pady=(0, 5))
        
        manage_btn = ctk.CTkButton(
            button_frame,
            text="Alışkanlıkları Yönet",
            command=manage_habits,
            height=35,
            fg_color=self.COLORS['accent_purple']
        )
        manage_btn.pack(fill="x", pady=(0, 5))
        
        cancel_btn = ctk.CTkButton(
            button_frame,
            text="İptal",
            command=dialog.destroy,
            height=35,
            fg_color=self.COLORS['bg_input']
        )
        cancel_btn.pack(fill="x")
    
    def open_habit_manager(self):
        """Günlük alışkanlık yönetim penceresi"""
        window = ctk.CTkToplevel(self)
        window.title("🔄 Günlük Alışkanlıklar")
        window.geometry("500x600")
        window.configure(fg_color=self.COLORS['bg_primary'])
        window.transient(self)
        window.grab_set()
        
        # Header
        header = ctk.CTkFrame(window, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=20)
        
        title = ctk.CTkLabel(
            header,
            text="🔄 Günlük Alışkanlıklar",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=self.COLORS['text_primary']
        )
        title.pack(anchor="w")
        
        desc = ctk.CTkLabel(
            header,
            text="Bu alışkanlıklar her gün otomatik olarak görevlerinize eklenecek",
            font=ctk.CTkFont(size=11),
            text_color=self.COLORS['text_secondary']
        )
        desc.pack(anchor="w", pady=(5, 0))
        
        # Mod seçimi (Tek / Toplu)
        mode_frame = ctk.CTkFrame(header, fg_color="transparent")
        mode_frame.pack(fill="x", pady=(10, 0))
        
        habit_mode = ctk.StringVar(value="Tek")
        mode_single = ctk.CTkRadioButton(
            mode_frame,
            text="Tek Alışkanlık",
            variable=habit_mode,
            value="Tek",
            font=ctk.CTkFont(size=11)
        )
        mode_single.pack(side="left", padx=(0, 10))
        
        mode_bulk = ctk.CTkRadioButton(
            mode_frame,
            text="Toplu Alışkanlık",
            variable=habit_mode,
            value="Toplu",
            font=ctk.CTkFont(size=11)
        )
        mode_bulk.pack(side="left")
        
        # Form
        form = ctk.CTkFrame(window, fg_color="transparent")
        form.pack(fill="x", padx=20, pady=(0, 20))
        
        # Tek alışkanlık input
        habit_entry = ctk.CTkEntry(
            form,
            placeholder_text="Alışkanlık adı (örn: Sabah Namazı)",
            font=ctk.CTkFont(size=12),
            height=35,
            corner_radius=8,
            border_width=2,
            border_color=self.COLORS['border'],
            fg_color=self.COLORS['bg_input'],
            text_color=self.COLORS['text_primary']
        )
        habit_entry.pack(fill="x", pady=(0, 10))
        
        # Toplu alışkanlık text area
        habit_bulk_text = ctk.CTkTextbox(
            form,
            font=ctk.CTkFont(size=11),
            height=150,
            corner_radius=8,
            border_width=2,
            border_color=self.COLORS['border'],
            fg_color=self.COLORS['bg_input'],
            text_color=self.COLORS['text_primary']
        )
        habit_bulk_text.insert("1.0", "Her satıra bir alışkanlık yazın:\n\nSABAH NAMAZI\nKAHVALTI\nDİŞ FIRÇALAMA\n...")
        habit_bulk_text.pack(fill="x", pady=(0, 10))
        habit_bulk_text.pack_forget()  # Başlangıçta gizli
        
        def switch_habit_mode():
            if habit_mode.get() == "Tek":
                habit_entry.pack(fill="x", pady=(0, 10))
                habit_bulk_text.pack_forget()
            else:
                habit_entry.pack_forget()
                habit_bulk_text.pack(fill="x", pady=(0, 10))
        
        mode_single.configure(command=switch_habit_mode)
        mode_bulk.configure(command=switch_habit_mode)
        
        # Saat
        time_frame = ctk.CTkFrame(form, fg_color="transparent")
        time_frame.pack(fill="x", pady=(0, 10))
        
        hours = [f"{i:02d}" for i in range(24)]
        minutes = ["00", "15", "30", "45"]
        
        h_var = ctk.StringVar(value="06")
        h_menu = ctk.CTkOptionMenu(
            time_frame,
            values=hours,
            variable=h_var,
            width=60,
            height=30
        )
        h_menu.pack(side="left", padx=2)
        
        ctk.CTkLabel(time_frame, text=":", font=ctk.CTkFont(size=12)).pack(side="left", padx=2)
        
        m_var = ctk.StringVar(value="00")
        m_menu = ctk.CTkOptionMenu(
            time_frame,
            values=minutes,
            variable=m_var,
            width=60,
            height=30
        )
        m_menu.pack(side="left", padx=2)
        
        # Öncelik
        p_var = ctk.StringVar(value="Orta")
        p_menu = ctk.CTkOptionMenu(
            form,
            values=["Düşük", "Orta", "Yüksek"],
            variable=p_var,
            width=200,
            height=30
        )
        p_menu.pack(fill="x", pady=(0, 10))
        
        # Kategori
        c_var = ctk.StringVar(value="Genel")
        c_menu = ctk.CTkOptionMenu(
            form,
            values=["İş", "Kişisel", "Alışveriş", "Spor", "Sağlık", "Eğitim", "Genel"],
            variable=c_var,
            width=200,
            height=30
        )
        c_menu.pack(fill="x", pady=(0, 10))
        
        def add_habit():
            if habit_mode.get() == "Tek":
                text = habit_entry.get().strip()
                if not text:
                    return
                
                time_range = f"{h_var.get()}:{m_var.get()}"
                self.habit_manager.add_habit(text, time_range, p_var.get(), c_var.get())
                habit_entry.delete(0, "end")
            else:
                bulk_text = habit_bulk_text.get("1.0", "end-1c").strip()
                if not bulk_text:
                    return
                
                time_range = f"{h_var.get()}:{m_var.get()}" if h_var.get() and m_var.get() else None
                count = self.habit_manager.add_habits_from_text(bulk_text, time_range, p_var.get(), c_var.get())
                habit_bulk_text.delete("1.0", "end")
                self.show_notification(f"✅ {count} alışkanlık eklendi!")
            
            refresh_habits_list()
        
        add_btn = ctk.CTkButton(
            form,
            text="➕ Alışkanlık Ekle",
            command=add_habit,
            height=35,
            fg_color=self.COLORS['accent_cyan']
        )
        add_btn.pack(fill="x")
        habit_entry.bind("<Return>", lambda e: add_habit())
        
        # Placeholder temizleme
        def clear_bulk_placeholder():
            current_text = habit_bulk_text.get("1.0", "end-1c")
            placeholder = "Her satıra bir alışkanlık yazın:\n\nSABAH NAMAZI\nKAHVALTI\nDİŞ FIRÇALAMA\n..."
            if current_text.strip() == placeholder:
                habit_bulk_text.delete("1.0", "end")
        
        habit_bulk_text.bind("<Button-1>", lambda e: clear_bulk_placeholder())
        habit_bulk_text.bind("<FocusIn>", lambda e: clear_bulk_placeholder())
        
        # Liste
        list_frame = ctk.CTkScrollableFrame(
            window,
            fg_color=self.COLORS['bg_secondary'],
            corner_radius=10
        )
        list_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        def refresh_habits_list():
            for widget in list_frame.winfo_children():
                widget.destroy()
            
            for habit in self.habit_manager.habits:
                habit_row = ctk.CTkFrame(list_frame, fg_color=self.COLORS['bg_input'], corner_radius=6)
                habit_row.pack(fill="x", pady=3, padx=5)
                
                text = f"{habit.text}"
                if habit.time_range:
                    text = f"🕐 {habit.time_range} | {text}"
                
                label = ctk.CTkLabel(
                    habit_row,
                    text=text,
                    font=ctk.CTkFont(size=12),
                    anchor="w"
                )
                label.pack(side="left", fill="x", expand=True, padx=10, pady=8)
                
                # Düzenle butonu
                edit_btn = ctk.CTkButton(
                    habit_row,
                    text="✎",
                    width=30,
                    height=30,
                    command=lambda h=habit: edit_habit(h),
                    fg_color=self.COLORS['warning'],
                    hover_color=self.COLORS['accent_blue']
                )
                edit_btn.pack(side="right", padx=2)
                
                del_btn = ctk.CTkButton(
                    habit_row,
                    text="✕",
                    width=30,
                    height=30,
                    command=lambda h=habit: remove_habit(h),
                    fg_color=self.COLORS['danger']
                )
                del_btn.pack(side="right", padx=2)
        
        def edit_habit(habit):
            """Alışkanlık düzenleme penceresi"""
            edit_window = ctk.CTkToplevel(window)
            edit_window.title("✎ Alışkanlık Düzenle")
            edit_window.geometry("400x350")
            edit_window.configure(fg_color=self.COLORS['bg_primary'])
            edit_window.transient(window)
            edit_window.grab_set()
            
            # Form
            edit_form = ctk.CTkFrame(edit_window, fg_color="transparent")
            edit_form.pack(fill="both", expand=True, padx=20, pady=20)
            
            # Alışkanlık adı
            edit_entry = ctk.CTkEntry(
                edit_form,
                font=ctk.CTkFont(size=12),
                height=35,
                corner_radius=8,
                border_width=2,
                border_color=self.COLORS['border'],
                fg_color=self.COLORS['bg_input'],
                text_color=self.COLORS['text_primary']
            )
            edit_entry.insert(0, habit.text)
            edit_entry.pack(fill="x", pady=(0, 15))
            
            # Saat
            edit_time_frame = ctk.CTkFrame(edit_form, fg_color="transparent")
            edit_time_frame.pack(fill="x", pady=(0, 15))
            
            hours = [f"{i:02d}" for i in range(24)]
            minutes = ["00", "15", "30", "45"]
            
            eh_var = ctk.StringVar(value="06")
            em_var = ctk.StringVar(value="00")
            
            if habit.time_range:
                try:
                    h, m = habit.time_range.split(':')
                    eh_var.set(h)
                    em_var.set(m)
                except:
                    pass
            
            eh_menu = ctk.CTkOptionMenu(
                edit_time_frame,
                values=hours,
                variable=eh_var,
                width=60,
                height=30
            )
            eh_menu.pack(side="left", padx=2)
            
            ctk.CTkLabel(edit_time_frame, text=":", font=ctk.CTkFont(size=12)).pack(side="left", padx=2)
            
            em_menu = ctk.CTkOptionMenu(
                edit_time_frame,
                values=minutes,
                variable=em_var,
                width=60,
                height=30
            )
            em_menu.pack(side="left", padx=2)
            
            # Öncelik
            ep_var = ctk.StringVar(value=habit.priority)
            ep_menu = ctk.CTkOptionMenu(
                edit_form,
                values=["Düşük", "Orta", "Yüksek"],
                variable=ep_var,
                width=200,
                height=30
            )
            ep_menu.pack(fill="x", pady=(0, 15))
            
            # Kategori
            ec_var = ctk.StringVar(value=habit.category)
            ec_menu = ctk.CTkOptionMenu(
                edit_form,
                values=["İş", "Kişisel", "Alışveriş", "Spor", "Sağlık", "Eğitim", "Genel"],
                variable=ec_var,
                width=200,
                height=30
            )
            ec_menu.pack(fill="x", pady=(0, 20))
            
            def save_habit():
                text = edit_entry.get().strip()
                if not text:
                    return
                
                time_range = f"{eh_var.get()}:{em_var.get()}" if eh_var.get() and em_var.get() else None
                self.habit_manager.update_habit(habit, text, time_range, ep_var.get(), ec_var.get())
                edit_window.destroy()
                refresh_habits_list()
            
            # Butonlar
            save_btn = ctk.CTkButton(
                edit_form,
                text="💾 Kaydet",
                command=save_habit,
                height=35,
                fg_color=self.COLORS['success']
            )
            save_btn.pack(fill="x", pady=(0, 5))
            
            cancel_btn = ctk.CTkButton(
                edit_form,
                text="İptal",
                command=edit_window.destroy,
                height=35,
                fg_color=self.COLORS['bg_input']
            )
            cancel_btn.pack(fill="x")
            
            edit_entry.focus()
            edit_entry.bind("<Return>", lambda e: save_habit())
        
        def remove_habit(habit):
            self.habit_manager.remove_habit(habit)
            refresh_habits_list()
        
        refresh_habits_list()
        
        # Kapat butonu
        close_btn = ctk.CTkButton(
            window,
            text="Kapat",
            command=window.destroy,
            height=35,
            fg_color=self.COLORS['accent_blue']
        )
        close_btn.pack(fill="x", padx=20, pady=(0, 20))
    
    def add_task(self):
        """Yeni görev ekler (tek veya toplu)"""
        mode = self.add_mode.get()
        
        if mode == "Tek":
            # Tek görev ekleme
            text = self.task_entry.get().strip()
            
            if not text:
                self.task_entry.configure(border_color=self.COLORS['danger'])
                self.after(500, lambda: self.task_entry.configure(border_color=self.COLORS['border']))
                return
            
            # Saat bilgisi
            time_range = None
            sh = self.start_hour_var.get()
            sm = self.start_min_var.get()
            eh = self.end_hour_var.get()
            em = self.end_min_var.get()
            
            if sh and sm and eh and em:
                time_range = f"{sh}:{sm} - {eh}:{em}"
            
            # Görev ekle
            self.task_manager.add_task(
                text,
                time_range,
                self.priority_var.get(),
                self.category_var.get()
            )
            
            # Formu temizle
            self.task_entry.delete(0, "end")
            self.clear_time()
            self.priority_var.set("Orta")
            self.category_var.set("Genel")
            
            # Başarı efekti
            self.task_entry.configure(border_color=self.COLORS['success'])
            self.after(500, lambda: self.task_entry.configure(border_color=self.COLORS['border']))
        
        else:
            # Toplu görev ekleme
            bulk_text = self.bulk_text.get("1.0", "end-1c").strip()
            
            if not bulk_text:
                self.bulk_text.configure(border_color=self.COLORS['danger'])
                self.after(500, lambda: self.bulk_text.configure(border_color=self.COLORS['border']))
                return
            
            # Satırları ayır
            lines = [line.strip() for line in bulk_text.split('\n') if line.strip()]
            
            if not lines:
                return
            
            # Saat bilgisi (tüm görevler için aynı)
            time_range = None
            sh = self.start_hour_var.get()
            sm = self.start_min_var.get()
            eh = self.end_hour_var.get()
            em = self.end_min_var.get()
            
            if sh and sm and eh and em:
                time_range = f"{sh}:{sm} - {eh}:{em}"
            
            # Her satırı ayrı görev olarak ekle
            added_count = 0
            for line in lines:
                # Madde işaretlerini temizle (-, *, •, 1., vb.)
                clean_line = line.strip()
                if clean_line.startswith('- ') or clean_line.startswith('* ') or clean_line.startswith('• '):
                    clean_line = clean_line[2:].strip()
                elif clean_line and clean_line[0].isdigit() and len(clean_line) > 1 and clean_line[1] in ['.', ')', '-']:
                    # "1.", "1)", "1-" gibi formatları temizle
                    i = 1
                    while i < len(clean_line) and clean_line[i] in ['.', ')', '-', ' ']:
                        i += 1
                    clean_line = clean_line[i:].strip()
                
                if clean_line:
                    self.task_manager.add_task(
                        clean_line,
                        time_range,
                        self.priority_var.get(),
                        self.category_var.get()
                    )
                    added_count += 1
            
            # Formu temizle
            self.bulk_text.delete("1.0", "end")
            self.clear_time()
            self.priority_var.set("Orta")
            self.category_var.set("Genel")
            
            # Başarı efekti
            self.bulk_text.configure(border_color=self.COLORS['success'])
            self.after(500, lambda: self.bulk_text.configure(border_color=self.COLORS['border']))
        
        # Listeyi yenile
        self.refresh_task_list()
    
    def refresh_task_list(self):
        """Görev listesini yeniler"""
        # UI henüz oluşturulmamışsa çık
        if self.tasks_container is None:
            return
        
        # Widgetları temizle
        for widget in self.tasks_container.winfo_children():
            widget.destroy()
        
        self.task_widgets.clear()
        self.selected_task = None
        
        # İstatistikleri güncelle
        total_tasks = len(self.task_manager.tasks)
        completed_tasks = sum(1 for t in self.task_manager.tasks if t.completed)
        pending_tasks = total_tasks - completed_tasks
        percentage = self.task_manager.get_completion_percentage()
        
        self.total_card.value_label.configure(text=str(total_tasks))
        self.completed_card.value_label.configure(text=str(completed_tasks))
        self.pending_card.value_label.configure(text=str(pending_tasks))
        self.progress_percentage.configure(text=f"{int(percentage)}%")
        self.progress_bar.set(percentage / 100)
        
        # Görevleri filtrele ve sırala
        tasks_to_show = [t for t in self.task_manager.tasks]
        
        # Filtre (eğer varsa)
        if self.show_completed_var and not self.show_completed_var.get():
            tasks_to_show = [t for t in tasks_to_show if not t.completed]
        
        # Sıralama (eğer varsa)
        if self.sort_var:
            sort_type = self.sort_var.get()
            if sort_type == "Öncelik":
                priority_order = {'Yüksek': 0, 'Orta': 1, 'Düşük': 2}
                tasks_to_show.sort(key=lambda x: priority_order.get(x.priority, 1))
            elif sort_type == "Saat":
                def get_time_key(task):
                    if task.time_range:
                        try:
                            start = task.time_range.split('-')[0].strip()
                            h, m = start.split(':')
                            return int(h) * 60 + int(m)
                        except:
                            return 9999
                    return 9999
                tasks_to_show.sort(key=get_time_key)
            elif sort_type == "Kategori":
                tasks_to_show.sort(key=lambda x: x.category)
        
        # Görevleri göster
        if not tasks_to_show:
            self.show_empty_state()
        else:
            # Her görevi ekle
            for task in tasks_to_show:
                self.create_task_card(task)
            
            # Scrollable frame'i güncelle
            self.tasks_container.update_idletasks()
            self.after(50, lambda: self.tasks_container.update_idletasks())
    
    def show_empty_state(self):
        """Boş durum mesajı"""
        empty = ctk.CTkLabel(
            self.tasks_container,
            text="📝 Henüz görev yok\nYukarıdaki formdan görev ekleyin",
            font=ctk.CTkFont(size=14),
            text_color=self.COLORS['text_muted'],
            justify="center"
        )
        empty.pack(expand=True, pady=30)
    
    def create_task_card(self, task: Task):
        """Not defteri tarzı küçük görev satırı"""
        # Öncelik rengi
        priority_colors = {
            'Yüksek': self.COLORS['priority_high'],
            'Orta': self.COLORS['priority_medium'],
            'Düşük': self.COLORS['priority_low']
        }
        priority_color = priority_colors.get(task.priority, self.COLORS['priority_medium'])
        
        # Basit satır - Çok kompakt tasarım (4 görev sığsın)
        row = ctk.CTkFrame(
            self.tasks_container,
            fg_color=self.COLORS['bg_secondary'],
            corner_radius=2,
            height=32,  # Kullanıcı isteği üzerine boyut ayarlandı
            border_width=0,
            border_color=self.COLORS['border']
        )
        row.pack_propagate(False)
        row.pack(fill="x", padx=1, pady=0)
        
        # Seçim durumu için border (daha belirgin)
        if self.selected_task == task:
            row.configure(border_width=2, border_color=self.COLORS['accent_blue'])
        else:
            row.configure(border_width=1, border_color=self.COLORS['border'])
        
        # Hover efekti için
        def on_enter(e):
            if self.selected_task != task:
                row.configure(border_color=self.COLORS['accent_blue'], border_width=1)
        
        def on_leave(e):
            if self.selected_task != task:
                row.configure(border_color=self.COLORS['border'], border_width=1)
        
        row.bind("<Enter>", on_enter)
        row.bind("<Leave>", on_leave)
        
        # Sol - Checkbox (çok küçük)
        checkbox = ctk.CTkCheckBox(
            row,
            text="",
            width=18,
            height=18,
            corner_radius=2,
            border_width=1,
            fg_color=self.COLORS['success'],
            hover_color=self.COLORS['success_hover'],
            command=lambda: self.toggle_task(task)
        )
        checkbox.pack(side="left", padx=2)
        
        if task.completed:
            checkbox.select()
        
        # Sol - Öncelik çizgisi (çok küçük)
        priority_bar = ctk.CTkFrame(
            row,
            fg_color=priority_color,
            width=1,
            corner_radius=0
        )
        priority_bar.pack(side="left", fill="y", padx=(0, 2))
        
        # Orta - Görev metni ve bilgiler (çok kompakt)
        text_frame = ctk.CTkFrame(row, fg_color="transparent")
        text_frame.pack(side="left", fill="x", expand=True, padx=(0, 1))
        
        # Tek satırda - Saat, kategori ve görev metni
        category_icons = {'İş':'💼','Kişisel':'👤','Alışveriş':'🛒',
                         'Spor':'⚽','Sağlık':'🏥','Eğitim':'📚','Genel':'📝'}
        cat_icon = category_icons.get(task.category, '📝')
        
        # Görev metni (küçük ama okunabilir, tek satır)
        text_style = ctk.CTkFont(size=12, overstrike=task.completed) if task.completed else ctk.CTkFont(size=12)
        text_color = self.COLORS['text_muted'] if task.completed else self.COLORS['text_primary']
        
        task_text = f"{'✓ ' if task.completed else ''}{task.text}"
        
        # Saat varsa ekle
        if task.time_range:
            task_text = f"🕐 {task.time_range} | {cat_icon} {task_text}"
        else:
            task_text = f"{cat_icon} {task_text}"
        
        task_label = ctk.CTkLabel(
            text_frame,
            text=task_text,
            font=text_style,
            text_color=text_color,
            anchor="w",
            cursor="hand2"
        )
        task_label.pack(side="left", fill="x", expand=True)
        
        # Çift tıklama ile düzenleme
        task_label.bind("<Double-Button-1>", lambda e: self.edit_task(task))
        row.bind("<Double-Button-1>", lambda e: self.edit_task(task))
        
        # Sağ - Butonlar (çok küçük)
        buttons_frame = ctk.CTkFrame(row, fg_color="transparent")
        buttons_frame.pack(side="right", padx=1)
        
        # Düzenle butonu (çok küçük)
        edit_btn = ctk.CTkButton(
            buttons_frame,
            text="✎",
            command=lambda: self.edit_task(task),
            width=20,
            height=20,
            corner_radius=2,
            font=ctk.CTkFont(size=10),
            fg_color=self.COLORS['warning'],
            hover_color=self.COLORS['accent_blue']
        )
        edit_btn.pack(side="left", padx=0)
        
        # Sil butonu (çok küçük)
        delete_btn = ctk.CTkButton(
            buttons_frame,
            text="✕",
            command=lambda: self.remove_task(task),
            width=20,
            height=20,
            corner_radius=2,
            font=ctk.CTkFont(size=10),
            fg_color=self.COLORS['danger'],
            hover_color=self.COLORS['danger_hover']
        )
        delete_btn.pack(side="left", padx=0)
        
        # Drag and drop için mouse event'leri (geliştirilmiş)
        def on_drag_start(event):
            # Sadece görev metni üzerinde sürükleme başlat
            if event.widget == task_label or event.widget == text_frame:
                self.drag_start_y = event.y_root
                self.dragged_task = task
                row.configure(border_width=2, border_color=self.COLORS['accent_blue'], fg_color=self.COLORS['bg_card'])
                # Görevi biraz yukarı kaldır (görsel efekt)
                row.lift()
        
        def on_drag_motion(event):
            if self.dragged_task == task and self.drag_start_y is not None:
                # Minimum hareket mesafesi
                if abs(event.y_root - self.drag_start_y) > 10:
                    current_y = event.y_root
                    current_index = self.task_manager.tasks.index(task)
                    
                    # Diğer görevlerin pozisyonunu kontrol et
                    for other_task, other_widget in self.task_widgets.items():
                        if other_task != task and other_widget.winfo_exists():
                            try:
                                widget_y = other_widget.winfo_rooty()
                                widget_height = other_widget.winfo_height()
                                widget_center = widget_y + widget_height // 2
                                other_index = self.task_manager.tasks.index(other_task)
                                
                                if current_y < widget_center and current_index > other_index:
                                    # Yukarı taşı
                                    self.task_manager.move_task(task, "up")
                                    self.refresh_task_list()
                                    self.drag_start_y = current_y
                                    return
                                elif current_y > widget_center and current_index < other_index:
                                    # Aşağı taşı
                                    self.task_manager.move_task(task, "down")
                                    self.refresh_task_list()
                                    self.drag_start_y = current_y
                                    return
                            except:
                                continue
        
        def on_drag_end(event):
            if self.dragged_task == task:
                row.configure(border_width=1, border_color=self.COLORS['border'], fg_color=self.COLORS['bg_secondary'])
            self.dragged_task = None
            self.drag_start_y = None
        
        # Mouse event'lerini bağla (sadece görev metni için)
        task_label.bind("<Button-1>", on_drag_start)
        task_label.bind("<B1-Motion>", on_drag_motion)
        task_label.bind("<ButtonRelease-1>", on_drag_end)
        text_frame.bind("<Button-1>", on_drag_start)
        text_frame.bind("<B1-Motion>", on_drag_motion)
        text_frame.bind("<ButtonRelease-1>", on_drag_end)
        
        # Çift tıklama ile düzenleme
        task_label.bind("<Double-Button-1>", lambda e: self.edit_task(task))
        row.bind("<Double-Button-1>", lambda e: self.edit_task(task))
        
        # Widget mapping
        self.task_widgets[task] = row
    
    def edit_task(self, task: Task):
        """Görev düzenleme penceresi"""
        window = ctk.CTkToplevel(self)
        window.title("✎ Görev Düzenle")
        window.geometry("450x400")
        window.configure(fg_color=self.COLORS['bg_primary'])
        window.transient(self)
        window.grab_set()
        
        # Header
        header = ctk.CTkFrame(window, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=20)
        
        title = ctk.CTkLabel(
            header,
            text="✎ Görev Düzenle",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=self.COLORS['text_primary']
        )
        title.pack(anchor="w")
        
        # Form
        form = ctk.CTkFrame(window, fg_color="transparent")
        form.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Görev metni
        text_label = ctk.CTkLabel(
            form,
            text="Görev:",
            font=ctk.CTkFont(size=12),
            text_color=self.COLORS['text_secondary']
        )
        text_label.pack(anchor="w", pady=(0, 5))
        
        text_entry = ctk.CTkEntry(
            form,
            font=ctk.CTkFont(size=12),
            height=35,
            corner_radius=8,
            border_width=2,
            border_color=self.COLORS['border'],
            fg_color=self.COLORS['bg_input'],
            text_color=self.COLORS['text_primary']
        )
        text_entry.insert(0, task.text)
        text_entry.pack(fill="x", pady=(0, 15))
        
        # Saat
        time_label = ctk.CTkLabel(
            form,
            text="Saat:",
            font=ctk.CTkFont(size=12),
            text_color=self.COLORS['text_secondary']
        )
        time_label.pack(anchor="w", pady=(0, 5))
        
        time_frame = ctk.CTkFrame(form, fg_color="transparent")
        time_frame.pack(fill="x", pady=(0, 15))
        
        hours = [f"{i:02d}" for i in range(24)]
        minutes = ["00", "15", "30", "45"]
        
        # Mevcut saat bilgisini parse et
        start_hour = "09"
        start_min = "00"
        end_hour = "10"
        end_min = "00"
        
        if task.time_range:
            try:
                parts = task.time_range.split('-')
                if len(parts) == 2:
                    start = parts[0].strip()
                    end = parts[1].strip()
                    start_hour, start_min = start.split(':')
                    end_hour, end_min = end.split(':')
            except:
                pass
        
        sh_var = ctk.StringVar(value=start_hour)
        sh_menu = ctk.CTkOptionMenu(
            time_frame,
            values=hours,
            variable=sh_var,
            width=60,
            height=30
        )
        sh_menu.pack(side="left", padx=2)
        
        ctk.CTkLabel(time_frame, text=":", font=ctk.CTkFont(size=12)).pack(side="left", padx=2)
        
        sm_var = ctk.StringVar(value=start_min)
        sm_menu = ctk.CTkOptionMenu(
            time_frame,
            values=minutes,
            variable=sm_var,
            width=60,
            height=30
        )
        sm_menu.pack(side="left", padx=2)
        
        ctk.CTkLabel(time_frame, text="-", font=ctk.CTkFont(size=12)).pack(side="left", padx=5)
        
        eh_var = ctk.StringVar(value=end_hour)
        eh_menu = ctk.CTkOptionMenu(
            time_frame,
            values=hours,
            variable=eh_var,
            width=60,
            height=30
        )
        eh_menu.pack(side="left", padx=2)
        
        ctk.CTkLabel(time_frame, text=":", font=ctk.CTkFont(size=12)).pack(side="left", padx=2)
        
        em_var = ctk.StringVar(value=end_min)
        em_menu = ctk.CTkOptionMenu(
            time_frame,
            values=minutes,
            variable=em_var,
            width=60,
            height=30
        )
        em_menu.pack(side="left", padx=2)
        
        # Öncelik
        priority_label = ctk.CTkLabel(
            form,
            text="Öncelik:",
            font=ctk.CTkFont(size=12),
            text_color=self.COLORS['text_secondary']
        )
        priority_label.pack(anchor="w", pady=(0, 5))
        
        priority_var = ctk.StringVar(value=task.priority)
        priority_menu = ctk.CTkOptionMenu(
            form,
            values=["Düşük", "Orta", "Yüksek"],
            variable=priority_var,
            width=200,
            height=30
        )
        priority_menu.pack(fill="x", pady=(0, 15))
        
        # Kategori
        category_label = ctk.CTkLabel(
            form,
            text="Kategori:",
            font=ctk.CTkFont(size=12),
            text_color=self.COLORS['text_secondary']
        )
        category_label.pack(anchor="w", pady=(0, 5))
        
        category_var = ctk.StringVar(value=task.category)
        category_menu = ctk.CTkOptionMenu(
            form,
            values=["İş", "Kişisel", "Alışveriş", "Spor", "Sağlık", "Eğitim", "Genel"],
            variable=category_var,
            width=200,
            height=30
        )
        category_menu.pack(fill="x", pady=(0, 20))
        
        def save_task():
            text = text_entry.get().strip()
            if not text:
                return
            
            time_range = None
            if sh_var.get() and sm_var.get() and eh_var.get() and em_var.get():
                time_range = f"{sh_var.get()}:{sm_var.get()} - {eh_var.get()}:{em_var.get()}"
            
            self.task_manager.update_task(
                task,
                text,
                time_range,
                priority_var.get(),
                category_var.get()
            )
            
            window.destroy()
            self.refresh_task_list()
        
        # Butonlar
        buttons_frame = ctk.CTkFrame(form, fg_color="transparent")
        buttons_frame.pack(fill="x")
        
        save_btn = ctk.CTkButton(
            buttons_frame,
            text="💾 Kaydet",
            command=save_task,
            height=35,
            fg_color=self.COLORS['success'],
            hover_color=self.COLORS['success_hover']
        )
        save_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        cancel_btn = ctk.CTkButton(
            buttons_frame,
            text="İptal",
            command=window.destroy,
            height=35,
            fg_color=self.COLORS['bg_input'],
            hover_color=self.COLORS['border']
        )
        cancel_btn.pack(side="right", fill="x", expand=True, padx=(5, 0))
        
        text_entry.focus()
        text_entry.bind("<Return>", lambda e: save_task())
    
    def move_task_up(self, task: Task):
        """Görevi yukarı taşır"""
        self.task_manager.move_task(task, "up")
        self.refresh_task_list()
    
    def move_task_down(self, task: Task):
        """Görevi aşağı taşır"""
        self.task_manager.move_task(task, "down")
        self.refresh_task_list()
    
    def handle_keyboard_navigation(self, event):
        """Klavye ile görev seçimi ve taşıma"""
        if self.selected_task is None:
            if self.task_manager.tasks:
                self.selected_task = self.task_manager.tasks[0]
                self.refresh_task_list()
            return
        
        current_index = self.task_manager.tasks.index(self.selected_task)
        
        if event.keysym == "Up" and current_index > 0:
            self.task_manager.move_task(self.selected_task, "up")
            self.selected_task = self.task_manager.tasks[current_index - 1]
            self.refresh_task_list()
        elif event.keysym == "Down" and current_index < len(self.task_manager.tasks) - 1:
            self.task_manager.move_task(self.selected_task, "down")
            self.selected_task = self.task_manager.tasks[current_index + 1]
            self.refresh_task_list()
    
    def handle_tab_navigation(self, event):
        """Tab tuşu ile form alanları arasında geçiş"""
        # Tab navigation için widget sırası
        widgets = [
            self.task_entry if self.add_mode.get() == "Tek" else self.bulk_text,
            self.start_hour_menu,
            self.start_min_menu,
            self.end_hour_menu,
            self.end_min_menu,
            self.priority_menu,
            self.category_menu,
            self.add_button
        ]
        
        current = self.focus_get()
        try:
            current_index = widgets.index(current)
            next_index = (current_index + 1) % len(widgets)
            widgets[next_index].focus()
        except (ValueError, AttributeError):
            # Eğer widget listede yoksa, ilk widget'a git
            if widgets:
                widgets[0].focus()
        
        return "break"  # Tab'ın normal davranışını engelle
    
    def show_notification(self, message: str):
        """Bildirim gösterir"""
        # Basit bir bildirim (geliştirilebilir)
        print(message)  # Şimdilik konsola yazdır
    
    def show_iphone_time_picker(self, parent, current_hour="09", current_min="00", 
                                callback=None, is_start=True):
        """iPhone stili saat seçici popup"""
        popup = ctk.CTkToplevel(parent)
        popup.title("Saat Seç")
        popup.geometry("300x400")
        popup.configure(fg_color=self.COLORS['bg_primary'])
        popup.transient(parent)
        popup.grab_set()
        
        # Header
        header = ctk.CTkFrame(popup, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=15)
        
        title = ctk.CTkLabel(
            header,
            text="Saat Seç" if is_start else "Bitiş Saati",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=self.COLORS['text_primary']
        )
        title.pack()
        
        # Saat ve dakika seçici frame
        picker_frame = ctk.CTkFrame(popup, fg_color="transparent")
        picker_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Saat seçici
        hour_frame = ctk.CTkFrame(picker_frame, fg_color=self.COLORS['bg_secondary'], corner_radius=10)
        hour_frame.pack(side="left", fill="both", expand=True, padx=5)
        
        hour_label = ctk.CTkLabel(
            hour_frame,
            text="Saat",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=self.COLORS['text_secondary']
        )
        hour_label.pack(pady=10)
        
        hour_scroll = ctk.CTkScrollableFrame(
            hour_frame,
            fg_color=self.COLORS['bg_input'],
            corner_radius=8,
            height=250
        )
        hour_scroll.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        hour_var = ctk.StringVar(value=current_hour)
        hour_buttons = []
        for h in range(24):
            hour_str = f"{h:02d}"
            btn = ctk.CTkRadioButton(
                hour_scroll,
                text=hour_str,
                variable=hour_var,
                value=hour_str,
                font=ctk.CTkFont(size=16),
                width=60,
                height=35
            )
            btn.pack(pady=2)
            hour_buttons.append(btn)
            if hour_str == current_hour:
                btn.select()
        
        # Dakika seçici
        min_frame = ctk.CTkFrame(picker_frame, fg_color=self.COLORS['bg_secondary'], corner_radius=10)
        min_frame.pack(side="right", fill="both", expand=True, padx=5)
        
        min_label = ctk.CTkLabel(
            min_frame,
            text="Dakika",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=self.COLORS['text_secondary']
        )
        min_label.pack(pady=10)
        
        min_scroll = ctk.CTkScrollableFrame(
            min_frame,
            fg_color=self.COLORS['bg_input'],
            corner_radius=8,
            height=250
        )
        min_scroll.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        min_var = ctk.StringVar(value=current_min)
        min_buttons = []
        minutes = ["00", "15", "30", "45"]
        for m in minutes:
            btn = ctk.CTkRadioButton(
                min_scroll,
                text=m,
                variable=min_var,
                value=m,
                font=ctk.CTkFont(size=16),
                width=60,
                height=35
            )
            btn.pack(pady=2)
            min_buttons.append(btn)
            if m == current_min:
                btn.select()
        
        # Butonlar
        button_frame = ctk.CTkFrame(popup, fg_color="transparent")
        button_frame.pack(fill="x", padx=20, pady=15)
        
        def apply_time():
            if callback:
                callback(hour_var.get(), min_var.get())
            popup.destroy()
        
        apply_btn = ctk.CTkButton(
            button_frame,
            text="Tamam",
            command=apply_time,
            height=40,
            fg_color=self.COLORS['accent_blue'],
            hover_color=self.COLORS['accent_blue_hover']
        )
        apply_btn.pack(fill="x")
        
        cancel_btn = ctk.CTkButton(
            button_frame,
            text="İptal",
            command=popup.destroy,
            height=35,
            fg_color=self.COLORS['bg_input'],
            hover_color=self.COLORS['border']
        )
        cancel_btn.pack(fill="x", pady=(5, 0))
    
    def toggle_task(self, task: Task):
        """Görev durumunu değiştirir"""
        self.task_manager.toggle_task(task)
        self.refresh_task_list()
    
    def remove_task(self, task: Task):
        """Görev siler"""
        self.task_manager.remove_task(task)
        self.refresh_task_list()


def main():
    """Ana fonksiyon"""
    try:
        app = ModernPlannerApp()
        app.mainloop()
    except Exception as e:
        print(f"Uygulama hatası: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
