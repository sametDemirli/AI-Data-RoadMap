-- 1. AGNO değerine göre durum belirle
SELECT *,
    CASE
        WHEN Agno >= 3.0 THEN 'Yüksek'
        WHEN Agno >= 2.5 THEN 'Orta'
        ELSE 'Düşük'
    END AS Durum
FROM Ogrenciler_tbl;


-- 2. AGNO değeri NULL olan öğrencileri bul
SELECT *
FROM Ogrenciler_tbl
WHERE Agno IS NULL;


-- 3. AGNO değeri NULL olmayan öğrencileri bul
SELECT *
FROM Ogrenciler_tbl
WHERE Agno IS NOT NULL;