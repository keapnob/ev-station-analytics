import pandas as pd
import json
import os

def extract_dlt_local_file():
    # ⚠️ ชื่อไฟล์ต้องตรงกับที่คุณเอาไปวางนะครับ
    source_excel = "data/raw_dlt_stats.xlsx"
    dest_json = "data/raw_dlt_stats.json"

    print(f"🚀 กำลังอ่านไฟล์ Excel: {source_excel} ...")

    if not os.path.exists(source_excel):
        print(f"❌ ไม่เจอไฟล์! กรุณาเช็คว่าไฟล์ชื่อ {source_excel} อยู่ในโฟลเดอร์ data จริงไหม")
        return

    try:
        # อ่าน Excel (header=2 แปลว่าให้ข้าม 2 บรรทัดแรก เพราะไฟล์รัฐบาลชอบมีหัวกระดาษรกๆ)
        # ถ้าไฟล์คุณหัวตารางอยู่บรรทัดแรก ให้แก้เป็น header=0
        df = pd.read_excel(source_excel, engine='openpyxl', header=2)
        
        # ล้างชื่อคอลัมน์ให้สะอาด (ลบช่องว่าง, เปลี่ยนเป็นตัวเล็ก)
        df.columns = [str(col).strip().replace(" ", "_").replace(".", "").lower() for col in df.columns]
        
        # แปลงวันที่ (ถ้ามี) ให้เป็น String
        df = df.astype(str)

        print(f"✅ อ่านสำเร็จ! พบข้อมูล {len(df)} แถว")
        print(f"ตัวอย่างคอลัมน์: {df.columns.tolist()[:5]}...")

        # บันทึกเป็น NDJSON
        with open(dest_json, "w", encoding="utf-8") as f:
            for _, row in df.iterrows():
                # แปลงแต่ละแถวเป็น Dictionary แล้วเซฟ
                json.dump(row.to_dict(), f, ensure_ascii=False)
                f.write('\n')

        print(f"💾 แปลงเป็น JSON เรียบร้อยที่: {dest_json}")

    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาด: {e}")

if __name__ == "__main__":
    extract_dlt_local_file()