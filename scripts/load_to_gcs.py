from google.cloud import storage
from datetime import datetime
import os

def upload_to_gcs(bucket_name, source_file_name, destination_blob_name, key_path):
    """
    ฟังก์ชันสำหรับอัปโหลดไฟล์เดียวขึ้น GCS
    """
    # เช็คก่อนว่ามีไฟล์ต้นทางไหม?
    if not os.path.exists(source_file_name):
        print(f"⚠️ ข้าม: ไม่พบไฟล์ '{source_file_name}' ในเครื่อง (ลองรัน script extract ก่อนนะ)")
        return

    print(f"🚀 กำลังเชื่อมต่อ GCS สำหรับไฟล์: {source_file_name}")
    
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = key_path
    
    try:
        storage_client = storage.Client()
        bucket = storage_client.bucket(bucket_name)
        blob = bucket.blob(destination_blob_name)
        
        print(f"📤 กำลังส่ง: {source_file_name} -> gs://{bucket_name}/{destination_blob_name}")
        blob.upload_from_filename(source_file_name)
        
        print(f"✅ สำเร็จ!")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    # --- ⚙️ CONFIGURATION ---
    KEY_PATH = "gcp-key.json"
    BUCKET_NAME = "ev-datalake-2025-peak"  # ⚠️ เช็คชื่อ Bucket ให้ถูกต้อง
    
    # ✅ แก้จุดตาย: ใช้วันที่ปัจจุบัน (ให้ตรงกับ load_to_bq)
    today = datetime.now().strftime("%Y-%m-%d")

    # รายชื่อไฟล์ที่จะส่ง (ต้องมีครบ 3 อัน)
    files_to_upload = [
        {
            "source": "data/raw_ev_stations.json",
            "dest": f"raw_data/ev_stations/{today}/stations.json" # ใช้ตัวแปร today
        },
        {
            "source": "data/raw_osm_places.json",
            "dest": f"raw_data/osm_places/{today}/places.json"
        },
        {
            "source": "data/raw_dlt_stats.json",
            "dest": f"raw_data/dlt_stats/{today}/stats.json"
        }
    ]

    print(f"--- เริ่มต้นอัปโหลดประจำวันที่ {today} ---")

    for file_info in files_to_upload:
        upload_to_gcs(
            BUCKET_NAME, 
            file_info["source"], 
            file_info["dest"], 
            KEY_PATH
        )
        print("-" * 30)