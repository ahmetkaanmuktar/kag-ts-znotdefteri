#!/usr/bin/env python3
"""Basit test - Sadece görevleri göster"""

import customtkinter as ctk
from planner import TaskManager

# Task manager oluştur
tm = TaskManager('tasks.json')

print(f"Yüklenen görev sayısı: {len(tm.tasks)}")

if tm.tasks:
    print("\nGörevler:")
    for i, task in enumerate(tm.tasks, 1):
        print(f"{i}. {task.text} - {task.priority} - {task.category}")
        print(f"   Saat: {task.time_range}")
        print(f"   Tamamlandı: {task.completed}")
else:
    print("Hiç görev yok!")

# Basit GUI
app = ctk.CTk()
app.title("Görev Test")
app.geometry("600x400")

label = ctk.CTkLabel(app, text=f"Toplam {len(tm.tasks)} görev yüklendi", font=("Arial", 20))
label.pack(pady=20)

# Görevleri göster
for task in tm.tasks:
    task_label = ctk.CTkLabel(app, text=f"• {task.text} ({task.priority})")
    task_label.pack(pady=5)

app.mainloop()

