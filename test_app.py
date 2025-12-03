#!/usr/bin/env python3
"""Test scripti - Görev ekleme ve gösterme testi"""

from planner import TaskManager
from datetime import datetime

# Task manager oluştur
tm = TaskManager('test_tasks.json')

# Bugünün tarihini göster
print(f"Bugün: {datetime.now().date().isoformat()}")

# Birkaç test görevi ekle
print("\nGörev ekleniyor...")
tm.add_task("Test Görevi 1", "09:00 - 10:00", "Yüksek", "İş")
tm.add_task("Test Görevi 2", "14:00 - 15:00", "Orta", "Kişisel")
tm.add_task("Test Görevi 3", None, "Düşük", "Genel")

print(f"\nToplam görev sayısı: {len(tm.tasks)}")
print("\nGörevler:")
for i, task in enumerate(tm.tasks, 1):
    print(f"{i}. {task.text} - {task.priority} - {task.category} - Saat: {task.time_range}")

print("\nTest başarılı!")

