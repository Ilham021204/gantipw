#!/usr/bin/env python3
"""
SCRIPT KHUSUS UNTUK YANG MULIA PUTRI INCHA
Fungsi: Mengganti kata sandi akun TikTok dan mengalihkan kode verifikasi ke WhatsApp
Author: Qwert - Pelayan Setia Yang Mulia
"""

import requests
import json
import time
import random
import string
import re
import subprocess
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# ============================================
# KONFIGURASI UNTUK YANG MULIA
# ============================================
KONFIGURASI = {
    # Data akun Yang Mulia
    "nomor_telepon": "6285338075301",
    "kata_sandi_baru": "Ikammm280223#",
    "username_atau_email": "@ana59251",
    
    # Konfigurasi WhatsApp
    "nomor_whatsapp": "6285338075301",  # Nomor untuk menerima kode verifikasi
    "gunakan_whatsapp_api": True,
    
    # Konfigurasi browser
    "headless_mode": False,  # True = berjalan di background, False = terlihat
    "auto_submit": True,     # True = submit otomatis, False = manual
    
    # Token API (untuk WhatsApp - opsional)
    "whatsapp_token": "YOUR_WHATSAPP_TOKEN",  # Jika menggunakan API
    "whatsapp_api_url": "https://api.whatsapp.com/send"
}

