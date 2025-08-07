import tkinter as tk
import os
import time
import pyautogui  # Otomatik yazdırmak için

def start():
	try:
		w_time = int(wait_time.get())
		a_time = int(active_time.get())
		message = inputEntry.get()

		time.sleep(w_time)  # Kullanıcı pencereyi kapatıp başka yere geçsin
		baslangic = time.time()

		while time.time() - baslangic < a_time:
			pyautogui.write(message)
			pyautogui.press("enter")
			time.sleep(0.1)
	except ValueError:
		print("Hatalı giriş yaptın reis!")

window = tk.Tk()
window.title("hear Spam Bot")
window.geometry("300x300")

tk.Label(window, text="Wait Time (sec)").place(x=80, y=25)
wait_time = tk.Entry(window)
wait_time.place(x=80, y=50)

tk.Label(window, text="Text").place(x=80, y=75)
inputEntry = tk.Entry(window)
inputEntry.place(x=80, y=100)

tk.Label(window, text="Start (sec)").place(x=80, y=125)
active_time = tk.Entry(window)
active_time.place(x=80, y=150)

tk.Button(window, text="LETS GOO!", command=start).place(x=125, y=200)

window.mainloop()
