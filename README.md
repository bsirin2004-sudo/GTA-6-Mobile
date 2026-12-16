# GTA 6 Mobile — Fan Launcher / Bora Games

Bu proje oyun dosyası olmayan, Winlator 11.3 tabanlı bir fan launcher APK'sı üretmek için hazırlanmıştır. Rockstar Games ile bağlantılı değildir. Tam emülatör motoru ZIP içinde yoktur; build sırasında resmî Winlator APK'sından alınır. Orijinal Winlator 11.3 (150 MB) SHA-256 kontrolü yapılır. DEX, assets ve native kütüphaneler değiştirilmeden korunur; build sonrasında her dosya hash ile denetlenir. Yeni ikon, Android uygulama adı ve ek `libboraemu.so` dahil edilir. Ek `.so` uygulamanın koduna bağlı değildir, kendi başına emülasyon yapmaz. İç arayüz Winlator arayüzüdür, sıfırdan yazılmış oyun arayüzü değildir. Orijinal Android paket kimliği korunur (Winlator ile yan yana kurulamaz); yeniden imzalandığı için mevcut Winlator'ı güncelleyemez. Mevcut kurulum ve verileri silmeden önce yedekleyin. Bu build'de cihaz testi yapılmadı; bazı runtime bileşenleri ilk açılışta kurulum/indirme gerektirebilir. GTA VI uyumluluğu ve FPS doğrulanmadı.

## GitHub Actions
1. ZIP'i çıkarın. Yeni boş bir GitHub deposu açın (private olabilir).
2. ZIP içindeki tüm dosyaları deponun köküne aktarın; gizli `.github/workflows/build.yml` dahil olmalı. Git komutu veya web üzerinden klasör yapısını koruyarak aktarın.
3. Actions > Build GTA 6 Mobile Fan Launcher > Run workflow. main/master push da build başlatır.
4. Yeşil tamamlanmış işin Summary bölümünde Artifacts > GTA6Mobile-FanLauncher-ARM64 indirin, ZIP içindeki APK'yı çıkarın.
5. APK'yı Android'e yükleyin, Winlator'ın ilk açılış kurulumunu tamamlayın. Containers/Shortcuts bölümünde kendi yasal PC oyun dosyalarınızı bağlayın.

## Yerelde (Linux, JDK 17, Python 3, Android SDK Build Tools 35.0.0)
`bash tools/build.sh` veya önceden indirdiğiniz özgün APK ile `bash tools/build.sh /path/Winlator_11.3.apk`. `ANDROID_SDK_ROOT` veya `ANDROID_HOME` tanımlı olmalı. `APKTOOL_JAR` ile yerel Apktool JAR sağlanabilir.

## Kaynaklar ve lisanslar
- Winlator: https://github.com/brunodev85/winlator (LGPL-2.1; upstream lisans ve bildirimleri koruyun). Sürüm: https://github.com/brunodev85/winlator/releases/tag/v11.3.0
- Winlator uygulama kaynak kodu: https://github.com/brunodev85/winlator-app
- Wine, Box86/Box64, DXVK, VKD3D ve diğer upstream bileşenler kendi lisanslarına tabidir. APK'yı yeniden dağıtırken ilgili kaynak ve lisans yükümlülüklerini yerine getirin. Bu depo motoru yeniden dağıtmaz, kullanıcı için build tarifi sunar.
- Apktool: https://github.com/iBotPeaches/Apktool
- Fan logo: özgün tipografik tasarım; resmî Rockstar logosu değildir.
