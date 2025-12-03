#!/usr/bin/env python3
"""Minimal test - Sadece görev kartlarını göster"""

import customtkinter as ctk

app = ctk.CTk()
app.title("Test")
app.geometry("800x600")
ctk.set_appearance_mode("dark")

# Ana frame
main = ctk.CTkFrame(app, fg_color="#0A0E27")
main.pack(fill="both", expand=True, padx=20, pady=20)

# Başlık
title = ctk.CTkLabel(main, text="Test Görev Listesi", font=("Arial", 20, "bold"))
title.pack(pady=10)

# Scrollable frame
scroll_frame = ctk.CTkScrollableFrame(main, fg_color="#151935")
scroll_frame.pack(fill="both", expand=True, pady=10)

# 5 test kartı ekle
for i in range(1, 6):
    card = ctk.CTkFrame(
        scroll_frame,
        fg_color="#1A1F3A",
        corner_radius=15,
        border_width=3,
        border_color="#6366F1"
    )
    card.pack(fill="x", padx=15, pady=12)
    
    # Accent bar
    accent = ctk.CTkFrame(card, fg_color="#6366F1", height=5)
    accent.pack(fill="x")
    
    # İçerik
    content = ctk.CTkFrame(card, fg_color="transparent")
    content.pack(fill="both", padx=25, pady=20)
    
    label = ctk.CTkLabel(
        content,
        text=f"Test Görevi {i}",
        font=("Arial", 16, "bold"),
        anchor="w"
    )
    label.pack(fill="x")
    
    detail = ctk.CTkLabel(
        content,
        text=f"Bu {i}. test kartıdır",
        font=("Arial", 12),
        text_color="#94A3B8"
    )
    detail.pack(anchor="w", pady=(5, 0))

app.mainloop()

