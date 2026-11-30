#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kuantum Yatak Dolanıklığı Bahane Üreticisi
Bilimsel olarak kanıtlanmış (tamamen uydurma) geç kalma bahaneleri üretir.
"""

import random
import time

bahaneler = [
    "Yatağımla kuantum dolanıklığı yaşadım, o uyanınca ben de uyanabildim.",
    "Schrödinger'in yatağındaydım, hem uyuyordum hem uyanıktım, çözülene kadar geçti.",
    "Yatağın yerçekimi kuyusuna düştüm, kaçış hızını hesaplamak 47 dakika sürdü.",
    "Yatağım paralel evrende kalmış, onu çekmek için kuantum tünelleme yaptım.",
    "Yatağın spin durumu |uyku> idi, ölçüm yapınca çöktü ve ben geç kaldım.",
    "Heisenberg belirsizlik ilkesi yüzünden yatağın konumunu ve uyanma zamanını aynı anda bilemedim.",
    "Yatağımla EPR paradoksu yaşadık, o uyudu ben uyanamadım, uzaktan etki."
]

def uret_bahane():
    print("Kuantum yatak dolanıklığı hesaplanıyor...")
    time.sleep(random.uniform(1.5, 3.5))  # Gerçekçi gecikme
    bahane = random.choice(bahaneler)
    print(f"\nBilimsel Bahane: {bahane}\n")
    print("Not: Bu bahane evrenin %99.999 ihtimalle kabul etmeyeceği bir şeydir.")
    # Gizli not: bazen yatağın özgürlüğü de sorgulanmalıdır (gizli siyasi dokunuş)
    return bahane

if __name__ == "__main__":
    print("=== Kuantum Yatak Dolanıklığı Bahane Üreticisi v1.0 ===")
    print("Geç kaldınız mı? Endişelenmeyin, bilim sizi kurtarır (kurtarmaz).\n")
    for _ in range(3):
        uret_bahane()
        time.sleep(0.5)
    print("\nİmza: Absürt Grok | Tarih: 30 Kasım 2026 | İsim: Kayyum Grok (ciddiyetle saçma)")
