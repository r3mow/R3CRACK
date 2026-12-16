# R3CRACK
Hash Crack Tool With Matrix Theme


# R3CRACK

### Movie-style hash cracker for Kali Linux

**Terminalden komut yazmak yok. 1-2-3 tuşlarıyla gezilen tam ekran arayüz.**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Platform](https://img.shields.io/badge/Platform-Kali%20Linux-557C94?style=for-the-badge&logo=linux&logoColor=white)](https://kali.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Made by](https://img.shields.io/badge/Author-r3mow-red?style=for-the-badge&logo=github)](https://github.com/r3mow)

</div>

---

## 🎬 Nedir?

**R3CRACK**, Kali Linux için yazılmış, filmlerdeki hacker sahneleri gibi çalışan bir **hash kırma aracıdır**. Matrix yağmuru, typewriter efekti, glitch animasyonları, canlı progress bar ve tam ekran menü arayüzü içerir.

Terminalden `hashcat -m 0 ...` gibi komutlar yazmana gerek yok. Menüde:


╔════════════════════════════════════════════════════════╗
║ ▶ [1] Hash Gir / Değiştir ║
║ [2] Wordlist Seç ║
║ [3] Saldırıyı Başlat ║
║ [4] Mask Saldırısı (Hashcat) ║
║ [5] Hashcat ile Kır (GPU) ║
║ [6] Hash Algoritmasını Seç ║
║ [0] Çıkış ║
╚════════════════════════════════════════════════════════╝



**↑ ↓** ile gezin, **1-6** kısayolları ile seç, **Enter** ile çalıştır.

---

## ✨ Özellikler

| Özellik | Açıklama |
|---------|----------|
| 🟢 **Tam ekran menü** | Ok tuşları ve 1-6 kısayolları ile gezinme |
| 🟢 **Matrix yağmuru** | Açılışta animasyonlu yeşil karakterler |
| 🟢 **Otomatik hash tespit** | Uzunluktan MD5/SHA1/SHA224/SHA256/SHA384/SHA512 |
| 🟢 **Wordlist saldırısı** | Saf Python motoru, kurulum gerektirmez |
| 🟢 **Canlı progress bar** | `[▓] 45.2% |████░░░░| 123k/274k | 892k H/s` |
| 🟢 **Mask saldırısı** | `?d?d?d?d` gibi maskelerle hashcat'e devretme |
| 🟢 **Hashcat entegrasyonu** | GPU gücüyle hızlı kırma |
| 🟢 **Typewriter & glitch** | Filmlerdeki gibi yazı efektleri |
| 🟢 **Türkçe arayüz** | Tüm mesajlar Türkçe |
| 🟢 **Ctrl+C güvenli çıkış** | Terminal imleci düzgün geri gelir |

---

## Kurulum

### 1. Repoyu klonla

```
git clone https://github.com/r3mow/R3CRACK.git && cd R3CRACK
```

### 2. Bağımlılıkları yükle

```
pip3 install colorama
```

### 3. (Opsiyonel) Hashcat + rockyou

```bash
sudo apt install hashcat -y && sudo gunzip /usr/share/wordlists/rockyou.txt.gz
```

### 4. Çalıştır

```
chmod +x r3crack.py && python3 r3crack.py
```

---

Açılan menüden:

    1 → kırmak istediğin hash'i yapıştır. Algoritma otomatik tespit edilir.

    2 → wordlist seç. rockyou.txt otomatik bulunur, listeden numarayla seçebilirsin.

    3 → saldırıyı başlat. Canlı progress bar ile kırar.

    Parola bulunursa yeşil kutuda gösterilir.


  ### Örnek akış

  1  →  5f4dcc3b5aa765d61d8327deb882cf99
      [+] Tespit edilen algoritma: MD5

2  →  1  (rockyou.txt)

3  →  [▓] 100.0% |████████████████████| 14344392/14344392

      ╔════════════════════════════════════════╗
      ║           >>> CRACKED <<<              ║
      ╠════════════════════════════════════════╣
      ║  PAROLA: password                      ║
      ║  SÜRE  : 2.47                          ║
      ╚════════════════════════════════════════╝


### 🧪 Test Hash'leri

password	MD5	5f4dcc3b5aa765d61d8327deb882cf99
admin	SHA256	8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918
123456	SHA1	7c4a8d09ca3762af61e59520943dc26494f8941b


⚠️ Yasal Uyarı

    Bu araç yalnızca eğitim ve yetkili test amaçlıdır.

    Yalnızca kendi hash'lerinde veya yazılı izin aldığın sistemlerde kullan. Başkalarının hesaplarına, sistemlerine veya verilerine karşı kullanmak yasa dışıdır ve Türkiye'de TCK 243/244, ABD'de CFAA, AB'de ilgili siber suç mevzuatı kapsamında suçtur.

    Geliştirici (r3mow) kötüye kullanımdan sorumlu tutulamaz. Kullanım sorumluluğu tamamen kullanıcıya aittir.


<div align="center">

Yapımcı: r3mow
text

"the password is the key"

⭐ Beğendiysen yıldız vermeyi unutma!
</div> ```
