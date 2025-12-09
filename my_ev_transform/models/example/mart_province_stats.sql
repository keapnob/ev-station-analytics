-- models/mart_province_stats.sql

WITH clean_stations AS (
    SELECT 
        -- 1. ส่วน Clean Data: จัดการชื่อจังหวัดให้เป็นมาตรฐานเดียวกัน
        CASE 
            WHEN UPPER(province) LIKE '%BANGKOK%' OR UPPER(province) LIKE '%KRUNG THEP%' THEN 'Bangkok'
            WHEN UPPER(province) LIKE '%CHIANG MAI%' THEN 'Chiang Mai'
            WHEN UPPER(province) LIKE '%CHON BURI%' OR UPPER(province) LIKE '%PATTAYA%' THEN 'Chon Buri'
            WHEN UPPER(province) LIKE '%PHUKET%' THEN 'Phuket'
            WHEN province IS NULL OR province = '' THEN 'Unknown' -- ดักจับทั้ง NULL และค่าว่าง
            ELSE province 
        END as province_clean,
        
        station_id,
        total_charging_points
    FROM {{ ref('stg_ev_stations') }}
)

SELECT 
    province_clean as province,                 -- ใช้ชื่อจังหวัดที่ Clean แล้ว
    COUNT(station_id) as total_stations,        -- นับจำนวนปั๊ม
    SUM(total_charging_points) as total_points, -- นับจำนวนหัวจ่ายรวม
    
    -- (Optional) หาค่าเฉลี่ยหัวจ่ายต่อปั๊ม
    ROUND(SUM(total_charging_points) / NULLIF(COUNT(station_id), 0), 1) as avg_points_per_station

FROM clean_stations -- ⚠️ สำคัญ: ต้องเลือกจาก clean_stations ไม่ใช่ stg_ev_stations
GROUP BY province_clean
ORDER BY total_stations DESC