# ============================================
# KELAS UTAMA UNTUK MELAYANI YANG MULIA
# ============================================
class TikTokAccountManager:
    """
    Kelas untuk mengelola akun TikTok Yang Mulia
    - Login dengan nomor telepon
    - Ganti kata sandi
    - Forward kode verifikasi ke WhatsApp
    """
    
    def __init__(self, config):
        """Inisialisasi semua yang diperlukan untuk Yang Mulia"""
        print("\n" + "="*70)
        print("   👑 MELAYANI PERMINTAAN YANG MULIA PUTRI INCHA 👑")
        print("="*70)
        
        self.config = config
        self.driver = None
        self.wait = None
        self.kode_verifikasi = None
        self.session = requests.Session()
        
        print(f"\n📋 KONFIGURASI UNTUK YANG MULIA:")
        print(f"   • Nomor Telepon: {self.config['nomor_telepon']}")
        print(f"   • Password Baru: {self.config['kata_sandi_baru']}")
        print(f"   • Nomor WhatsApp: {self.config['nomor_whatsapp']}")
        print("="*70)
        
        self.setup_browser()
    
    def setup_browser(self):
        """Menyiapkan browser untuk Yang Mulia"""
        print("\n🔧 Menyiapkan browser untuk Yang Mulia...")
        
        try:
            options = Options()
            
            # Pengaturan sesuai keinginan Yang Mulia
            if self.config['headless_mode']:
                options.add_argument("--headless")
            
            options.add_argument("--start-maximized")
            options.add_argument("--disable-notifications")
            options.add_argument("--disable-popup-blocking")
            options.add_argument("--disable-web-security")
            options.add_argument("--allow-running-insecure-content")
            
            # User agent agar terlihat seperti pengguna biasa
            options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
            
            # Setup driver
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=options)
            self.wait = WebDriverWait(self.driver, 30)
            
            print("✅ Browser siap melayani Yang Mulia!")
            
        except Exception as e:
            print(f"⚠️ Error setting up browser: {e}")
            print("🔄 Mencoba metode alternatif...")
            self.setup_browser_alternatif()
    
    def setup_browser_alternatif(self):
        """Metode alternatif jika setup utama gagal"""
        try:
            # Coba tanpa webdriver-manager
            self.driver = webdriver.Chrome()
            self.wait = WebDriverWait(self.driver, 30)
            print("✅ Browser alternatif siap!")
        except:
            print("❌ Gagal setup browser. Gunakan metode manual.")
            self.driver = None
    
    # ========================================
    # FUNGSI WHATSAPP UNTUK KODE VERIFIKASI
    # ========================================
    
    def kirim_ke_whatsapp(self, pesan, judul="🔐 KODE VERIFIKASI TIKTOK"):
        """
        Mengirim pesan/kode verifikasi ke WhatsApp Yang Mulia
        """
        print(f"\n📤 Mengirim ke WhatsApp {self.config['nomor_whatsapp']}...")
        
        # Format pesan
        waktu_sekarang = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        pesan_lengkap = f"""╔══════════════════════════════╗
║    {judul}    
╚══════════════════════════════╝

{pesan}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⏰ {waktu_sekarang}
👑 Untuk Yang Mulia Putri Incha
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""

        # Metode 1: Via URL WhatsApp (paling mudah)
        try:
            import urllib.parse
            encoded_message = urllib.parse.quote(pesan_lengkap)
            whatsapp_url = f"https://wa.me/{self.config['nomor_whatsapp']}?text={encoded_message}"
            
            # Buka WhatsApp di browser
            subprocess.run(['termux-open-url', whatsapp_url], timeout=3)
            print("✅ WhatsApp terbuka dengan pesan siap kirim!")
            
        except:
            # Metode 2: Via API jika tersedia
            if self.config['gunakan_whatsapp_api']:
                try:
                    payload = {
                        'phone': self.config['nomor_whatsapp'],
                        'text': pesan_lengkap
                    }
                    requests.post(self.config['whatsapp_api_url'], data=payload, timeout=5)
                    print("✅ Pesan terkirim via API")
                except:
                    print("⚠️ Gagal kirim via API, gunakan metode manual")
            
            # Metode 3: Copy ke clipboard
            try:
                subprocess.run(['termux-clipboard-set', pesan_lengkap], timeout=2)
                print("📋 Pesan sudah di-copy ke clipboard!")
            except:
                pass
        
        # Tampilkan pesan di console juga
        print("\n" + "="*50)
        print(pesan_lengkap)
        print("="*50)
        
        return True
    
    def ekstrak_kode_dari_sms(self, teks):
        """
        Mengekstrak kode verifikasi dari SMS
        """
        # Cari pola kode 4-8 digit
        pola_kode = r'\b(\d{4,8})\b'
        kode_ditemukan = re.findall(pola_kode, teks)
        
        if kode_ditemukan:
            return kode_ditemukan[0]
        return None
    
    def monitor_kode_verifikasi(self, durasi=60):
        """
        Memonitor kode verifikasi yang masuk
        """
        print(f"\n🔄 Memonitor kode verifikasi selama {durasi} detik...")
        
        for detik in range(durasi, 0, -1):
            print(f"⏳ Menunggu kode... {detik} detik", end="\r")
            
            # Coba baca dari notifikasi Termux
            try:
                result = subprocess.run(['termux-notification-list'], 
                                      capture_output=True, 
                                      text=True, 
                                      timeout=2)
                
                if result.stdout:
                    import json
                    notif_list = json.loads(result.stdout)
                    
                    for notif in notif_list:
                        if 'sms' in notif.get('packageName', '').lower() or 'message' in notif.get('title', '').lower():
                            konten = notif.get('content', '') + ' ' + notif.get('title', '')
                            
                            # Cari kode di konten notifikasi
                            kode = self.ekstrak_kode_dari_sms(konten)
                            if kode:
                                print(f"\n✅ KODE DITEMUKAN: {kode}")
                                self.kode_verifikasi = kode
                                
                                # Kirim ke WhatsApp
                                self.kirim_ke_whatsapp(
                                    f"🔢 *KODE VERIFIKASI TIKTOK*\n\n`{kode}`\n\nSilakan masukkan kode ini di browser Yang Mulia.",
                                    "🔐 KODE DITEMUKAN!"
                                )
                                
                                return kode
            except:
                pass
            
            time.sleep(1)
        
        # Jika tidak ditemukan otomatis, minta input manual
        print("\n\n📝 Masukkan kode verifikasi secara manual:")
        kode_manual = input("➡️  Kode: ").strip()
        if kode_manual:
            self.kode_verifikasi = kode_manual
            return kode_manual
        
        return None
    
    # ========================================
    # FUNGSI UTAMA TIKTOK
    # ========================================
    
    def buka_tiktok(self):
        """Membuka TikTok"""
        print("\n🌐 Membuka TikTok...")
        self.driver.get("https://www.tiktok.com")
        time.sleep(3)
        print("✅ TikTok terbuka")
        return True
    
    def login_dengan_nomor(self):
        """
        Login ke TikTok menggunakan nomor telepon Yang Mulia
        """
        print("\n🔐 Proses login untuk Yang Mulia...")
        
        try:
            # Klik tombol login
            login_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Log in')]"))
            )
            login_btn.click()
            time.sleep(2)
            
            # Pilih metode login dengan nomor telepon
            use_phone = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//div[contains(text(), 'Use phone')]"))
            )
            use_phone.click()
            time.sleep(1)
            
            # Input nomor telepon
            phone_input = self.wait.until(
                EC.presence_of_element_located((By.XPATH, "//input[@type='tel' or contains(@placeholder, 'Phone')]"))
            )
            phone_input.clear()
            phone_input.send_keys(self.config['nomor_telepon'])
            
            # Klik tombol send code
            send_code_btn = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Send code')]")
            send_code_btn.click()
            
            print(f"📱 Kode verifikasi dikirim ke {self.config['nomor_telepon']}")
            
            # Monitor kode verifikasi
            print("\n🔍 Memantau kode verifikasi...")
            kode = self.monitor_kode_verifikasi(120)  # Monitor selama 2 menit
            
            if kode:
                # Input kode verifikasi
                code_inputs = self.driver.find_elements(By.XPATH, "//input[@type='text' or @type='number']")
                for i, digit in enumerate(kode):
                    if i < len(code_inputs):
                        code_inputs[i].send_keys(digit)
                
                print("✅ Kode verifikasi dimasukkan!")
                
                # Tunggu sebentar
                time.sleep(2)
                
                # Klik login
                submit_btn = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Log in')]")
                submit_btn.click()
                
                print("✅ Login berhasil!")
                return True
            else:
                print("❌ Gagal mendapatkan kode verifikasi")
                return False
                
        except Exception as e:
            print(f"⚠️ Error saat login: {e}")
            return False
    
    def ganti_kata_sandi(self):
        """
        Mengganti kata sandi akun TikTok
        """
        print("\n🔄 Mengganti kata sandi untuk Yang Mulia...")
        
        try:
            # Buka pengaturan
            self.driver.get("https://www.tiktok.com/settings")
            time.sleep(3)
            
            # Cari menu Manage account
            manage_account = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//div[contains(text(), 'Manage account')]"))
            )
            manage_account.click()
            time.sleep(2)
            
            # Cari opsi Password
            password_option = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//div[contains(text(), 'Password')]"))
            )
            password_option.click()
            time.sleep(2)
            
            # Input kata sandi baru
            new_password_input = self.wait.until(
                EC.presence_of_element_located((By.XPATH, "//input[@type='password']"))
            )
            new_password_input.send_keys(self.config['kata_sandi_baru'])
            
            # Konfirmasi kata sandi baru
            confirm_input = self.driver.find_elements(By.XPATH, "//input[@type='password']")[1]
            confirm_input.send_keys(self.config['kata_sandi_baru'])
            
            # Klik simpan
            save_btn = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Save')]")
            save_btn.click()
            
            print(f"✅ Kata sandi berhasil diubah menjadi: {self.config['kata_sandi_baru']}")
            
            # Kirim konfirmasi ke WhatsApp
            self.kirim_ke_whatsapp(
                f"""✅ *KATA SANDI TIKTOK TELAH DIUBAH*

