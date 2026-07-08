İ2I Academy — Basit NLP Sentiment Analizi

Proje açıklaması
- Bu küçük proje, CSV içindeki kullanıcı yorumlarını okuyup basit duygu (sentiment) analizi çalışmaları için hazırlar ve örnek çalışma dosyası içerir.

Dosyalar
- `nlp_sentiment_analysis.py`: Ana çalışma script'i.
- `reviews.csv`: Orijinal küçük örnek veri kümesi.
- `reviews_with_sentiment.csv`: Örnek çıktı (etiketlenmiş yorumlar).

Gereksinimler
- Python 3.8+ (3.11 tavsiye edilir)
- pip paketleri:
  - pandas

Kurulum ve çalıştırma
1. Sanal ortam oluşturun (opsiyonel ama önerilir):
```
python -m venv .venv
.\\venv\\Scripts\\activate    # Windows
source .venv/bin/activate     # macOS / Linux
```
2. Gerekli paketleri yükleyin:
```
pip install pandas
```
3. Script'i çalıştırın:
```
python nlp_sentiment_analysis.py
```


```

Notlar
- Eğer isterseniz, bana uzak depo URL'sini verirseniz veya benim için git komutlarını çalıştırmamı onaylarsanız, sizin yerinize `git init` / `git add` / `git commit` ve `git push` adımlarını çalıştırabilirim. Ancak kimlik bilgilerinizi (kullanıcı/parola veya PAT) paylaşmayın; VS Code ortamınızda zaten oturum açtıysanız otomatik olarak çalışabilir.
