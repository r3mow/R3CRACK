#!/usr/bin/env python3
# R3CRACKER v4.0 - Full screen menu-driven hash cracker
# Kali Linux Edition

import os
import sys
import time
import random
import subprocess
import hashlib
from colorama import Fore, Back, Style, init

init(autoreset=True)

# ============ SABİTLER ============
MATRIX_CHARS = "01アイウエオカキクケコサシスセソタチツテト"

HASH_PATTERNS = {
    "md5":    {"len": 32,  "hashcat": 0,    "hashlib": "md5"},
    "sha1":   {"len": 40,  "hashcat": 100,  "hashlib": "sha1"},
    "sha224": {"len": 56,  "hashcat": 1300, "hashlib": "sha224"},
    "sha256": {"len": 64,  "hashcat": 1400, "hashlib": "sha256"},
    "sha384": {"len": 96,  "hashcat": 10800,"hashlib": "sha384"},
    "sha512": {"len": 128, "hashcat": 1700, "hashlib": "sha512"},
}

DEFAULT_WORDLISTS = [
    "/usr/share/wordlists/rockyou.txt",
    "/usr/share/wordlists/rockyou.txt.gz",
    os.path.expanduser("~/rockyou.txt"),
    os.path.expanduser("~/wordlist.txt"),
]

# ============ TERMINAL YARDIMCILARI ============
def term_size():
    try:
        s = os.get_terminal_size()
        return s.columns, s.lines
    except:
        return 80, 24

def clear():
    os.system("clear")

def hide_cursor():
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

def show_cursor():
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()

