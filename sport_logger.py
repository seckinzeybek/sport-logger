import tkinter as tk
from tkinter import messagebox
import csv
import os
from datetime import datetime

FILENAME = "activities.csv"

# CSV dosyası varsa başlık yoksa oluştur
if not os.path.exists(FILENAME):
    with open(FILENAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Tarih", "Aktivite", "Süre (dk)"])

# Aktivite kaydet
def save_activity():
    activity = entry_activity.get()
    duration = entry_duration.get()

    if not activity or not duration:
        messagebox.showwarning("Eksik Bilgi", "Lütfen tüm alanları doldurun.")
        return

    try:
        duration = int(duration)
    except ValueError:
        messagebox.showerror("Hatalı Giriş", "Süre sayısal olmalıdır.")
        return

    today = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(FILENAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([today, activity, duration])

    listbox.insert(tk.END, f"{today} - {activity} - {duration} dk")
    entry_activity.delete(0, tk.END)
    entry_duration.delete(0, tk.END)

# Önceki kayıtları yükle
def load_activities():
    if not os.path.exists(FILENAME):
        return
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # başlık atla
        for row in reader:
            listbox.insert(tk.END, f"{row[0]} - {row[1]} - {row[2]}")

# Arayüz
root = tk.Tk()
root.title("🏋️ SportLogger")
root.geometry("600x450")

# Başlık
tk.Label(root, text="Spor Aktivite Günlüğü", font=("Helvetica", 18, "bold")).pack(pady=10)

# Giriş alanları
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Aktivite:").grid(row=0, column=0, padx=5, pady=5)
entry_activity = tk.Entry(frame)
entry_activity.grid(row=0, column=1)

tk.Label(frame, text="Süre (dk):").grid(row=1, column=0, padx=5, pady=5)
entry_duration = tk.Entry(frame)
entry_duration.grid(row=1, column=1)

btn_save = tk.Button(frame, text="Kaydet", command=save_activity, bg="#28a745", fg="white", width=20)
btn_save.grid(row=2, column=0, columnspan=2, pady=10)

# Kayıt listesi
tk.Label(root, text="Geçmiş Aktiviteler:", font=("Helvetica", 14)).pack()
listbox = tk.Listbox(root, width=80, height=10)
listbox.pack(pady=10)

load_activities()

root.mainloop()
