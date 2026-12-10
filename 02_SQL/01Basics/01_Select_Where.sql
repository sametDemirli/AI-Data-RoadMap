-- 1. Agno'su en az 2.50 olan öğrenciler
SELECT OgrenciAdi, OgrenciSoyadi, Bolum, Agno
FROM Ogrenciler_tbl
WHERE Agno >= 2.50;

-- 2. Bilgisayar veya Metalurji bölümündeki öğrenciler
SELECT OgrenciAdi, OgrenciSoyadi, Bolum, Agno
FROM Ogrenciler_tbl
WHERE Agno >= 2.50
  AND (Bolum = 'bilgisayar' OR Bolum = 'metalurji');