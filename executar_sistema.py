#!/usr/bin/env python3
"""
Script wrapper para executar o sistema de mangueiras
"""

import sys
import os

# Adicionar o diretório atual ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    # Importar e executar o sistema
    print("Iniciando sistema de mangueiras...")
    
    # Importar o módulo principal
    import sistema_mangueiras_fixed as sistema
    
    # Chamar a função principal
    print("Criando interface gráfica...")
    app = sistema.montar_interface()
    
    print("Iniciando loop principal...")
    app.mainloop()
    
except Exception as e:
    print(f"Erro ao executar o sistema: {e}")
    import traceback
    traceback.print_exc()
    
    # Tentar executar apenas o tkinter básico para ver se o problema é no sistema
    print("\nTentando abrir janela tkinter básica...")
    try:
        import tkinter as tk
        root = tk.Tk()
        root.title("Teste Tkinter")
        tk.Label(root, text="Tkinter está funcionando!").pack(pady=20)
        tk.Button(root, text="Fechar", command=root.destroy).pack()
        root.mainloop()
    except Exception as e2:
        print(f"Erro no tkinter básico: {e2}")