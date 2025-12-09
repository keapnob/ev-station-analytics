#import requests
import requests
import json
import os

def extract_ev_data():
    """
    ฟังก์ชันสำหรับดึงข้อมูลสถานีชาร์จ EV ทั่วประเทศไทยจาก Open Charge Map API
    """
    # URL ของ API
    url = "https://api.openchargemap.io/v3/poi/"
    
    # ⚠️ สำคัญ: ใส่ API Key ของคุณตรงนี้ (สำหรับการทดสอบ)
    # ถ้ายังไม่มี ให้ลองรันดูก่อน บางครั้ง API ยอมให้ดึงข้อมูลจำนวนน้อยๆ ได้โดยไม่ต้องใช้ Key
    # แต่ถ้าจะเอาชัวร์ มัครฟรีได้ที่: https://openchargemap.org/site/develop/api
    API_KEY = "10ab8602-a6eb-425a-8c37-0069a7aafeb6"  # <-- ใส่ Key ตรงนี้ (ถ้ามี)

    # กำหนด Parameters สำหรับการดึงข้อมูล
    params = {
        "output": "json",
        "countrycode": "TH",   # รหัสประเทศ TH = Thailand
        "maxresults": 10000,   # ดึงมาสูงสุด 10,000 จุด (ครอบคลุมทั่วไทยแน่นอน)
        "compact": True,       # เอาข้อมูลแบบย่อ (ไฟล์จะได้ไม่ใหญ่เกิน)
        "verbose": False,
        "key": "10ab8602-a6eb-425a-8c37-0069a7aafeb6"
 
    }

    print(f"🚀 กำลังดึงข้อมูลจาก Open Charge Map (Country: TH)...")
    
    try:
        response = requests.get(url, params=params)
        
        # เช็คสถานะการตอบกลับ (200 = OK)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ ดึงข้อมูลสำเร็จ! พบสถานีจำนวน: {len(data)} แห่ง")
            
            # สร้าง Folder 'data' ถ้ายังไม่มี
            os.makedirs("data", exist_ok=True)
            # บันทึกเป็นไฟล์ NDJSON (Newline Delimited JSON) เพื่อเอาใจ BigQuery
            file_path = "data/raw_ev_stations.json"
            
            with open(file_path, "w", encoding="utf-8") as f:
                for entry in data:
                    # เขียนทีละบรรทัด ไม่ต้องมี [ ] ครอบ
                    json.dump(entry, f, ensure_ascii=False)
                    f.write('\n') # ขึ้นบรรทัดใหม่
                
            print(f"💾 บันทึกไฟล์เรียบร้อยที่: {file_path}")
        else:
            print(f"❌ เกิดข้อผิดพลาด: Status Code {response.status_code}")
            print(f"Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    extract_ev_data()