def center(text, width=None):
    if width is None:
        width, _ = term_size()
    # ANSI kodlarını saymadan görünür uzunluk
    import re
    visible = re.sub(r'\x1b\[[0-9;]*m', '', text)
    pad = max(0, (width - len(visible)) // 2)
    return " " * pad + text

# ============ EFEKTLER ============
def matrix_rain(duration=1.2):
    cols, lines = term_size()
    end = time.time() + duration
    while time.time() < end:
        line = "".join(random.choice(MATRIX_CHARS) for _ in range(cols))
        line = "".join(c if random.random() > 0.55 else " " for c in line)
        sys.stdout.write(Fore.GREEN + line + "\n")
        sys.stdout.flush()
        time.sleep(0.025)

def type_out(text, delay=0.012, color=Fore.GREEN, newline=True):
    for ch in text:
        sys.stdout.write(color + ch)
        sys.stdout.flush()
        time.sleep(delay)
    if newline:
        print()

def glitch_text(text, iterations=4):
    for _ in range(iterations):
        garbled = "".join(
            c if random.random() > 0.3 else random.choice(MATRIX_CHARS)
            for c in text
        )
        sys.stdout.write("\r" + Fore.RED + garbled)
        sys.stdout.flush()
        time.sleep(0.07)
    sys.stdout.write("\r" + Fore.GREEN + text + "\n")
    sys.stdout.flush()

# ============ HASH TESPİT ============
def detect_hash(h):
    h = h.strip().lower()
    for name, info in HASH_PATTERNS.items():
        if len(h) == info["len"] and all(c in "0123456789abcdef" for c in h):
            return name
    return None

# ============ WORDLIST BUL ============
def find_default_wordlist():
    for d in DEFAULT_WORDLISTS:
        if os.path.exists(d):
            return d
    return None

# ============ KIRMA MOTORLARI ============
def crack_hashlib(target_hash, algo, wordlist):
    """Saf Python wordlist saldırısı - canlı progress bar ile"""
    func = getattr(hashlib, HASH_PATTERNS[algo]["hashlib"])
    try:
        with open(wordlist, "r", errors="ignore") as f:
            total = sum(1 for _ in f)
    except Exception:
        return None, "Wordlist açılamadı"

    cols, _ = term_size()
    bar_width = max(20, min(50, cols - 55))

    start = time.time()
    attempts = 0
    last_update = 0

    with open(wordlist, "r", errors="ignore") as f:
        for line in f:
            word = line.strip()
            if not word:
                continue
            attempts += 1
            if func(word.encode()).hexdigest() == target_hash:
                print()
                return word, None

            if time.time() - last_update > 0.12:
                last_update = time.time()
                speed = attempts / max(time.time() - start, 0.001)
                pct = (attempts / total) * 100
                filled = int(bar_width * attempts / total)
                bar = "█" * filled + "░" * (bar_width - filled)
                sys.stdout.write(
                    Fore.YELLOW + f"\r[▓] {pct:5.1f}% " + Fore.GREEN
                    + f"|{bar}| " + Fore.CYAN
                    + f"{attempts:,}/{total:,} | {speed:,.0f} H/s | {word[:24]:<24}"
                )
                sys.stdout.flush()

    print()
    return None, "Parola bulunamadı"

def crack_hashcat(target_hash, algo, wordlist=None, mask=None):
    """Hashcat ile GPU saldırısı"""
    hc_mode = HASH_PATTERNS[algo]["hashcat"]
    if mask:
        cmd = ["hashcat", "-m", str(hc_mode), "-a", "3", target_hash, mask,
               "--force", "--quiet", "--potfile-disable"]
    else:
        cmd = ["hashcat", "-m", str(hc_mode), "-a", "0", target_hash, wordlist,
               "--force", "--quiet", "--potfile-disable"]

    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
        out = proc.stdout + proc.stderr
        # hashcat showcrack ile gerçek sonucu al
        showcrack = subprocess.run(
            ["hashcat", "-m", str(hc_mode), target_hash, "--show",
             "--potfile-disable"],
            capture_output=True, text=True, timeout=30
        )
        for line in showcrack.stdout.splitlines():
            if target_hash in line and ":" in line:
                return line.split(":")[-1].strip(), None
        if out.strip():
            print(Fore.YELLOW + out[:500])
        return None, "Parola bulunamadı"
    except subprocess.TimeoutExpired:
        return None, "Zaman aşımı"
    except FileNotFoundError:
        return None, "hashcat bulunamadı (sudo apt install hashcat)"

# ============ BANNER ============
def banner():
    return f"""{Fore.GREEN}
    ██████╗ ██████╗  ██████╗██████╗  █████╗  ██████╗██╗  ██╗
    ██╔══██╗╚════██╗██╔════╝██╔══██╗██╔══██╗██╔════╝██║ ██╔╝
    ██████╔╝ █████╔╝██║     ██████╔╝███████║██║     █████╔╝
    ██╔══██╗ ╚═══██╗██║     ██╔══██╗██╔══██║██║     ██╔══██╗
    ██║  ██║██████╔╝╚██████╗██║  ██║██║  ██║╚██████╗██║  ██║
    ╚═╝  ╚═╝╚═════╝  ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝
{Style.RESET_ALL}"""

# ============ MENÜ ÇİZİMİ ============
def draw_menu(selected, hash_value=None, algo=None, wordlist=None):
    """Ana menüyü çizer. selected = index"""
    clear()
    cols, _ = term_size()

    print(banner())
    print(center(f"{Fore.CYAN}════════════════════════════════════════════════════{Style.RESET_ALL}"))
    print(center(f"{Fore.MAGENTA}R3CRACKER v4.0  •  'The password is the key'{Style.RESET_ALL}"))
    print(center(f"{Fore.CYAN}════════════════════════════════════════════════════{Style.RESET_ALL}"))
    print()

    # Durum paneli
    print(center(f"{Fore.BLACK}{Back.GREEN} DURUM {Style.RESET_ALL}"))
    print()
    h_disp = (hash_value[:32] + "...") if hash_value and len(hash_value) > 32 else (hash_value or "-")
    print(center(f"{Fore.WHITE}Hedef Hash  : {Fore.YELLOW}{h_disp}{Style.RESET_ALL}"))
    print(center(f"{Fore.WHITE}Algoritma   : {Fore.YELLOW}{algo.upper() if algo else 'yok'}{Style.RESET_ALL}"))
    wl_disp = os.path.basename(wordlist) if wordlist else "yok"
    print(center(f"{Fore.WHITE}Wordlist    : {Fore.YELLOW}{wl_disp}{Style.RESET_ALL}"))
    print()

    # Menü öğeleri
    items = [
        ("1", "Hash Gir / Değiştir", "Enter tuşu ile hash yaz"),
        ("2", "Wordlist Seç", "Dosya yolu veya varsayılan"),
        ("3", "Saldırıyı Başlat", "Wordlist ile kır"),
        ("4", "Mask Saldırısı (Hashcat)", "Örn: ?d?d?d?d"),
        ("5", "Hashcat ile Kır (GPU)", "Wordlist + GPU"),
        ("6", "Hash Algoritmasını Seç", "Otomatik veya manuel"),
        ("0", "Çıkış", "Programı kapat"),
    ]

    box_width = 56
    top = "╔" + "═" * box_width + "╗"
    bot = "╚" + "═" * box_width + "╝"
    print(center(Fore.CYAN + top))
    for i, (key, title, desc) in enumerate(items):
        is_sel = (i == selected)
        if is_sel:
            line = f"║ {Fore.BLACK}{Back.GREEN}▶ [{key}] {title:<32}{Style.RESET_ALL}{Fore.CYAN} ║"
        else:
            line = f"║ {Fore.YELLOW}[{key}]{Fore.WHITE} {title:<35}{Fore.CYAN} ║"
        print(center(line))
        if is_sel:
            d = f"║ {' ' * 6}{Fore.CYAN}{desc:<{box_width-6}}{Style.RESET_ALL}{Fore.CYAN} ║"
            print(center(d))
    print(center(Fore.CYAN + bot))
    print()
    print(center(f"{Fore.CYAN}[↑↓] Gezin  [Enter] Seç  [1-6/0] Kısayol  [Ctrl+C] Çıkış{Style.RESET_ALL}"))


def get_key():
    """Tek tuş okur (enter, arrow, vs)."""
    import termios, tty
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
        if ch == "\x1b":
            ch2 = sys.stdin.read(1)
            if ch2 == "[":
                ch3 = sys.stdin.read(1)
                if ch3 == "A": return "UP"
                if ch3 == "B": return "DOWN"
                if ch3 == "C": return "RIGHT"
                if ch3 == "D": return "LEFT"
            return "ESC"
        if ch == "\r" or ch == "\n":
            return "ENTER"
        return ch
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)


