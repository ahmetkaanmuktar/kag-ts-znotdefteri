# 📝 Kağıtsız Günlük Planlayıcı

Ultra-modern, şık ve kullanıcı dostu masaüstü günlük planlayıcı uygulaması.

![Dark Mode](https://img.shields.io/badge/Theme-Dark%20Mode-black)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-green)
![UX](https://img.shields.io/badge/UX-Modern-purple)

## ✨ Özellikler

### 🎨 Ultra-Modern Tasarım
- **Material Design Inspired** - Modern, temiz ve profesyonel görünüm
- **Card-Based Layout** - Her bileşen özel olarak tasarlanmış kartlarda
- **Glassmorphism Effects** - Yarı saydam, yumuşak gradient efektler
- **Smooth Animations** - Akıcı geçişler ve hover efektleri
- **Color-Coded Priority** - Yüksek (🔴), Orta (🟡), Düşük (🟢)
- **Smart Badge System** - Saat, kategori ve öncelik göstergeleri
- **Gradient Accent Bars** - Her kart için renkli üst çizgiler
- **Responsive Design** - Pencere boyutuna göre ayarlanabilir

### 📊 Canlı İstatistikler
- **Toplam Görev Kartı** - Eklenen tüm görevler
- **Tamamlanan Kartı** - Bitirilen görevlerin sayısı
- **Bekleyen Kartı** - Henüz tamamlanmamış görevler
- **İlerleme Kartı** - Dinamik yüzde göstergesi ve progress bar

### ⚡ Gelişmiş İşlevsellik
- 📅 **Akıllı Tarih Gösterimi** - Türkçe format (Gün Ay Yıl • Gün Adı)
- ⏰ **Dropdown Saat Seçici** - Kolay saat ve dakika seçimi (15 dakika aralıklar)
- 🎯 **Öncelik Sistemi** - Düşük, Orta, Yüksek (renk kodlu)
- 📁 **7 Kategori** - İş, Kişisel, Alışveriş, Spor, Sağlık, Eğitim, Genel
- ✅ **Checkbox Sistemi** - Anlık tamamlama işaretleme
- 🔄 **4 Sıralama Modu** - Varsayılan, Öncelik, Saat, Kategori
- 👁️ **Akıllı Filtreleme** - Tamamlanmışları göster/gizle
- 💾 **Otomatik Kayıt** - Her değişiklikte anında kayıt
- 🗑️ **Tek Tıkla Silme** - Kolay görev yönetimi
- 🎨 **Boş Durum Ekranı** - Kullanıcı dostu bilgilendirme mesajları

## 🚀 Kurulum ve Çalıştırma

### 1. Python ile Çalıştırma

```bash
# Gerekli kütüphaneleri yükleyin
pip install -r requirements.txt

# Uygulamayı çalıştırın
python planner.py
```

### 2. EXE Dosyası Oluşturma (Önerilen)

#### Windows için Otomatik Yöntem:
```bash
# build_exe.bat dosyasını çift tıklayın
# VEYA terminalde çalıştırın:
build_exe.bat
```

#### Manuel Yöntem:
```bash
# PyInstaller'ı yükleyin
pip install pyinstaller

# EXE dosyasını oluşturun
pyinstaller --onefile --windowed --name "KagitsizGunlukPlanlayici" planner.py

# EXE dosyası dist/ klasöründe oluşturulur
```

**Not:** EXE oluşturduktan sonra, `dist/KagitsizGunlukPlanlayici.exe` dosyasını istediğiniz yere kopyalayabilirsiniz. `tasks.json` dosyası otomatik olarak EXE dosyasının bulunduğu klasörde oluşturulacaktır.

## 📖 Kullanım

### ➕ Görev Ekleme
1. **Görev Adı** alanına görevinizi yazın
2. **Saat Seçimi (Opsiyonel):**
   - Başlangıç ve bitiş saatlerini dropdown menülerden seçin
   - Dakika: 00, 15, 30, 45 seçenekleri
   - "Temizle" butonu ile saat bilgisini kaldırabilirsiniz
3. **Öncelik** dropdown'ından seçin: Düşük, Orta veya Yüksek
4. **Kategori** dropdown'ından seçin: İş, Kişisel, Alışveriş, Spor, Sağlık, Eğitim, Genel
5. **"➕ Görev Ekle"** butonuna basın veya görev adı alanında **Enter** tuşuna basın

### ⏰ Saat Seçimi
- Dropdown menülerden kolay seçim (00-23 saat, 00-15-30-45 dakika)
- Varsayılan: 09:00 - 10:00
- Saat seçimi opsiyonel - boş bırakabilirsiniz
- "Temizle" butonu ile hızlıca sıfırlayın

### ✅ Görev Tamamlama
- Görevin yanındaki checkbox'ı işaretleyin
- Tamamlanan görevler üzeri çizili ve gri olarak görünür
- İlerleme çubuğu otomatik güncellenir

### 🔄 Sıralama ve Filtreleme
- **Sıralama:** Varsayılan, Öncelik, Saat veya Kategori'ye göre
- **Filtreleme:** "Tamamlanmışlar" kutucuğunu işaretleyerek tamamlanan görevleri gizle/göster

### 🗑️ Görev Silme
- Görevin sağ tarafındaki 🗑️ butonuna tıklayın
- Görev kalıcı olarak silinir

### 🎨 Görsel Göstergeler

**Öncelik Renkleri:**
- 🔴 **Yüksek:** Kırmızı kenarlık, üst çizgi ve badge
- 🟡 **Orta:** Turuncu kenarlık, üst çizgi ve badge
- 🟢 **Düşük:** Yeşil kenarlık, üst çizgi ve badge

**Kategori İkonları:**
- 💼 İş | 👤 Kişisel | 🛒 Alışveriş | ⚽ Spor
- 🏥 Sağlık | 📚 Eğitim | 📝 Genel

**İstatistik Kartları:**
- 📊 Mavi - Toplam Görevler
- ✅ Yeşil - Tamamlananlar
- ⏳ Turuncu - Bekleyenler
- 🎯 Mor - İlerleme Yüzdesi

## 💾 Veri Saklama

- Tüm görevler `tasks.json` dosyasına kaydedilir
- Her gün için ayrı kayıt tutulur
- Uygulama kapatıldığında veriler kaybolmaz
- Uygulama açıldığında o günün görevleri otomatik yüklenir

## 🎨 Tasarım Özellikleri

- **Renk Paleti:** Modern mavi-gri tonları
- **Tipografi:** Okunabilir ve şık fontlar
- **Animasyonlar:** Hover efektleri ve geçişler
- **Responsive:** Pencere boyutlandırılabilir
- **Emojiler:** Görsel zenginlik için ikon emoji kullanımı

## 📋 Sistem Gereksinimleri

- **İşletim Sistemi:** Windows 10/11, macOS, Linux
- **Python:** 3.8 veya üzeri (Python ile çalıştırma için)
- **RAM:** Minimum 4GB (Önerilen: 8GB)
- **Ekran Çözünürlüğü:** Minimum 1000x850 (Önerilen: 1920x1080)
- **Depolama:** ~50MB boş alan

## 🔧 Teknik Detaylar

### Kullanılan Teknolojiler
- **Python 3.x** - Ana programlama dili
- **CustomTkinter 5.2+** - Modern GUI framework
- **JSON** - Hafif ve hızlı veri saklama
- **PyInstaller 6.0+** - EXE oluşturma
- **Pillow** - Görsel işleme desteği

### Tasarım Prensipleri
- **Material Design** - Google'ın tasarım dili
- **Card-Based UI** - Modüler ve organize görünüm
- **Color Psychology** - Öncelik ve kategori için anlamlı renkler
- **Whitespace Usage** - Okunabilirlik için bol boşluk
- **Micro-interactions** - Hover efektleri ve animasyonlar
- **Responsive Layout** - Her ekran boyutuna uyum

### Renk Paleti
```
Primary Background:   #0A0E27 (Koyu lacivert)
Secondary Background: #151935 (Orta lacivert)
Card Background:      #1A1F3A (Açık lacivert)
Accent Blue:          #6366F1 (Parlak mavi)
Accent Purple:        #8B5CF6 (Canlı mor)
Accent Cyan:          #06B6D4 (Turkuaz)
Success:              #10B981 (Yeşil)
Warning:              #F59E0B (Turuncu)
Danger:               #EF4444 (Kırmızı)
```

### Proje Yapısı
```
notdefteri/
│
├── planner.py          # Ana uygulama (900+ satır OOP kodu)
├── requirements.txt    # Gerekli kütüphaneler
├── build_exe.bat      # Windows EXE oluşturma scripti
├── README.md          # Detaylı dokümantasyon
└── tasks.json         # Veri dosyası (otomatik oluşur)
```

### Kod Özellikleri
- **OOP Architecture** - Class-based temiz kod
- **Type Hints** - Python 3.8+ type annotations
- **Error Handling** - Kapsamlı hata yönetimi
- **Data Persistence** - Günlük bazlı JSON storage
- **Auto-save** - Her değişiklikte otomatik kayıt
- **Clean Code** - PEP 8 standartlarına uygun

## 🐛 Sorun Giderme

### "ModuleNotFoundError: No module named 'customtkinter'"
```bash
pip install customtkinter
```

### EXE çalışmıyor
- Windows Defender veya antivirüs yazılımınız engellemiş olabilir
- `build_exe.bat` dosyasını **Yönetici olarak çalıştırın**

### Görevler kayboldu
- `tasks.json` dosyasının silinmediğinden emin olun
- Dosya EXE ile aynı klasörde olmalıdır

## 📝 Lisans

Bu proje kişisel kullanım içindir. İstediğiniz gibi değiştirebilir ve kullanabilirsiniz.

## 🙏 Teşekkürler

Bu uygulamayı kullandığınız için teşekkür ederiz! Kağıt israfını azaltarak çevreye katkıda bulunuyorsunuz. 🌱

---

**Geliştirici Notu:** Bu uygulama CustomTkinter kütüphanesi kullanılarak geliştirilmiştir ve modern Python OOP prensipleri ile kodlanmıştır.