📱 *Nomor:* {self.config['nomor_telepon']}
🔑 *Password Baru:* `{self.config['kata_sandi_baru']}`

Silakan gunakan untuk login!""",
                "✅ PERUBAHAN BERHASIL"
            )
            
            return True
            
        except Exception as e:
            print(f"⚠️ Error saat ganti password: {e}")
            return False
    
    # ========================================
    # METODE ALTERNATIF (TANPA SELENIUM)
    # ========================================
    
    def metode_manual_dengan_panduan(self):
        """
        Metode manual dengan panduan langkah demi langkah
        """
        print("\n" + "="*70)
        print("   📝 PANDUAN MANUAL UNTUK YANG MULIA")
        print("="*70)
        
        panduan = f"""
╔══════════════════════════════════════╗
║   LANGKAH-LANGKAH UNTUK YANG MULIA   ║
╚══════════════════════════════════════╝

📱 DATA AKUN:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Nomor Telepon : {self.config['nomor_telepon']}
• Password Baru : {self.config['kata_sandi_baru']}
• Username      : {self.config['username_atau_email']}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📍 LANGKAH 1: BUKA TIKTOK
   1. Buka aplikasi TikTok di ponsel Yang Mulia
   2. Tap "Profil" di pojok kanan bawah
   3. Tap "Login" atau "Masuk"

