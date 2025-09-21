# 🧳 Travel Assistant AI (Santai)

Hai! Ini project kecil buat nemenin kamu mikirin itinerary jalan-jalan.\
Simple banget: masukin pertanyaan, si bot jawab dengan gaya santai ala
temen ngobrol.

## 🚀 Cara Pakai

1.  Clone repo ini atau download zip.

2.  Bikin environment baru (conda/venv).

3.  Install requirements:

    ``` bash
    pip install -r requirements.txt
    ```

4.  Bikin file `.env` di root, isi:

        GEMINI_API_KEY="API_KEY_KAMU"

5.  Jalanin:

    ``` bash
    streamlit run app_travel_assistant.py
    ```

## 🌐 Deploy ke Streamlit Cloud

-   Push repo ke GitHub.
-   Di Streamlit Cloud, tambah secret `GEMINI_API_KEY`.
-   Deploy, beres! 🎉

## ✨ Catatan

-   Persona udah dikunci jadi **Travel Assistant** + gaya **santai**.
-   Jangan terlalu serius, ini buat fun & ide itinerary aja.
