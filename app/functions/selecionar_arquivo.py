import tkinter as tk
from tkinter import filedialog
from pathlib import Path

def selecionar_arquivo(titulo: str = "Selecione um arquivo") -> Path | None:
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    caminho = filedialog.askopenfilename(
        title=titulo,
        filetypes=[("Arquivos de Texto", "*.txt")]
    )
    
    root.destroy()

    return Path(caminho) if caminho else None