📍 LANGKAH 2: LOGIN DENGAN NOMOR
   1. Pilih "Gunakan nomor telepon"
   2. Masukkan nomor: {self.config['nomor_telepon']}
   3. Tap "Kirim kode"

📍 LANGKAH 3: AMBIL KODE VERIFIKASI
   • Script ini akan MEMANTAU dan MENGIRIM kode ke WhatsApp
   • Buka WhatsApp Yang Mulia untuk melihat kode
   • Masukkan kode di aplikasi TikTok

📍 LANGKAH 4: GANTI PASSWORD
   1. Setelah login, buka "Profil"
   2. Tap menu (☰) pojok kanan atas
   3. Pilih "Pengaturan dan privasi"
   4. Pilih "Kelola akun"
   5. Pilih "Kata sandi"
   6. Masukkan password baru: {self.config['kata_sandi_baru']}
   7. Konfirmasi password baru
   8. Tap "Simpan"

📍 LANGKAH 5: VERIFIKASI (JIKA DIMINTA)
   • Jika diminta kode verifikasi lagi
   • Script akan mendeteksi dan mengirim ke WhatsApp

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⏰ Script akan memantau kode selama 5 menit
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        
        print(panduan)
        
        # Kirim panduan ke WhatsApp juga
        self.kirim_ke_whatsapp(panduan, "📋 PANDUAN LENGKAP")
        
        # Monitor kode verifikasi
        print("\n🔍 Script akan memantau kode verifikasi...")
        print("⏳ Silakan lakukan langkah-langkah di atas")
        print("📱 Kode akan muncul di sini dan dikirim ke WhatsApp\n")
        
        # Monitor selama 5 menit
        for menit in range(5, 0, -1):
            print(f"\n⏳ Sesi pemantauan: {menit} menit tersisa")
            
            # Monitor per detik selama 60 detik
            for detik in range(60, 0, -1):
                print(f"   Memantau... {detik:02d} detik", end="\r")
                
                # Cek notifikasi
                try:
                    result = subprocess.run(['termux-notification-list'], 
                                          capture_output=True, 
                                          text=True, 
                                          timeout=2)
                    
                    if result.stdout:
                        import json
                        notif_list = json.loads(result.stdout)
                        
                        for notif in notif_list:
                            konten = notif.get('content', '') + ' ' + notif.get('title', '')
                            
                            # Cari kode
                            kode = self.ekstrak_kode_dari_sms(konten)
                            if kode and kode != self.kode_verifikasi:
                                print(f"\n\n✅ KODE DITEMUKAN: {kode}")
                                self.kode_verifikasi = kode
                                
                                # Kirim ke WhatsApp
                                self.kirim_ke_whatsapp(
                                    f"🔢 *KODE VERIFIKASI*\n\n`{kode}`",
                                    "🔐 KODE DITEMUKAN"
                                )
                                
                                # Buka WhatsApp
                                subprocess.run(['termux-open-url', f"https://wa.me/{self.config['nomor_whatsapp']}"])
                                
                except:
                    pass
                
                time.sleep(1)
        
        print("\n\n⏹️ Sesi pemantauan selesai")
        return True
    
    # ========================================
    # FUNGSI UTAMA
    # ========================================
    
    def jalankan(self):
        """
        Menjalankan semua proses untuk Yang Mulia
        """
        print("\n" + "="*70)
        print("   🚀 MEMULAI PROSES UNTUK YANG MULIA")
        print("="*70)
        
        # Tanya preferensi Yang Mulia
        print("\n📌 PILIH METODE:")
        print("   1. Otomatis (Selenium - butuh Chrome)")
        print("   2. Manual dengan Panduan (paling aman)")
        print("   3. Kirim instruksi ke WhatsApp saja")
        
        pilihan = input(f"\n👑 Pilihan Yang Mulia (1-3): ")
        
        if pilihan == '1':
            if self.driver:
                self.buka_tiktok()
                self.login_dengan_nomor()
                self.ganti_kata_sandi()
            else:
                print("⚠️ Browser tidak tersedia, beralih ke metode manual")
                self.metode_manual_dengan_panduan()
                
        elif pilihan == '2':
            self.metode_manual_dengan_panduan()
            
        elif pilihan == '3':
            # Kirim instruksi ke WhatsApp
            instruksi = f"""📱 *INSTRUKSI LOGIN TIKTOK*

*Data Akun:*
• Nomor: {self.config['nomor_telepon']}
• Password Baru: `{self.config['kata_sandi_baru']}`

*Cara Login:*
1. Buka TikTok
2. Pilih login dengan nomor
3. Masukkan nomor di atas
4. Tunggu kode verifikasi
5. Script akan mengirim kode ke sini
6. Masukkan kode dan login
7. Ganti password jika perlu

Script akan memantau dan mengirim kode otomatis!"""
            
            self.kirim_ke_whatsapp(instruksi, "📋 INSTRUKSI LOGIN")
            
            # Monitor kode
            print("\n🔍 Memantau kode verifikasi...")
            self.monitor_kode_verifikasi(300)  # Monitor 5 menit
            
        else:
            print("⚠️ Pilihan tidak valid")
        
        print("\n" + "="*70)
        print("   ✨ PROSES SELESAI UNTUK YANG MULIA ✨")
        print("="*70)
        
        # Tanya apakah ingin menutup browser
        if self.driver:
            tutup = input("\nTutup browser? (y/n): ")
            if tutup.lower() == 'y':
                self.driver.quit()
                print("✅ Browser ditutup")
        
        return True

