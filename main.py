import math
import speedtest
from tkinter.ttk import *
from tkinter import *
import threading
def bytes_to_mb(size_bytes):
    i = int(math.floor(math.log(size_bytes,1024)))
    power = math.pow(1024,i)
    size =round(size_bytes / power, 2)
    return f"{size}  Mbps"
root = Tk()
root.title("Test Internet Speed")
root.geometry('380x260')
root.resizable(False, False)
root.configure(bg="#ffffff")
root.iconbitmap('speed.ico')
# design Label
Label(root, text ='TEST INTERNET SPEED', bg='#ffffff', fg='#404042', font = 'arial 23 bold').pack()
# making label for show internet speed
down_label = Label(root, text="⏬ Download Speed - ", bg='#fff', font = 'arial 10 bold')
down_label.place(x = 90, y= 50)
up_label = Label(root, text="⏫ Upload Speed - ", bg='#fff', font = 'arial 10 bold')
up_label.place(x = 90, y= 80)
# function for check speed
def check_speed():
    global download_speed, upload_speed
    speed_test= speedtest.Speedtest()
    download= speed_test.download()
    upload = speed_test.upload()
    download_speed = round(download / (10 ** 6), 2)
    upload_speed = round(upload / (10 ** 6), 2)
# function for progress bar and update text
def update_text():
    thread=threading.Thread(target=check_speed, args=())
    thread.start()
    progress=Progressbar(root, orient=HORIZONTAL,
                         length=210, mode='indeterminate')
    progress.place(x = 85, y = 140)
    progress.start()
    while thread.is_alive():
        root.update()
        pass
    down_label.config(text="⏬ Download Speed - "+str(download_speed)+"Mbps")
    up_label.config(text="⏫ Upload Speed - "+str(upload_speed)+"Mbps")
# button for call to function
button = Button(root, text="Check Speed ▶", width=30, bd = 0, bg = '#404042', fg='#fff', pady = 5, command=update_text)
button.place(x=50, y = 170)
root.mainloop()
