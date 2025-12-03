#!/usr/bin/env python3
"""Debug test - Uygulamayı adım adım test et"""

import customtkinter as ctk
from planner import TaskManager, ModernPlannerApp
from datetime import datetime

print("=== DEBUG TEST BAŞLIYOR ===\n")

# 1. TaskManager testi
print("1. TaskManager test ediliyor...")
tm = TaskManager('tasks.json')
print(f"   Yüklenen görev sayısı: {len(tm.tasks)}")
print(f"   Bugünün tarihi: {datetime.now().date().isoformat()}")

if tm.tasks:
    print("   Görevler:")
    for i, task in enumerate(tm.tasks, 1):
        print(f"   {i}. {task.text}")
else:
    print("   Hiç görev yok! Yeni görev ekleniyor...")
    tm.add_task("Debug Test Görevi", "10:00 - 11:00", "Yüksek", "İş")
    print(f"   Eklendi! Toplam: {len(tm.tasks)}")

print("\n2. Uygulama başlatılıyor...")
print("   Uygulamayı açın ve bir görev eklemeyi deneyin.")
print("   Konsolda debug mesajları göreceksiniz.\n")

try:
    app = ModernPlannerApp()
    app.mainloop()
except Exception as e:
    print(f"\nHATA: {e}")
    import traceback
    traceback.print_exc()