# ============ EKRAN AKIŞLARI ============
def screen_input_hash():
    clear()
    print(banner())
    print(center(Fore.CYAN + "═══ HASH GİRİŞİ ═══" + Style.RESET_ALL))
    print()
    print(center(Fore.WHITE + "Kırmak istediğin hash'i yapıştır:" + Style.RESET_ALL))
    print()
    h = input(center(Fore.YELLOW + "➤ " + Fore.WHITE)).strip()
    if not h:
        return None, None
    algo = detect_hash(h)
    if not algo:
        print()
        print(center(Fore.RED + "[!] Bilinmeyen hash formatı!" + Style.RESET_ALL))
        print(center(Fore.YELLOW + "Desteklenen: MD5, SHA1, SHA224, SHA256, SHA384, SHA512" + Style.RESET_ALL))
        time.sleep(2)
        return h, None
    print()
    print(center(Fore.GREEN + f"[+] Tespit edilen algoritma: {algo.upper()}" + Style.RESET_ALL))
    time.sleep(1)
    return h, algo


def screen_select_wordlist(current):
    clear()
    print(banner())
    print(center(Fore.CYAN + "═══ WORDLIST SEÇİMİ ═══" + Style.RESET_ALL))
    print()

    # Mevcut ve varsayılan wordlistler
    candidates = []
    if current:
        candidates.append(("Mevcut", current))
    for d in DEFAULT_WORDLISTS:
        if os.path.exists(d) and d not in [c[1] for c in candidates]:
            candidates.append(("Varsayılan", d))

    # Yaygın dizinlerdeki .txt dosyaları
    for search_dir in ["/usr/share/wordlists", os.path.expanduser("~")]:
        if os.path.isdir(search_dir):
            try:
                for f in os.listdir(search_dir):
                    full = os.path.join(search_dir, f)
                    if f.endswith(".txt") and os.path.isfile(full):
                        if full not in [c[1] for c in candidates]:
                            candidates.append(("Bulundu", full))
            except Exception:
                pass

    if candidates:
        print(center(Fore.WHITE + "Mevcut wordlistler:" + Style.RESET_ALL))
        print()
        for i, (label, path) in enumerate(candidates, 1):
            size = "-"
            try:
                sz = os.path.getsize(path)
                size = f"{sz/1024/1024:.1f} MB" if sz > 1024*1024 else f"{sz/1024:.1f} KB"
            except Exception:
                pass
            print(center(f"  {Fore.YELLOW}[{i}]{Fore.WHITE} {label}: {path} {Fore.CYAN}({size}){Style.RESET_ALL}"))
        print()

    print(center(Fore.WHITE + "Numara seç veya tam dosya yolu yaz:" + Style.RESET_ALL))
    print(center(Fore.CYAN + "(boş bırak = vazgeç)" + Style.RESET_ALL))
    print()
    choice = input(center(Fore.YELLOW + "➤ " + Fore.WHITE)).strip()
    if not choice:
        return current
    if choice.isdigit() and 1 <= int(choice) <= len(candidates):
        return candidates[int(choice) - 1][1]
    if os.path.exists(choice):
        return choice
    print()
    print(center(Fore.RED + "[!] Bulunamadı: " + choice + Style.RESET_ALL))
    time.sleep(1.5)
    return current


