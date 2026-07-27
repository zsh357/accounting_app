import json
records = []

DATA_FILE = "records.json"

def save_records():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

def load_records():
    global records
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            records = json.load(f)
    except FileNotFoundError:
        records = []

def add_record():
    item = input("记录项目(比如:工资、买菜): ")
    amount = float(input("金额: "))
    kind = input("类型(输入 收入 或 支出): ")
    records.append({"item": item, "amount": amount, "kind": kind})
    save_records()
    print("记录成功!\n")

def show_records():
    print("\n===== 账目明细 =====")
    for r in records:
        print(f"{r['kind']} | {r['item']} | {r['amount']}元")
    print()

def show_balance():
    income = sum(r["amount"] for r in records if r["kind"] == "收入")
    expense = sum(r["amount"] for r in records if r["kind"] == "支出")
    balance = income - expense
    print(f"\n总收入: {income}元  总支出: {expense}元  结余: {balance}元\n")

def main():
    load_records()
    while True:
        print("==== 记账小软件 ====")
        print("1. 记一笔账")
        print("2. 查看明细")
        print("3. 查看结余")
        print("4. 退出")
        choice = input("请选择(1-4): ")

        if choice == "1":
            add_record()
        elif choice == "2":
            show_records()
        elif choice == "3":
            show_balance()
        elif choice == "4":
            print("再见!")
            break
        else:
            print("输入有误,请重新选择\n")

if __name__ == "__main__":
    main()


