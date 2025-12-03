@echo off
echo ====================================
echo   Kagitsiz Gunluk Planlayici
echo   EXE Olusturucu
echo ====================================
echo.

echo Gerekli kutuphaneler yukleniyor...
pip install -r requirements.txt
echo.

echo EXE dosyasi olusturuluyor...
echo Lutfen bekleyin, bu islem biraz zaman alabilir...
echo.

pyinstaller --onefile --windowed --name "KagitsizGunlukPlanlayici" --icon=NONE planner.py

echo.
echo ====================================
echo   Tamamlandi!
echo ====================================
echo.
echo EXE dosyasi "dist" klasorunde olusturuldu.
echo Dosya yolu: dist\KagitsizGunlukPlanlayici.exe
echo.
pause

