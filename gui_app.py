import tkinter as tk
from tkinter import messagebox
import json

DATA_FILE = "records.json"
records = []

def load_records():
    global records
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            records = json.load(f)
    except FileNotFoundError:
        records = []

def save_records():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

def refresh_list():
    listbox.delete(0, tk.END)
    for r in records:
        listbox.insert(tk.END, f"{r['kind']} | {r['item']} | {r['amount']}元")
    update_balance()

def update_balance():
    income = sum(r["amount"] for r in records if r["kind"] == "收入")
    expense = sum(r["amount"] for r in records if r["kind"] == "支出")
    balance_label.config(text=f"总收入: {income}元   总支出: {expense}元   结余: {balance_label_value(income, expense)}元")

def balance_label_value(income, expense):
    return income - expense

def add_record():
    item = item_entry.get()
    amount_text = amount_entry.get()
    kind = kind_var.get()

    if not item or not amount_text:
        messagebox.showwarning("提示", "请填写完整信息")
        return

    try:
        amount = float(amount_text)
    except ValueError:
        messagebox.showwarning("提示", "金额必须是数字")
        return

    records.append({"item": item, "amount": amount, "kind": kind})
    save_records()
    refresh_list()

    item_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

# ===== 界面搭建 =====
root = tk.Tk()
root.title("我的记账小软件")
root.geometry("400x450")

tk.Label(root, text="项目:").pack()
item_entry = tk.Entry(root)
item_entry.pack()

tk.Label(root, text="金额:").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

kind_var = tk.StringVar(value="支出")
tk.Radiobutton(root, text="收入", variable=kind_var, value="收入").pack()
tk.Radiobutton(root, text="支出", variable=kind_var, value="支出").pack()

tk.Button(root, text="记一笔", command=add_record).pack(pady=10)

listbox = tk.Listbox(root, width=50, height=12)
listbox.pack(pady=10)

balance_label = tk.Label(root, text="")
balance_label.pack()

load_records()
refresh_list()

root.mainloop()

