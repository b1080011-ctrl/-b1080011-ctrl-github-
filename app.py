import datetime


def save_record(category, amount):
    """將消費紀錄存入檔案"""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("ledger.txt", "a", encoding="utf-8") as f:
        f.write(f"{timestamp}, {category}, {amount}\n")


def show_records():
    """讀取並顯示所有紀錄"""
    print("\n--- 歷史消費紀錄 ---")
    try:
        with open("ledger.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
            if not lines:
                print("目前沒有任何紀錄。")
                return

            total = 0
            for line in lines:
                print(line.strip())
                # 假設格式為: 時間, 類別, 金額
                parts = line.split(",")
                total += float(parts[2])
            print(f"-------------------\n總計支出：{total} 元")
    except FileNotFoundError:
        print("尚未建立任何紀錄檔案。")


def main():
    while True:
        print("\n--- 簡易記帳系統 ---")
        print("1. 新增消費")
        print("2. 查看紀錄")
        print("3. 離開程式")

        choice = input("請選擇功能 (1/2/3): ")

        if choice == '1':
            category = input("請輸入消費項目 (例如: 午餐): ")
            try:
                amount = float(input("請輸入金額: "))
                save_record(category, amount)
                print("紀錄成功！")
            except ValueError:
                print("錯誤：金額請輸入數字。")

        elif choice == '2':
            show_records()

        elif choice == '3':
            print("再見，小花！記得要節省開支喔。")
            break
        else:
            print("無效的選擇，請重新輸入。")


if __name__ == "__main__":
    main()