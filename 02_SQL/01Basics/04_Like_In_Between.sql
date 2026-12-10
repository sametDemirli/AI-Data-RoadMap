-- 1. Bölümü "bilg" ifadesini içeren öğrencileri listele
SELECT OgrenciAdi, OgrenciSoyadi, Bolum
FROM Ogrenciler_tbl
WHERE Bolum LIKE '%bilg%';


-- 2. Bölümü Bilgisayar veya Metalurji olan öğrencileri getir
SELECT OgrenciAdi, OgrenciSoyadi, Bolum, Agno
FROM Ogrenciler_tbl
WHERE Bolum IN ('bilgisayar', 'metalurji');


-- 3. AGNO'su 2.50 ile 3.50 arasında olan öğrencileri getir
SELECT OgrenciAdi, OgrenciSoyadi, Bolum, Agno
FROM Ogrenciler_tbl
WHERE Agno BETWEEN 2.50 AND 3.50;


-- 4. Üç koşulu birlikte kullan
SELECT *
FROM Ogrenciler_tbl
WHERE Bolum IN ('bilgisayar', 'metalurji')
  AND Agno BETWEEN 2.50 AND 3.50
  AND OgrenciAdi LIKE 's%';