def screen_select_algo(current):
    clear()
    print(banner())
    print(center(Fore.CYAN + "═══ ALGORİTMA SEÇİMİ ═══" + Style.RESET_ALL))
    print()
    algos = list(HASH_PATTERNS.keys())
    print(center(Fore.WHITE + "Algoritma seç:" + Style.RESET_ALL))
    print()
    for i, a in enumerate(algos, 1):
        mark = Fore.GREEN + " ← mevcut" if a == current else ""
        print(center(f"  {Fore.YELLOW}[{i}]{Fore.WHITE} {a.upper():<8} {Fore.CYAN}({HASH_PATTERNS[a]['len']} karakter){mark}{Style.RESET_ALL}"))
    print()
    print(center(Fore.YELLOW + "[A] Otomatik (hash uzunluğundan tespit)" + Style.RESET_ALL))
    print()
    choice = input(center(Fore.YELLOW + "➤ " + Fore.WHITE)).strip().lower()
    if choice == "a":
        return None
    if choice.isdigit() and 1 <= int(choice) <= len(algos):
        return algos[int(choice) - 1]
    return current


def screen_attack(hash_value, algo, wordlist, use_hashcat=False, mask=None):
    clear()
    print(banner())
    title = "═══ SALDIRI ═══" if not mask else "═══ MASK SALDIRISI ═══"
    print(center(Fore.CYAN + title + Style.RESET_ALL))
    print()

    if not hash_value:
        print(center(Fore.RED + "[!] Önce hash gir (menü 1)" + Style.RESET_ALL))
        time.sleep(2)
        return
    if not algo:
        print(center(Fore.RED + "[!] Algoritma yok. Hash formatını kontrol et." + Style.RESET_ALL))
        time.sleep(2)
        return
    if not mask and not wordlist:
        print(center(Fore.RED + "[!] Wordlist yok. Menü 2'den seç." + Style.RESET_ALL))
        time.sleep(2)
        return

    print(center(f"{Fore.WHITE}Hedef     : {Fore.YELLOW}{hash_value[:40]}{'...' if len(hash_value)>40 else ''}{Style.RESET_ALL}"))
    print(center(f"{Fore.WHITE}Algoritma : {Fore.YELLOW}{algo.upper()}{Style.RESET_ALL}"))
    if mask:
        print(center(f"{Fore.WHITE}Mask      : {Fore.YELLOW}{mask}{Style.RESET_ALL}"))
    else:
        print(center(f"{Fore.WHITE}Wordlist  : {Fore.YELLOW}{wordlist}{Style.RESET_ALL}"))
    print(center(f"{Fore.WHITE}Motor     : {Fore.YELLOW}{'hashcat' if (use_hashcat or mask) else 'python'}{Style.RESET_ALL}"))
    print()
    glitch_text("       [ INITIATING ATTACK SEQUENCE ]", 3)
    print()

    start = time.time()
    if use_hashcat or mask:
        result, err = crack_hashcat(hash_value, algo, wordlist=wordlist, mask=mask)
    else:
        result, err = crack_hashlib(hash_value, algo, wordlist)

    elapsed = time.time() - start
    print()
    if result:
        print(center(Fore.GREEN + "╔════════════════════════════════════════╗" + Style.RESET_ALL))
        print(center(Fore.GREEN + "║           >>> CRACKED <<<              ║" + Style.RESET_ALL))
        print(center(Fore.GREEN + "╠════════════════════════════════════════╣" + Style.RESET_ALL))
        print(center(f"{Fore.GREEN}║  PAROLA: {Fore.YELLOW}{result:<29}{Fore.GREEN}║{Style.RESET_ALL}"))
        print(center(f"{Fore.GREEN}║  SÜRE  : {Fore.YELLOW}{elapsed:<29.2f}{Fore.GREEN}║{Style.RESET_ALL}"))
        print(center(Fore.GREEN + "╚════════════════════════════════════════╝" + Style.RESET_ALL))
    else:
        print(center(Fore.RED + f"✗ {err or 'Parola bulunamadı'}" + Style.RESET_ALL))
    print()
    print(center(Fore.CYAN + "Devam etmek için bir tuşa bas..." + Style.RESET_ALL))
    get_key()


