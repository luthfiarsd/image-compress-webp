import os
from PIL import Image

def compress_png_to_webp_recursive(input_folder, output_folder, target_quality=40):
    """
    Mengubah semua file PNG menjadi WEBP dengan mempertahankan struktur subfolder.
    """
    # Memastikan folder input ada
    if not os.path.exists(input_folder):
        print(f"❌ Folder input '{input_folder}' tidak ditemukan!")
        return

    print(f"Mencari file PNG di '{input_folder}' dan subfoldernya...\n")
    print("-" * 60)
    
    file_count = 0

    # os.walk akan menelusuri folder dan semua subfolder di dalamnya
    for root, dirs, files in os.walk(input_folder):
        for filename in files:
            if filename.lower().endswith('.png'):
                file_count += 1
                input_path = os.path.join(root, filename)
                
                # Mendapatkan path relatif dari folder input (misal: "volunteer" atau "projects/sub")
                rel_path = os.path.relpath(root, input_folder)
                
                # Menentukan folder tujuan yang sesuai dengan struktur aslinya
                current_out_dir = os.path.join(output_folder, rel_path)
                
                # Buat subfolder di tempat output jika belum ada
                if not os.path.exists(current_out_dir):
                    os.makedirs(current_out_dir)
                
                # Buat nama file baru dengan ekstensi .webp
                output_filename = os.path.splitext(filename)[0] + ".webp"
                output_path = os.path.join(current_out_dir, output_filename)

                try:
                    # Buka dan konversi gambar
                    with Image.open(input_path) as img:
                        img.save(output_path, "webp", quality=target_quality, optimize=True)
                        
                        original_size = os.path.getsize(input_path)
                        new_size = os.path.getsize(output_path)
                        ratio = (new_size / original_size) * 100 if original_size > 0 else 0
                        
                        # Menampilkan path relatif agar terlihat letak foldernya
                        display_path = os.path.join(rel_path, filename).replace('.\\', '')
                        print(f"✅ [{display_path}] -> {output_filename}")
                        print(f"   Ukuran: {original_size/1024:.1f} KB -> {new_size/1024:.1f} KB (Sisa: {ratio:.1f}%)")
                        
                except Exception as e:
                    print(f"❌ Gagal memproses {input_path}: {e}")

    if file_count == 0:
        print("Tidak ada file PNG yang ditemukan.")
    else:
        print("-" * 60)
        print(f"Selesai! Berhasil memproses {file_count} file.")

# ==========================================
# PENGATURAN FOLDER & KUALITAS
# ==========================================
if __name__ == "__main__":
    # Ganti dengan nama folder utama Anda (misalnya folder "assets" yang berisi subfolder)
    FOLDER_INPUT = "./assets"  
    
    # Nama folder utama untuk hasil (struktur subfolder akan dibuat di dalam sini)
    FOLDER_OUTPUT = "./assets_webp" 
    
    # Kualitas 40 untuk target sisa ukuran 20-30%
    KUALITAS = 40 

    compress_png_to_webp_recursive(FOLDER_INPUT, FOLDER_OUTPUT, target_quality=KUALITAS)