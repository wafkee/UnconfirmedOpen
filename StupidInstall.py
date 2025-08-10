# Decompiled with PyLingual (https://pylingual.io)
# Internal filename: download.py
# Bytecode version: 3.12.0rc2 (3531)
# Source timestamp: 1970-01-01 00:00:00 UTC (0)

import requests
import zipfile
import os
import sys
import time
import shutil
import tkinter as tk
from tkinter import messagebox

class RBX2011InstallerGUI:

    def __init__(self, master):
        self.master = master
        master.title('UNCONFIRMED Installer')
        self.progress_label = tk.Label(master, text='UNCONFIRMED Installer')
        self.progress_label.pack()
        self.progress_bar = tk.Label(master, text='')
        self.progress_bar.pack()
        self.install_button = tk.Button(master, text='Install UNCONFIRMED', command=self.install)
        self.install_button.pack()

    def download_file(self, url, destination):
        response = requests.get(url, stream=True)
        total_size = int(response.headers.get('content-length', 0))
        block_size = 1024
        wrote = 0
        with open(destination, 'wb') as f:
            for data in response.iter_content(block_size):
                wrote += len(data)
                f.write(data)
                percent_complete = int(wrote * 100 / total_size)
                self.progress_bar.config(text=f'Downloading: {percent_complete}%')
                self.master.update_idletasks()
        self.progress_bar.config(text='Download complete!')

    def extract_zip(self, zip_file, destination):
        self.progress_bar.config(text='Extracting to C:/...')
        self.master.update_idletasks()
        with zipfile.ZipFile(zip_file, 'r') as zip_ref:
            zip_ref.extractall(destination)
        self.progress_bar.config(text='Extraction complete!')

    def run_reg_file(self, reg_file):
        self.progress_bar.config(text=f'Running {reg_file}...')
        self.master.update_idletasks()
        os.system(f'regedit /s {reg_file}')
        self.progress_bar.config(text='Registry file executed!')

    def loading_animation(self):
        animation = '|/-\\'
        for i in range(20):
            time.sleep(0.1)
            self.progress_label.config(text=f'Unconfirmed is installing... {animation[i % len(animation)]}')
            self.master.update_idletasks()
        self.progress_label.config(text='Installation complete!')

    def install(self):
        try:
            download_url = 'http://sitetest.robloxlit.ct8.pl/Versions/UnconfirmedPlayerBeta.zip'
            zip_destination = 'C:/UnconfirmedPlayerBeta.zip'
            extraction_path = 'C:/UnconfirmedPlayerBeta'
            reg_file = 'C:/UnconfirmedPlayerBeta/hkey.reg'
            self.download_file(download_url, zip_destination)
            self.extract_zip(zip_destination, 'C:/')
            self.run_reg_file(reg_file)
            self.loading_animation()
            messagebox.showinfo('Installation Complete', 'UNCONFIRMED has been successfully installed!')
        except Exception as e:
            messagebox.showerror('Error', f'An error occurred: {str(e)}')
if __name__ == '__main__':
    root = tk.Tk()
    gui = RBX2011InstallerGUI(root)
    root.mainloop()