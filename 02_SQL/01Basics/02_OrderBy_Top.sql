-- Agno'ya göre küçükten büyüğe sıralama
SELECT OgrenciAdi, OgrenciSoyadi, Bolum, Agno
FROM Ogrenciler_tbl
ORDER BY Agno ASC;

-- Agno'ya göre büyükten küçüğe sıralama
SELECT OgrenciAdi, OgrenciSoyadi, Bolum, Agno
FROM Ogrenciler_tbl
ORDER BY Agno DESC;

-- Agno'su en yüksek ilk 3 öğrenciyi getir
SELECT TOP 3 *
FROM Ogrenciler_tbl
ORDER BY Agno DESC;