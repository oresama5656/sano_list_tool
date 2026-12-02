import csv
import os
import pyperclip
import re

def format_misyu():
    input_file = "調剤患者一覧.txt"
    if not os.path.exists(input_file):
        print(f"Error: {input_file} が見つかりません。")
        return

    output_lines = []
    
    # Try different encodings
    for encoding in ['utf-8', 'shift-jis', 'cp932']:
        try:
            with open(input_file, mode='r', encoding=encoding) as f:
                reader = csv.reader(f)
                header = next(reader)
                
                # Check if it looks like the right file
                # Indices: 1:Date, 5:Name, 12:Fee, 13:Eval, 14:Other
                for row in reader:
                    if not row or len(row) < 15:
                        continue
                    
                    if "合計" in row[1]:
                        continue
                        
                    date_val = row[1]
                    # Convert 2026/04/01 -> 4月1日
                    match = re.search(r'(\d{4})[/-](\d{1,2})[/-](\d{1,2})', date_val)
                    if match:
                        date_val = f"{int(match.group(2))}月{int(match.group(3))}日"
                    
                    name = row[5].replace("　", " ").strip()
                    
                    # Sum fees
                    try:
                        fee1 = int(row[12].replace(",", "")) if row[12] else 0
                        fee2 = int(row[13].replace(",", "")) if row[13] else 0
                        fee3 = int(row[14].replace(",", "")) if row[14] else 0
                        total = fee1 + fee2 + fee3
                    except ValueError:
                        total = 0
                        
                    output_lines.append(f"{date_val}\t{name}\t{total}")
                
                break # Success
        except (UnicodeDecodeError, StopIteration):
            continue

    result = "\n".join(output_lines)
    pyperclip.copy(result)
    print("変換完了！クリップボードにコピーしました。")
    print("-" * 30)
    print(result[:200] + "..." if len(result) > 200 else result)
    print("-" * 30)

if __name__ == "__main__":
    format_misyu()
    input("Enterキーで終了します...")
