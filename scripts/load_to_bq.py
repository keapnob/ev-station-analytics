from google.cloud import bigquery
from datetime import datetime
import os

def load_gcs_to_bigquery(bucket_name, gcs_path, dataset_id, table_id, key_path):
    # ยืนยันตัวตน
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = key_path
    client = bigquery.Client()
    
    # Config: บอกให้ BigQuery รู้ว่าเป็นไฟล์ JSON แบบ Newline Delimited
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.NEWLINE_DELIMITED_JSON,
        autodetect=True,             # ให้เดาชื่อคอลัมน์เอง
        write_disposition="WRITE_TRUNCATE", # ลบของเก่าแล้วเขียนทับ
        ignore_unknown_values=True   # ถ้าเจอคอลัมน์แปลกๆ ให้ข้ามไป (กัน Error)
    )
    
    uri = f"gs://{bucket_name}/{gcs_path}"
    table_ref = f"{client.project}.{dataset_id}.{table_id}"

    print(f"📥 กำลังโหลด: {uri} -> ตาราง: {table_id}")

    try:
        load_job = client.load_table_from_uri(
            uri, table_ref, job_config=job_config
        )
        load_job.result()  # รอจนเสร็จ

        # เช็คผลลัพธ์
        table = client.get_table(table_ref)
        print(f"✅ สำเร็จ! ตาราง {table_id} มีข้อมูล {table.num_rows} แถว")
        
    except Exception as e:
        print(f"❌ Error โหลดตาราง {table_id}: {e}")

if __name__ == "__main__":
    # --- ⚙️ CONFIGURATION ---
    KEY_PATH = "gcp-key.json"
    BUCKET_NAME = "ev-datalake-2025-peak"  # ⚠️ ใส่ชื่อ Bucket ของคุณ
    DATASET_ID = "ev_analytics"
    
    # วันที่ปัจจุบัน (เพื่อให้ตรงกับ folder บน Cloud)
    today = datetime.now().strftime("%Y-%m-%d")

    # รายชื่อไฟล์ที่จะโหลดเข้า BigQuery
    tables_to_load = [
        {
            "gcs_path": f"raw_data/ev_stations/{today}/stations.json",
            "table_id": "raw_ev_stations"
        },
        {
            "gcs_path": f"raw_data/osm_places/{today}/places.json",
            "table_id": "raw_osm_places"
        },
        {
            "gcs_path": f"raw_data/dlt_stats/{today}/stats.json",
            "table_id": "raw_dlt_stats"
        }
    ]

    print(f"--- เริ่มต้นโหลดข้อมูลเข้า BigQuery ({today}) ---")
    
    for item in tables_to_load:
        load_gcs_to_bigquery(
            BUCKET_NAME, 
            item["gcs_path"], 
            DATASET_ID, 
            item["table_id"], 
            KEY_PATH
        )