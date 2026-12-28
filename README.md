# AD X-Ray Studio (Admin + AD Vault + Injectable Inspector)

## شامل کردہ ایپس اور فائلیں
1. **AD Vault (`AD_Vault.apk`)**: 33 منٹ والی DEX ریسرچ، تمام APIs، Bloks routes، Dex Editor Plus کے کاپی پیسٹ کی ورڈز، اور لائیو Firebase کیپچر ڈیٹا۔ اس میں آپ کبھی بھی **Firebase URL** تبدیل کر سکتے ہیں۔
2. **AD X-Ray Admin (`AD_XRay_Admin.apk` + `Admin_Panel/AD_XRay_Admin.html`)**: ریموٹ سے Inspect Mode، SSL Pinning Bypass، Country/Timezone، HTTP Proxy، Auto-Update بلاکر، Route Launcher اور **Dynamic Firebase URL** تبدیل کرنے کا مکمل پینل۔ (ماسٹر پاس ورڈ: `Asad1234@`)
3. **AD Inspector Engine (`inspector_src/`)**: آپ کی APK میں انجیکٹ ہونے والا انجن جو فلوٹنگ `🎯 X-Ray` بٹن کے ذریعے اسکرین کا ٹیکسٹ/کوکیز اور WebView DOM باڈی سیدھا Firebase پر بھیجتا ہے اور لانگ پریس پر Firebase لنک بدلنے دیتا ہے۔
4. **DEX Deep Scanner (`scripts/dex_deep_scanner.py`)**: نئی ریپو میں آپ جو بھی APK اپ لوڈ کریں گے، GitHub Actions خودکار طور پر اس کے اندر موجود تمام URLs، Bloks Routes اور Key Classes کی JSON رپورٹ نکال کر دے گا۔
