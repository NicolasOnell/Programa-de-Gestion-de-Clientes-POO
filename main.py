import tkinter as tk
from src.gui import AplicacionGIC

if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = AplicacionGIC(root)
        root.mainloop()
    except Exception as e:
        print(f"Error fatal al iniciar la aplicación: {e}")