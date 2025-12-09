import requests
import json
import os
import time

def extract_osm_data():
    """
    ดึงข้อมูลสถานที่ (POI) จาก OpenStreetMap
    แก้ปัญหา: เปลี่ยนมาดึงเฉพาะใน 'กรุงเทพฯ' (Bounding Box) เพื่อให้ได้ข้อมูลชัวร์ๆ ไม่ Timeout
    """
    overpass_url = "http://overpass-api.de/api/interpreter"
    
    # Query: หา Cafe และ Mall ในพิกัดกรุงเทพฯ (13.6-13.9, 100.3-100.7)
    # เราใช้ Bounding Box แทน Area Id เพื่อความรวดเร็วและแม่นยำ
    overpass_query = """
    [out:json][timeout:25];
    (
      node["amenity"="cafe"](13.6,100.3,13.9,100.7);
      node["shop"="mall"](13.6,100.3,13.9,100.7);
      node["shop"="supermarket"](13.6,100.3,13.9,100.7);
    );
    out body;
    """
    
    print("🚀 กำลังดึงข้อมูล Cafe/Mall ในกรุงเทพฯ จาก OSM...")
    
    try:
        response = requests.get(overpass_url, params={'data': overpass_query})
        
        if response.status_code == 200:
            data = response.json()
            elements = data.get('elements', [])
            print(f"✅ ดึงข้อมูลสำเร็จ! พบสถานที่จำนวน: {len(elements)} แห่ง")
            
            # ถ้ายังได้ 0 อยู่ แปลว่า API อาจจะบล็อกชั่วคราว ให้ลองอีกที
            if len(elements) == 0:
                print("⚠️ แปลกมาก... ไม่เจอข้อมูลเลย ลองรันใหม่อีกครั้งนะครับ")
            
            # บันทึกไฟล์
            os.makedirs("data", exist_ok=True)
            file_path = "data/raw_osm_places.json"
            
            with open(file_path, "w", encoding="utf-8") as f:
                for entry in elements:
                    clean_entry = {
                        "osm_id": entry.get("id"),
                        "name": entry.get("tags", {}).get("name", "Unknown"),
                        "type": entry.get("tags", {}).get("amenity") or entry.get("tags", {}).get("shop"),
                        "lat": entry.get("lat"),
                        "lon": entry.get("lon")
                    }
                    # เอาเฉพาะที่มีชื่อ
                    if clean_entry["name"] != "Unknown":
                        json.dump(clean_entry, f, ensure_ascii=False)
                        f.write('\n')
            
            print(f"💾 บันทึกไฟล์เรียบร้อยที่: {file_path}")
            
        else:
            print(f"❌ Error OSM: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")

if __name__ == "__main__":
    extract_osm_data()