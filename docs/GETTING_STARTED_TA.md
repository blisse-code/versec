# விரைவில் தொடங்கு (VERSEC)

**தேவைகள்:** Docker; விருப்பமாக GPU; Hugging Face டோக்கன் (மாடல் உரிமம் பொறுத்தது)

1) `.env.example` ஐ `.env` ஆக நகலெடுத்து `HF_MODEL_ID` அமைக்கவும்
2) Docker ஐ இயக்கவும்:
   ```
   docker compose up --build
   ```
3) கண்டெய்னர் ஷெல்லில்:
   ```
   python scripts/run_batteries.py --batteries A,T,G,R,S,P,Cpx,E,F
   python scripts/render_report.py
   ```

**வெளியீடு:** `reports/summary.json` மற்றும் `reports/VERSEC_Run_Report.pdf`

> குறிப்பு: உரிமத்திற்கான அதிகாரப்பூர்வ உரை ஆங்கிலத்தில் உள்ளது (LICENSE-CODE, LICENSE-DOCS)।
