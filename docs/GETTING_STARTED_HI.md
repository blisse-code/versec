# त्वरित आरम्भ (VERSEC)

**पूर्व-आवश्यकताएँ:** Docker; वैकल्पिक GPU; वैकल्पिक Hugging Face टोकन (मॉडल लाइसेंस पर निर्भर)

1) `.env.example` को कॉपी कर `.env` बनाइए और `HF_MODEL_ID` सेट कीजिए
2) Docker चलाइए:
   ```
   docker compose up --build
   ```
3) कंटेनर शेल के अंदर बैटरियाँ चलाइए:
   ```
   python scripts/run_batteries.py --batteries A,T,G,R,S,P,Cpx,E,F
   python scripts/render_report.py
   ```

**आउटपुट:** `reports/summary.json` और `reports/VERSEC_Run_Report.pdf`

> नोट: कानूनी रूप से मान्य लाइसेंस पाठ अंग्रेज़ी में है (LICENSE-CODE, LICENSE-DOCS)।
