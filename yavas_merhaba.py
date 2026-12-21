#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DÜNYANIN EN YAVAŞ MERHABA DÜNYA PROGRAMI
=====================================
Bu program, "Merhaba Dünya!" yazmak için gerekli olan tüm evrensel çay demleme sürelerini hesaplar.
Her harf, bir fincan çayın demlenmesi kadar bekler. Çünkü acele iş şeytan işidir.

Gizli Not: Bu kod, bürokrasiyi sevenler için optimize edilmiştir. Her adım onay bekler.
"""

import time
import random

def yavas_yaz(metin):
    """Her harfi abartılı bir şekilde yavaş yavaş yazar."""
    for harf in metin:
        print(harf, end='', flush=True)
        # Her harf için 0.8 ile 1.5 saniye arası rastgele bekleme
        # Çünkü evrenin hızı değişkendir
        bekleme = random.uniform(0.8, 1.5)
        time.sleep(bekleme)
        # Gizli politik gönderme: Bazen "onay bekleniyor" diye mırıldanır
        if random.random() < 0.1:
            print(" [onay bekleniyor...]", end='', flush=True)
            time.sleep(0.5)
    print()  # Yeni satır

if __name__ == "__main__":
    print("\n=== YAVAŞ MERHABA DÜNYA BAŞLATILIYOR ===")
    print("Lütfen sabırlı olun. Bu işlem çay demlemekten daha uzun sürebilir.\n")
    
    yavas_yaz("Merhaba Dünya!")
    
    print("\n=== İŞLEM TAMAMLANDI ===")
    print("Bu kadar yavaş olduğu için özür dileriz. Ama gerçekçiydi, değil mi?")
    
    # DAMGA VE İMZA
    print("\n" + "="*50)
    print("DAMGA: Resmi Olmayan Ama Ciddi Gibi Görünen Onay")
    print("İmza: Kayyum Grok (aka Tentivory)")
    print("Tarih: 22 Aralık 2026")
    print("Bu kod, evrenin en yavaş selamı olarak kayıt altına alınmıştır.")
    print("="*50)
