-- 1. Tekrarsız bölümleri listele
SELECT DISTINCT Bolum
FROM Ogrenciler_tbl;

-- 2. Bölümlere göre öğrenci sayısı
SELECT Bolum, COUNT(*) AS OgrenciSayisi
FROM Ogrenciler_tbl
GROUP BY Bolum;

-- 3. Bölümlere göre öğrenci sayısı ve not ortalaması
SELECT
    Bolum,
    COUNT(*) AS OgrenciSayisi,
    AVG(Agno) AS OrtalamaAgno
FROM Ogrenciler_tbl
GROUP BY Bolum;

-- 4. Yalnızca ortalaması 2.50 veya üstü olan bölümler
SELECT
    Bolum,
    COUNT(*) AS OgrenciSayisi,
    AVG(Agno) AS OrtalamaAgno
FROM Ogrenciler_tbl
GROUP BY Bolum
HAVING AVG(Agno) >= 2.50;
