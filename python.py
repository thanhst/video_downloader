import os
import tkinter as tk
from tkinter import messagebox
import threading
import yt_dlp

# Nếu bạn đã bundle ffmpeg, chỉnh đường dẫn tương ứng
FFMPEG_PATH = os.path.join(os.path.dirname(__file__), "ffmpeg.exe")  # hoặc None nếu đã có trong PATH

def download_video(url, filename, status_label):
    try:
        status_label.config(text="Đang tải...")
        # Lấy thư mục Downloads của user
        downloads_folder = os.path.join(os.path.expanduser("~"), "Downloads")
        save_dir = os.path.join(downloads_folder, "video_reels")
        os.makedirs(save_dir, exist_ok=True)
        save_path = os.path.join(save_dir, filename if filename else 'video.mp4')
        ydl_opts = {
            'outtmpl': save_path,
            'ffmpeg_location': FFMPEG_PATH,
            'merge_output_format': 'mp4',
            'noplaylist': True,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        full_path = os.path.abspath(save_path)
        status_label.config(text=f"Hoàn tất! File: {full_path}")
        folder_path = os.path.dirname(full_path)
        if os.path.exists(full_path):
            messagebox.showinfo("Hoàn tất", f"Đã tải xong: {full_path}\nThư mục: {folder_path}")
        else:
            status_label.config(text="Lỗi khi tải video")
            messagebox.showerror("Lỗi", "Không tìm thấy file đã tải!")
    except Exception as e:
        print("Exception:", e)
        status_label.config(text="Lỗi khi tải video")
        messagebox.showerror("Lỗi", str(e))

def start_download(url_entry, name_entry, status_label):
    url = url_entry.get().strip()
    filename = name_entry.get().strip()
    if not url:
        messagebox.showwarning("Cảnh báo", "Vui lòng nhập link Facebook!")
        return
    if filename and not filename.lower().endswith(".mp4"):
        filename += ".mp4"
    threading.Thread(target=download_video, args=(url, filename, status_label), daemon=True).start()

# --- Tkinter GUI ---
root = tk.Tk()
root.title("Facebook Reels Downloader")
root.geometry("500x320")
root.resizable(False, False)

tk.Label(root, text="* Vui lòng mở Facebook bằng trình duyệt trên máy tính này để lấy link video!", fg="red").pack(pady=5)
tk.Label(root, text="Hoàn toàn có thể lấy được video của các nền tảng khác nữa!", fg="blue").pack(pady=2)
tk.Label(root, text="Dạng link cơ bản: 'https://facebook.com/watch/?v=123456', \ncopy trên thanh địa chỉ của browser", fg="blue", wraplength=480).pack(pady=2)

tk.Label(root, text="Nhập link Facebook Reels/Watch:").pack(pady=5)
url_entry = tk.Entry(root, width=60)
url_entry.pack(pady=5)

tk.Label(root, text="Nhập tên file (ví dụ: myvideo.mp4):").pack(pady=5)
name_entry = tk.Entry(root, width=60)
name_entry.pack(pady=5)

status_label = tk.Label(root, text="Chưa tải", fg="blue")
status_label.pack(pady=5)

download_btn = tk.Button(root, text="Tải video", command=lambda: start_download(url_entry, name_entry, status_label))
download_btn.pack(pady=10)

root.mainloop()