def screen_mask_attack(hash_value, algo):
    clear()
    print(banner())
    print(center(Fore.CYAN + "═══ MASK SALDIRISI ═══" + Style.RESET_ALL))
    print()
    if not hash_value or not algo:
        print(center(Fore.RED + "[!] Önce hash gir ve algoritma seç." + Style.RESET_ALL))
        time.sleep(2)
        return None

    print(center(Fore.WHITE + "Mask örnekleri:" + Style.RESET_ALL))
    print(center(f"{Fore.YELLOW}?d?d?d?d{Fore.WHITE}   = 4 hane rakam" + Style.RESET_ALL))
    print(center(f"{Fore.YELLOW}?l?l?l?l{Fore.WHITE}   = 4 hane küçük harf" + Style.RESET_ALL))
    print(center(f"{Fore.YELLOW}?a?a?a?a?a{Fore.WHITE} = 5 hane her şey" + Style.RESET_ALL))
    print(center(f"{Fore.YELLOW}pass?d?d{Fore.WHITE}  = pass00..pass99" + Style.RESET_ALL))
    print(center(f"{Fore.CYAN}?d=0-9  ?l=a-z  ?u=A-Z  ?s=sembol  ?a=tümü" + Style.RESET_ALL))
    print()
    mask = input(center(Fore.YELLOW + "Mask ➤ " + Fore.WHITE)).strip()
    return mask if mask else None


# ============ ANA DÖNGÜ ============
def main_loop():
    # Durum
    hash_value = None
    algo = None
    wordlist = find_default_wordlist()
    selected = 0

    # Intro
    clear()
    print(banner())
    print()
    print(center(Fore.GREEN + "R3CRACKER v4.0 başlatılıyor..." + Style.RESET_ALL))
    time.sleep(0.3)
    matrix_rain(1.0)
    clear()

    hide_cursor()
    try:
        while True:
            draw_menu(selected, hash_value, algo, wordlist)
            key = get_key()

            if key == "UP":
                selected = (selected - 1) % 7
            elif key == "DOWN":
                selected = (selected + 1) % 7
            elif key in "1234560":
                selected = int(key) if key != "0" else 6
            elif key == "ENTER":
                action = selected
                show_cursor()

                if action == 0:  # hash gir
                    h, a = screen_input_hash()
                    if h:
                        hash_value = h
                        if a:
                            algo = a
                        elif algo is None:
                            algo = None
                elif action == 1:  # wordlist
                    wordlist = screen_select_wordlist(wordlist)
                elif action == 2:  # başlat
                    screen_attack(hash_value, algo, wordlist, use_hashcat=False)
                elif action == 3:  # mask
                    mask = screen_mask_attack(hash_value, algo)
                    if mask:
                        screen_attack(hash_value, algo, wordlist, use_hashcat=True, mask=mask)
                elif action == 4:  # hashcat
                    screen_attack(hash_value, algo, wordlist, use_hashcat=True)
                elif action == 5:  # algoritma
                    new_a = screen_select_algo(algo)
                    if new_a is not None:
                        algo = new_a
                elif action == 6:  # çıkış
                    break

                hide_cursor()

        # Çıkış ekranı
        clear()
        print(banner())
        print()
        print(center(Fore.GREEN + "Görüşürüz. 🕶️" + Style.RESET_ALL))
        print()
    finally:
        show_cursor()


if __name__ == "__main__":
    try:
        main_loop()
    except KeyboardInterrupt:
        show_cursor()
        print()
        print(Fore.RED + "\n[!] İptal edildi." + Style.RESET_ALL)
        sys.exit(130)
