import tkinter as tk
from tkinter import scrolledtext, messagebox
import asyncio
import threading
import random
import os
from telethon import TelegramClient

class TelegramBotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Hermes Bot V1")
        self.root.geometry("950x750")
        
        # --- LOGO SETUP ---
        try:
            if os.path.exists("logo.ico"):
                self.root.iconbitmap("logo.ico")
        except Exception:
            pass 
        
        self.is_running = False
        self.client = None

        # --- INTERFACCIA ---
        lbl_frame_auth = tk.LabelFrame(root, text="Credenziali API", padx=10, pady=5)
        lbl_frame_auth.pack(fill="x", padx=10, pady=5)

        tk.Label(lbl_frame_auth, text="API ID:").pack(side="left")
        self.entry_api_id = tk.Entry(lbl_frame_auth, width=20)
        self.entry_api_id.pack(side="left", padx=5)

        tk.Label(lbl_frame_auth, text="API Hash:").pack(side="left")
        self.entry_api_hash = tk.Entry(lbl_frame_auth, width=40)
        self.entry_api_hash.pack(side="left", padx=5)

        lbl_frame_config = tk.LabelFrame(root, text="Impostazioni Tempo", padx=10, pady=5)
        lbl_frame_config.pack(fill="x", padx=10, pady=5)

        tk.Label(lbl_frame_config, text="Attesa tra messaggi (secondi):").pack(side="left")
        self.entry_wait_msg = tk.Entry(lbl_frame_config, width=5)
        self.entry_wait_msg.insert(0, "15")
        self.entry_wait_msg.pack(side="left", padx=5)

        tk.Label(lbl_frame_config, text="Pausa fine giro (minuti):").pack(side="left")
        self.entry_wait_loop = tk.Entry(lbl_frame_config, width=5)
        self.entry_wait_loop.insert(0, "10")
        self.entry_wait_loop.pack(side="left", padx=5)

        frame_center = tk.Frame(root)
        frame_center.pack(fill="both", expand=True, padx=10, pady=5)

        frame_left = tk.LabelFrame(frame_center, text="Lista Nomi Gruppi (Uno per riga)")
        frame_left.pack(side="left", fill="both", expand=True, padx=(0, 5))
        
        self.text_groups = scrolledtext.ScrolledText(frame_left, height=15)
        self.text_groups.pack(fill="both", expand=True, padx=5, pady=5)
        
        default_groups = """Gruppo Avvisi Università
Gruppo Calcetto
Community Python Italia
Canale News Tech"""

        self.text_groups.insert(tk.END, default_groups)

        frame_right = tk.LabelFrame(frame_center, text="Messaggi (Separa con ----- )")
        frame_right.pack(side="right", fill="both", expand=True, padx=(5, 0))
        
        self.text_msgs = scrolledtext.ScrolledText(frame_right, height=15)
        self.text_msgs.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Ho corretto l'indentazione qui sotto
        default_msgs = """Buonasera a tutti, vi ricordo la riunione di domani.
-----
Nuovo aggiornamento disponibile sul sito.
-----
Auguri di buone feste a tutti i membri!"""
        self.text_msgs.insert(tk.END, default_msgs)

        frame_btns = tk.Frame(root, pady=10)
        frame_btns.pack()

        self.btn_start = tk.Button(frame_btns, text="AVVIA", bg="#4CAF50", fg="white", font=("Arial", 11, "bold"), width=15, command=self.start_bot_thread)
        self.btn_start.pack(side="left", padx=20)

        self.btn_stop = tk.Button(frame_btns, text="STOP", bg="#f44336", fg="white", font=("Arial", 11, "bold"), width=15, command=self.stop_bot, state="disabled")
        self.btn_stop.pack(side="left", padx=20)

        lbl_frame_log = tk.LabelFrame(root, text="Log", padx=10, pady=5)
        lbl_frame_log.pack(fill="both", expand=True, padx=10, pady=5)
        
        self.text_log = scrolledtext.ScrolledText(lbl_frame_log, height=8, state='disabled', bg="#f0f0f0", font=("Consolas", 9))
        self.text_log.pack(fill="both", expand=True)

    def log(self, message):
        self.text_log.config(state='normal')
        self.text_log.insert(tk.END, message + "\n")
        self.text_log.see(tk.END)
        self.text_log.config(state='disabled')

    def start_bot_thread(self):
        if not self.entry_api_id.get() or not self.entry_api_hash.get():
            messagebox.showerror("Errore", "Inserisci API ID e API HASH")
            return

        self.is_running = True
        self.btn_start.config(state="disabled", bg="gray")
        self.btn_stop.config(state="normal", bg="#f44336")
        
        threading.Thread(target=self.run_async_loop, daemon=True).start()

    def stop_bot(self):
        self.is_running = False
        self.log("Arresto in corso...")
        self.btn_stop.config(state="disabled", bg="gray")

    def run_async_loop(self):
        asyncio.run(self.main_logic())
        self.btn_start.config(state="normal", bg="#4CAF50")
        self.btn_stop.config(state="disabled")
        self.log("Bot terminato.")

    async def main_logic(self):
        try:
            api_id = int(self.entry_api_id.get())
            api_hash = self.entry_api_hash.get()
            
            raw_groups = self.text_groups.get("1.0", tk.END).strip().split('\n')
            target_groups = [g.strip() for g in raw_groups if g.strip()]

            raw_msgs = self.text_msgs.get("1.0", tk.END).strip()
            messages_list = [m.strip() for m in raw_msgs.split('-----') if m.strip()]

            if not messages_list:
                self.log("Errore: Nessun messaggio inserito.")
                self.is_running = False
                return

            if not target_groups:
                self.log("Errore: Nessun gruppo inserito.")
                self.is_running = False
                return

            wait_msg = int(self.entry_wait_msg.get())
            wait_loop = int(self.entry_wait_loop.get())

            self.log("Connessione in corso...")
            self.client = TelegramClient('sessione_gui_v3', api_id, api_hash)
            await self.client.start()
            
            me = await self.client.get_me()
            self.log(f"Connesso come: {me.first_name}")
            
            while self.is_running:
                self.log(f"Inizio invio a {len(target_groups)} gruppi...")
                found_count = 0
                
                async for dialog in self.client.iter_dialogs():
                    if not self.is_running: break
                    
                    if dialog.name in target_groups:
                        try:
                            msg_to_send = random.choice(messages_list)
                            await self.client.send_message(dialog, msg_to_send)
                            self.log(f"Inviato a: {dialog.name}")
                            found_count += 1
                            
                            sleep_time = random.randint(wait_msg, wait_msg + 5)
                            await asyncio.sleep(sleep_time)
                            
                        except Exception as e:
                            self.log(f"Errore {dialog.name}: {e}")
                
                if not self.is_running: break

                self.log(f"Giro completato. Attesa {wait_loop} minuti.")
                for _ in range(wait_loop * 60):
                    if not self.is_running: break
                    await asyncio.sleep(1)

        except Exception as e:
            self.log(f"ERRORE: {e}")
            messagebox.showerror("Errore", str(e))
        finally:
            if self.client:
                await self.client.disconnect()

if __name__ == "__main__":
    root = tk.Tk()
    app = TelegramBotGUI(root)
    root.mainloop()