#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 🔄 编码解码工具 - Base64/Base32/Base16

import tkinter as tk
from tkinter import ttk, messagebox
import base64

class App:
    def __init__(self, root):
        root.title("BaseCoder - 编码解码")
        root.geometry("600x500")
        root.configure(bg="#0d1117")
        style = ttk.Style(); style.theme_use("clam")
        for w in ["TLabel","TButton","TFrame","TText"]:
            style.configure(w, background="#0d1117", foreground="#c9d1d9")
        style.configure("TButton", background="#21262d")
        style.map("TButton", background=[("active","#30363d")])

        ttk.Label(root, text="🔄 BaseCoder", font=("",16,"bold")).pack(pady=10)
        self.mode = tk.StringVar(value="encode")
        self.enc = tk.StringVar(value="base64")
        f = ttk.Frame(root); f.pack(pady=5)
        ttk.Radiobutton(f, text="编码", variable=self.mode, value="encode").pack(side="left",padx=5)
        ttk.Radiobutton(f, text="解码", variable=self.mode, value="decode").pack(side="left",padx=5)
        f2 = ttk.Frame(root); f2.pack(pady=5)
        for e in ["base64","base32","base16"]:
            ttk.Radiobutton(f2, text=e.upper(), variable=self.enc, value=e).pack(side="left",padx=5)
        ttk.Label(root, text="输入:").pack(anchor="w",padx=20)
        self.input_text = tk.Text(root, height=6, bg="#161b22", fg="#c9d1d9", insertbackground="#58a6ff")
        self.input_text.pack(fill="x",padx=20,pady=5)
        f3 = ttk.Frame(root); f3.pack(pady=5)
        ttk.Button(f3, text="执行", command=self.run).pack(side="left",padx=5)
        ttk.Button(f3, text="清空", command=lambda: [self.input_text.delete(1.0,tk.END),self.output_text.delete(1.0,tk.END)]).pack(side="left",padx=5)
        ttk.Button(f3, text="复制结果", command=lambda: (root.clipboard_clear(),root.clipboard_append(self.output_text.get(1.0,tk.END).strip()))).pack(side="left",padx=5)
        ttk.Label(root, text="结果:").pack(anchor="w",padx=20)
        self.output_text = tk.Text(root, height=6, bg="#161b22", fg="#c9d1d9")
        self.output_text.pack(fill="x",padx=20,pady=5)
        self.status = ttk.Label(root, text="就绪"); self.status.pack()

    def run(self):
        text = self.input_text.get(1.0,tk.END).strip()
        if not text: return
        try:
            data = text.encode() if self.mode.get()=="encode" else text
            enc = self.enc.get()
            if self.mode.get()=="encode":
                result = {"base64":base64.b64encode,"base32":base64.b32encode,"base16":base64.b16encode}[enc](data).decode()
            else:
                result = {"base64":base64.b64decode,"base32":base64.b32decode,"base16":base64.b16decode}[enc](data).decode(errors="replace")
            self.output_text.delete(1.0,tk.END); self.output_text.insert(1.0,result)
            self.status.config(text=f"完成 ({len(result)} 字符)")
        except Exception as e:
            messagebox.showerror("错误", str(e))

if __name__ == "__main__":
    root = tk.Tk(); App(root); root.mainloop()
