-- models/stg_ev_stations.sql

SELECT
    -- 1. ดึง ID สถานี
    ID as station_id,

    -- 2. ข้อมูลที่อยู่ (แก้ตรงนี้ให้แล้วครับ เลือกแค่อันเดียว)
    AddressInfo.Title as station_name,
    
    -- ใช้ COALESCE เพื่ออุดรูรั่ว (ถ้าว่างให้ใส่คำว่า 'ไม่ระบุที่อยู่')
    COALESCE(AddressInfo.AddressLine1, 'ไม่ระบุที่อยู่') as address,
    
    AddressInfo.Town as city,
    AddressInfo.StateOrProvince as province,
    AddressInfo.Latitude as latitude,
    AddressInfo.Longitude as longitude,

    -- 3. ข้อมูลหัวจ่าย
    NumberOfPoints as total_charging_points,
    
    -- 4. วันที่อัปเดต
    DateLastStatusUpdate as last_updated

FROM `ev_analytics.raw_ev_stations`