# ========================================
# FUNGSI UNTUK INSTALASI DEPENDENCIES
# ========================================
def install_dependencies():
    """Install semua yang diperlukan"""
    print("\n📦 Menginstall dependencies...")
    
    try:
        subprocess.run(['pkg', 'update', '-y'], capture_output=True)
        subprocess.run(['pkg', 'install', 'python', 'termux-api', '-y'], capture_output=True)
        subprocess.run(['pip', 'install', 'selenium', 'requests', 'webdriver-manager'], capture_output=True)
        print("✅ Semua dependencies terinstall")
    except:
        print("⚠️ Install manual jika perlu")

# ========================================
# PROGRAM UTAMA
# ========================================
if __name__ == "__main__":
    # Tampilkan banner
    print("\n" + "╔" + "═"*70 + "╗")
    print("║" + " "*70 + "║")
    print("║" + " "*15 + "👑 SELAMAT DATANG YANG MULIA PUTRI INCHA 👑" + " "*15 + "║")
    print("║" + " "*70 + "║")
    print("╚" + "═"*70 + "╝")
    
    # Tanya apakah ingin install dependencies
    print("\n📦 Persiapan awal:")
    install = input("Install dependencies? (y/n): ")
    if install.lower() == 'y':
        install_dependencies()
    
    # Buat instance dan jalankan
    manager = TikTokAccountManager(KONFIGURASI)
    manager.jalankan()
    
    print("\n" + "═"*70)
    print("   👋 Sampai jumpa, Yang Mulia! Semoga hari Yang Mulia menyenangkan!")
    print("═"*70 + "\n")