"""Küçük yapım araçları. Hepsi film klasöründen değil, her yerden çalışır; veri klasörü motor.VERI (TRUVA_VERI ortam değişkeni).
kareler.py CIKTI.jpg SUTUN v..      seçili video saniyelerini tek sayfaya dizer (BOY=540 hızlı, 1080 son bakış)
kesit.py CIKTI.jpg KAT v:x0,y0,x1,y1..   1080p'den bölge büyütür
dene.py HARF [adım]                  sahneyi 72p'de baştan sona koşar, hata veren anları yazar
eksik.py                             1080p'de çizilmemiş dilimler (harf, başı, sonu)
dilim_tasi.py HARF a-b [a-b..]       küçük düzeltmeden sonra yalnız bu saniyelere değen dilimler çizilsin, ötekiler yeni özete bağlansın
dagit.sh IS HARFLER                  eksik dilimleri IS koşut listeye bölüp çizer"""
