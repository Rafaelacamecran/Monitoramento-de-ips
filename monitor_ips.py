import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
import random
from datetime import datetime
import threading
import time

# --- CONFIGURAÇÕES ---
BASE_DIR = r"D:\Meus projetos\monitoramento de ips"
IPS_FILE = os.path.join(BASE_DIR, "ips.txt")
REPORT_FILE = os.path.join(BASE_DIR, "relatorio.csv")
LOG_FILE = os.path.join(BASE_DIR, "log_em_tempo_real.log")
MONITOR_INTERVAL_SECONDS = 5

monitoring_active = False

def ler_ips():
    """Lê as linhas do arquivo de texto."""
    try:
        with open(IPS_FILE, 'r', encoding='utf-8') as f:
            linhas = [line.strip() for line in f if line.strip()]
        if not linhas:
            log_message("AVISO: O arquivo ips.txt está vazio.")
        return linhas
    except FileNotFoundError:
        log_message(f"ERRO: Arquivo de IPs não encontrado em {IPS_FILE}")
        messagebox.showerror("Erro", f"Arquivo de IPs não encontrado!\nVerifique o caminho: {IPS_FILE}")
        return []

def simular_status_ip():
    """Simula aleatoriamente o status de um IP."""
    return random.choice(["UP", "DOWN", "EM USO"])

def log_message(message):
    """Escreve uma mensagem no arquivo de log com timestamp."""
    timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f"[{timestamp}] {message}\n")

def atualizar_relatorio(data):
    """Cria ou sobrescreve o relatório CSV com os dados mais recentes."""
    try:
        with open(REPORT_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerows(data)
    except Exception as e:
        log_message(f"ERRO ao escrever relatório CSV: {e}")

def monitor_loop():
    """Função principal que roda em uma thread separada para não travar a GUI."""
    global monitoring_active
    
    while monitoring_active:
        for i in tree.get_children():
            tree.delete(i)
        
        linhas_do_arquivo = ler_ips()
        
        if not linhas_do_arquivo:
            status_label.config(text="Status: Parado. Verifique o arquivo de IPs.")
            time.sleep(MONITOR_INTERVAL_SECONDS)
            continue

        report_data = []
        for linha in linhas_do_arquivo:
            if 'NOME_DO_DISPOSITIVO' in linha.upper():
                continue # Pula para a próxima iteração do loop

            nome_dispositivo = ""
            ip_dispositivo = ""
            
            partes = linha.split(',')
            if len(partes) >= 2:
                nome_dispositivo = partes[0].strip()
                ip_dispositivo = partes[1].strip()
            else:
                nome_dispositivo = "Dispositivo Desconhecido"
                ip_dispositivo = linha.strip()

            status = simular_status_ip()
            timestamp_display = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            
            tag_cor = ''
            if status == "UP": tag_cor = 'verde'
            elif status == "DOWN": tag_cor = 'vermelho'
            elif status == "EM USO": tag_cor = 'amarelo'

            log_message(f"INFO: {nome_dispositivo} ({ip_dispositivo}) está {status}.")

            tree.insert("", "end", values=(nome_dispositivo, ip_dispositivo, status, timestamp_display), tags=(tag_cor,))
            report_data.append([nome_dispositivo, ip_dispositivo, status, timestamp_display])
        
        atualizar_relatorio(report_data)
        status_label.config(text=f"Status: Monitorando... (Atualizado em {datetime.now().strftime('%d-%m-%Y %H:%M:%S')})")
        time.sleep(MONITOR_INTERVAL_SECONDS)

    status_label.config(text="Status: Parado.")
    log_message("INFO: Monitoramento parado pelo usuário.")

def start_monitoring():
    global monitoring_active
    if not monitoring_active:
        monitoring_active = True
        monitor_thread = threading.Thread(target=monitor_loop, daemon=True)
        monitor_thread.start()
        start_button.config(state=tk.DISABLED)
        stop_button.config(state=tk.NORMAL)
        log_message("INFO: Monitoramento iniciado pelo usuário.")

def stop_monitoring():
    global monitoring_active
    monitoring_active = False
    start_button.config(state=tk.NORMAL)
    stop_button.config(state=tk.DISABLED)

# --- CRIAÇÃO DA INTERFACE GRÁFICA (GUI) ---
root = tk.Tk()
root.title("Simulador de Monitoramento de IPs - CD2650")
root.geometry("800x500")
frame_botoes = tk.Frame(root, pady=10)
frame_botoes.pack(fill=tk.X)
start_button = tk.Button(frame_botoes, text="Iniciar Monitoramento", command=start_monitoring, font=("Helvetica", 10, "bold"), bg="#4CAF50", fg="white", width=20)
start_button.pack(side=tk.LEFT, padx=10, pady=5)
stop_button = tk.Button(frame_botoes, text="Parar Monitoramento", command=stop_monitoring, font=("Helvetica", 10, "bold"), bg="#f44336", fg="white", width=20, state=tk.DISABLED)
stop_button.pack(side=tk.LEFT, padx=10, pady=5)
frame_tabela = tk.Frame(root)
frame_tabela.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
columns = ("nome", "ip", "status", "time")
tree = ttk.Treeview(frame_tabela, columns=columns, show="headings")
tree.heading("nome", text="Nome")
tree.heading("ip", text="IP")
tree.heading("status", text="Status")
tree.heading("time", text="Horário")
tree.column("nome", width=300)
tree.column("ip", width=150)
tree.column("status", width=100, anchor=tk.CENTER)
tree.column("time", width=120, anchor=tk.CENTER)
tree.tag_configure('verde', background='#dff0d8', foreground='darkgreen')
tree.tag_configure('vermelho', background='#f2dede', foreground='darkred', font=('Helvetica', 9, 'bold'))
tree.tag_configure('amarelo', background='#fcf8e3', foreground='#8a6d3b')
scrollbar = ttk.Scrollbar(frame_tabela, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscroll=scrollbar.set)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
status_label = tk.Label(root, text="Status: Pronto para iniciar.", bd=1, relief=tk.SUNKEN, anchor=tk.W)
status_label.pack(side=tk.BOTTOM, fill=tk.X)
root.mainloop()