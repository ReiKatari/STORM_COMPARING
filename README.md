<p align="center">
  <img src="logo.png" alt="STORM COMPARING" width="128" height="128"/>
</p>

<h1 align="center">STORM COMPARING</h1>

<p align="center">
  <img src="https://img.shields.io/badge/%D0%9F%D0%BB%D0%B0%D1%82%D1%84%D0%BE%D1%80%D0%BC%D0%B0-Windows_10_%2F_11-3b82f6?style=for-the-badge" alt="Платформа Windows 10 / 11"/>
  <img src="https://img.shields.io/badge/%D0%AF%D0%B7%D1%8B%D0%BA-Python-8b5cf6?style=for-the-badge&logo=python&logoColor=white" alt="Язык Python"/>
  <img src="https://img.shields.io/badge/%D0%94%D0%B8%D1%84%D1%84_%D0%BA%D0%BE%D0%B4%D0%B0-Monaco_Editor_%2F_Myers_Diff-06b6d4?style=for-the-badge" alt="Дифф кода Monaco Editor / Myers Diff"/>
  <img src="https://img.shields.io/badge/%D0%91%D0%B8%D0%BD%D0%B0%D1%80%D0%BD%D1%8B%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7-Hex_%2F_ROM_%2F_EXE-10b981?style=for-the-badge" alt="Бинарный анализ Hex / ROM / EXE"/>
  <img src="https://img.shields.io/badge/%D0%A5%D0%B5%D1%88%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5-SHA--256_%2F_MD5_%2F_CRC32-f59e0b?style=for-the-badge" alt="Хеширование SHA-256 / MD5 / CRC32"/>
  <img src="https://img.shields.io/badge/%D0%AD%D0%BA%D0%BE%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0-STORM_SOFT-ec4899?style=for-the-badge" alt="Экосистема STORM SOFT"/>
</p>

## Описание

**STORM COMPARING** - инструмент для визуального и бинарного сравнения файлов, исходного кода, дампов памяти, образов ROM и структуры каталогов под Windows. Проект сочетает основной Python-модуль (`stormcomparing.py`) со спецификацией сборки (`STORM COMPARING.spec`), потоковое хеширование SHA-256, MD5 и CRC32, алгоритм Myers Diff, а также модули визуального и побайтового анализа больших файлов и сложных структур данных.

## Происхождение и форки

Оригинальная разработка в составе экосистемы **STORM SOFT**, созданная для визуального, текстового и побайтового сравнения файлов, исходного кода, образов ROM, дампов памяти и структур каталогов.

## Описание технологического стека

- **Основной язык и сборка**: Python (`stormcomparing.py`) с конфигурацией упаковки `STORM COMPARING.spec` для развертывания на Windows.
- **Дополнительные технологии проекта**: TypeScript, JavaScript, Rust/C++ (бинарные модули сравнения), интерфейс Electron / React и редактор Monaco Editor (движок VS Code Diff).
- **Алгоритмы анализа**: Myers Diff Algorithm для построчного сравнения и потоковое хеширование SHA-256, MD5, CRC32.
- **Ресурсы репозитория**: графические материалы (`app.ico`, `logo.png`) и вспомогательные каталоги `Sources` и `Files`.

## Ключевые возможности

- **Построчный и визуальный дифф кода**: синхронная прокрутка панелей, подсветка синтаксиса для более чем 50 языков программирования и выявление перемещенных блоков.
- **Бинарное сравнение ROM и EXE**: побайтовое сравнение бинарных файлов и дампов памяти любого объема с отображением hex-смещений и встроенным генератором патчей.
- **Сравнение структуры каталогов**: быстрое сканирование директорий с наглядным выделением добавленных, измененных и удаленных файлов.
- **Потоковое хеширование**: проверка целостности и быстрое сопоставление объектов по алгоритмам SHA-256, MD5 и CRC32.
- **Оптимизация для больших объемов**: обработка крупных бинарных образов, дампов и вложенных каталогов без лишних задержек интерфейса.

## Поддерживаемые платформы и форматы

- **Операционные системы**: Windows 10 и Windows 11 (архитектуры x64 и ARM64).
- **Объекты сравнения**: файлы исходного кода, бинарные модули EXE, образы ROM, дампы памяти и иерархии каталогов.

## Установка и запуск

- **Готовые сборки (Releases)**: скачайте установочный файл `Setup.exe` или портативный архив `Portable.zip` из раздела **Releases** на GitHub.
- **Установка или портативный запуск**: выполните установку через `Setup.exe` либо распакуйте `Portable.zip` в любую удобную папку для запуска без инсталляции.
- **Запуск из исходного кода**: убедитесь в наличии Python и выполните `python stormcomparing.py` из корня репозитория (при необходимости соберите исполняемый файл по `STORM COMPARING.spec`).

## Благодарности

- **Программы и утилиты**: команда **Monaco Editor (Microsoft)** - за движок сравнения текстовых данных и подсветку синтаксиса (VS Code Diff).
- **Технологии и библиотеки**: **Eugene Myers** - за фундаментальный алгоритм поиска различий (Myers Diff Algorithm), а также алгоритмы потокового хеширования SHA-256, MD5 и CRC32.
- **Форматы и сервисы**: сообщество разработчиков инструментов реверс-инжиниринга - за методики бинарного анализа дампов памяти, EXE и образов ROM.
- **Дизайн-система и экосистема**: **STORM SOFT** - разработка, сборка и развитие инструмента в составе единой экосистемы.

## Локализация и описание на 16 языках

<details>
<summary><strong>Deutsch</strong></summary>

<div>

**Ein Werkzeug fuer den visuellen und binaeren Vergleich von Dateien, Quellcode, Speicherabzuegen, ROM-Images und Verzeichnissen unter Windows.**

- **Zeilenweiser und visueller Code-Diff**: Synchrones Scrollen, Syntaxhervorhebung fuer ueber 50 Sprachen und Erkennung verschobener Codebloecke.
- **Binaervergleich fuer ROM und EXE**: Bytegenauer Vergleich beliebig grosser Binaerdateien und Speicherabzuege mit Hex-Offsets und Patch-Generator.
- **Verzeichnisstruktur-Vergleich**: Schnelles Scannen von Ordnern zur Erkennung hinzugefuegter, geaenderter und geloeschter Dateien.
- **Streaming-Hashing**: Schnelle Integritaetspruefung und Abgleich von Dateien ueber SHA-256, MD5 und CRC32.

Laden Sie Setup.exe oder das Archiv Portable.zip aus den GitHub Releases herunter oder starten Sie python stormcomparing.py direkt aus dem Quellcode.

</div>

</details>

<details>
<summary><strong>English</strong></summary>

<div>

**A visual and binary comparison tool for files, source code, memory dumps, ROM images, and directory trees on Windows.**

- **Line-by-line and visual code diff**: Synchronized scrolling, syntax highlighting for 50+ languages, and detection of moved code blocks.
- **Binary ROM and EXE comparison**: Byte-level comparison of binary files and memory dumps of any size with hex offsets and a patch generator.
- **Directory structure comparison**: Fast folder scanning that highlights added, modified, and removed files.
- **Streaming hash verification**: Fast integrity checking and file matching powered by SHA-256, MD5, and CRC32.

Download Setup.exe or Portable.zip from GitHub Releases, or run python stormcomparing.py directly from the source repository.

</div>

</details>

<details>
<summary><strong>Español</strong></summary>

<div>

**Herramienta para la comparacion visual y binaria de archivos, codigo fuente, volcados de memoria, imagenes ROM y directorios en Windows.**

- **Comparacion visual y linea por linea**: Desplazamiento sincronizado, resaltado de sintaxis para mas de 50 lenguajes y deteccion de bloques movidos.
- **Comparacion binaria de ROM y EXE**: Analisis byte a byte de archivos binarios y volcados de memoria de cualquier tamano con desplazamientos hex y generador de parches.
- **Comparacion de directorios**: Escaneo rapido de carpetas para identificar archivos anadidos, modificados y eliminados.
- **Hashing en flujo**: Verificacion rapida de integridad y coincidencia mediante SHA-256, MD5 y CRC32.

Descarga Setup.exe o Portable.zip desde GitHub Releases, o ejecuta python stormcomparing.py directamente desde el codigo fuente.

</div>

</details>

<details>
<summary><strong>Français</strong></summary>

<div>

**Outil de comparaison visuelle et binaire de fichiers, de code source, de dumps memoire, d'images ROM et de repertoires sous Windows.**

- **Diff de code ligne par ligne et visuel**: Defilement synchronise, coloration syntaxique pour plus de 50 langages et detection des blocs deplaces.
- **Comparaison binaire ROM et EXE**: Analyse octet par octet de fichiers binaires et de dumps memoire de toute taille avec decalages hex et generateur de patchs.
- **Comparaison de repertoires**: Analyse rapide des dossiers pour identifier les fichiers ajoutes, modifies et supprimes.
- **Hachage en flux continu**: Verification rapide d'integrite et de correspondance via SHA-256, MD5 et CRC32.

Telechargez Setup.exe ou Portable.zip depuis GitHub Releases, ou lancez python stormcomparing.py directement depuis les sources.

</div>

</details>

<details>
<summary><strong>Italiano</strong></summary>

<div>

**Strumento per il confronto visivo e binario di file, codice sorgente, dump di memoria, immagini ROM e directory su Windows.**

- **Diff di codice visivo e riga per riga**: Scorrimento sincronizzato, evidenziazione della sintassi per oltre 50 linguaggi e rilevamento dei blocchi spostati.
- **Confronto binario di ROM ed EXE**: Analisi byte per byte di file binari e dump di memoria di qualsiasi dimensione con offset esadecimali e generatore di patch.
- **Confronto della struttura delle cartelle**: Scansione rapida delle directory per individuare file aggiunti, modificati ed eliminati.
- **Hashing in streaming**: Verifica rapida dell'integrita tramite algoritmi SHA-256, MD5 e CRC32.

Scarica Setup.exe o Portable.zip dalla sezione GitHub Releases oppure avvia python stormcomparing.py direttamente dai sorgenti.

</div>

</details>

<details>
<summary><strong>Português (Brasil)</strong></summary>

<div>

**Ferramenta para comparacao visual e binaria de arquivos, codigo-fonte, dumps de memoria, imagens ROM e diretorios no Windows.**

- **Diff visual e linha por linha**: Rolagem sincronizada, destaque de sintaxe para mais de 50 linguagens e deteccao de blocos movidos.
- **Comparacao binaria de ROM e EXE**: Analise byte a byte de arquivos binarios e dumps de memoria de qualquer tamanho com deslocamentos hex e gerador de patches.
- **Comparacao de estrutura de pastas**: Varredura rapida de diretorios para identificar arquivos adicionados, modificados e removidos.
- **Hashing em fluxo**: Verificacao rapida de integridade e correspondencia com SHA-256, MD5 e CRC32.

Baixe o Setup.exe ou o arquivo Portable.zip em GitHub Releases, ou execute python stormcomparing.py diretamente a partir do codigo-fonte.

</div>

</details>

<details>
<summary><strong>Tiếng Việt</strong></summary>

<div>

**Cong cu so sanh truc quan va nhi phan cho tep tin, ma nguon, memory dump, anh ROM va cau truc thu muc tren Windows.**

- **So sanh ma nguon truc quan tung dong**: Cuon dong bo, to mau cu phap cho hon 50 ngon ngu va phat hien cac khoi da di chuyen.
- **So sanh nhi phan ROM va EXE**: Doi chieu tung byte cho tep nhi phan va memory dump moi kich thuoc kem dia chi hex va trinh tao ban va.
- **So sanh cau truc thu muc**: Quet nhanh thu muc de phat hien cac tep duoc them moi, chinh sua hoac da xoa.
- **Bam du lieu dang luong**: Kiem tra tinh toan ven va doi chieu tep nhanh chong qua SHA-256, MD5 va CRC32.

Tai Setup.exe hoac goi di dong Portable.zip tu GitHub Releases, hoac chay truc tiep python stormcomparing.py tu ma nguon.

</div>

</details>

<details>
<summary><strong>Беларуская</strong></summary>

<div>

**Інструмент для візуальнага і бінарнага параўнання файлаў, зыходнага кода, дампаў памяці, вобразаў ROM і каталогаў у Windows.**

- **Падрадковае і візуальнае параўнанне кода**: сінхронная пракрутка, падсветка сінтаксісу для больш чым 50 моў і выяўленне перамешчаных блокаў.
- **Бінарнае параўнанне ROM і EXE**: пабайтавы аналіз файлаў і дампаў памяці любога памеру з паказам hex-зрухаў і генератарам патчаў.
- **Параўнанне структуры каталогаў**: хуткае сканаванне дырэкторый з вылучэннем дададзеных, змененых і выдаленых файлаў.
- **Патокавае хэшаванне**: праверка цэласнасці і хуткае супастаўленне даных па алгарытмах SHA-256, MD5 і CRC32.

Спампуйце ўсталёўшчык Setup.exe або партатыўны архіў Portable.zip з раздзела Releases на GitHub, альбо запусціце python stormcomparing.py з зыходнага кода.

</div>

</details>

<details>
<summary><strong>Русский</strong></summary>

<div>

**Инструмент для визуального и бинарного сравнения файлов, исходного кода, дампов памяти, образов ROM и каталогов под Windows.**

- **Построчный и визуальный дифф кода**: синхронная прокрутка, подсветка синтаксиса для 50+ языков и определение перемещенных блоков.
- **Бинарное сравнение ROM и EXE**: побайтовый анализ файлов и дампов памяти любого объема с hex-смещениями и генератором патчей.
- **Сравнение структуры каталогов**: быстрое сканирование папок с выделением добавленных, измененных и удаленных файлов.
- **Потоковое хеширование**: быстрая проверка совпадения и целостности данных по алгоритмам SHA-256, MD5 и CRC32.

Скачайте установщик Setup.exe или архив Portable.zip из раздела GitHub Releases, либо запустите python stormcomparing.py из исходного кода.

</div>

</details>

<details>
<summary><strong>Українська</strong></summary>

<div>

**Інструмент для візуального та бінарного порівняння файлів, вихідного коду, дампів пам'яті, образів ROM і каталогів у Windows.**

- **Порядкове та візуальне порівняння коду**: синхронне прокручування, підсвічування синтаксису для 50+ мов і виявлення переміщених блоків.
- **Бінарне порівняння ROM і EXE**: побайтовий аналіз файлів і дампів пам'яті будь-якого обсягу з hex-зміщеннями та генератором патчів.
- **Порівняння структури каталогів**: швидке сканування тек із виділенням доданих, змінених і видалених файлів.
- **Потокове хешування**: швидка перевірка цілісності та збігу даних за алгоритмами SHA-256, MD5 і CRC32.

Завантажте інсталятор Setup.exe або портативний архів Portable.zip із розділу GitHub Releases, або запустіть python stormcomparing.py із вихідного коду.

</div>

</details>

<details>
<summary><strong>اردو</strong></summary>

<div dir="rtl">

**Windows پر فائلوں، سورس کوڈ، میموری ڈمپس، ROM امیجز اور ڈائریکٹریز کے بصری اور بائنری موازنے کا ٹول۔**

- **لائن بہ لائن اور بصری کوڈ موازنہ**: ہم آہنگ اسکرولنگ، 50 سے زائد زبانوں کے لیے سنٹیکس ہائی لائٹنگ اور منتقل شدہ بلاکس کی شناخت۔
- **ROM اور EXE کا بائنری موازنہ**: کسی بھی حجم کی بائنری فائلوں اور میموری ڈمپس کا بائٹ بہ بائٹ تجزیہ، ہیکس آفسیٹس اور پیچ جنریٹر کے ساتھ۔
- **ڈائریکٹری ڈھانچے کا موازنہ**: شامل کردہ، تبدیل شدہ اور حذف شدہ فائلوں کی نشاندہی کے لیے تیز فولڈر اسکیننگ۔
- **اسٹریمنگ ہیش تصدیق**: ڈیٹا کی سالمیت اور مطابقت جانچنے کے لیے SHA-256، MD5 اور CRC32 کی سہولت۔

GitHub Releases سے Setup.exe یا Portable.zip ڈاؤن لوڈ کریں، یا سورس کوڈ سے براہ راست python stormcomparing.py چلائیں۔

</div>

</details>

<details>
<summary><strong>العربية</strong></summary>

<div dir="rtl">

**أداة للمقارنة المرئية والثنائية للملفات والشفرة البرمجية وتفريغات الذاكرة وصور ROM والمجلدات على نظام Windows.**

- **مقارنة الكود النصي سطرا بسطر**: تمرير متزامن وإبراز الصياغة لأكثر من 50 لغة برمجة واكتشاف الكتل المنقولة.
- **مقارنة ثنائية لملفات ROM و EXE**: تحليل بايت تلو الآخر لأي حجم ملف مع عرض إزاحات Hex ومولد التصحيحات.
- **مقارنة بنية المجلدات**: فحص سريع للمجلدات لتحديد الملفات المضافة والمعدلة والمحذوفة.
- **التجزئة المتدفقة للبيانات**: التحقق من التطابق والسلامة عبر خوارزميات SHA-256 و MD5 و CRC32.

قم بتنزيل المثبت Setup.exe أو الأرشيف المحمول Portable.zip من قسم Releases على GitHub، أو شغل python stormcomparing.py مباشرة من المصدر.

</div>

</details>

<details>
<summary><strong>हिन्दी</strong></summary>

<div>

**Windows पर फाइलों, सोर्स कोड, मेमोरी डंप, ROM इमेज और डायरेक्टरी की विजुअल और बाइनरी तुलना के लिए एक शक्तिशाली टूल।**

- **लाइन-दर-लाइन और विजुअल कोड डिफ**: सिंक्रनाइज्ड स्क्रॉलिंग, 50 से अधिक भाषाओं के लिए सिंटैक्स हाइलाइटिंग और मूव किए गए ब्लॉक की पहचान।
- **ROM और EXE बाइनरी तुलना**: किसी भी आकार की बाइनरी फाइलों और मेमोरी डंप की बाइट-दर-बाइट तुलना, हेक्स ऑफसेट और पैच जनरेटर के साथ।
- **डायरेक्टरी संरचना तुलना**: जोड़ी गई, बदली गई और हटाई गई फाइलों की पहचान के लिए तेज फोल्डर स्कैनिंग।
- **स्ट्रीミング हैश सत्यापन**: तेज अखंडता जांच और मिलान के लिए SHA-256, MD5 और CRC32 हैशिंग।

GitHub Releases से Setup.exe या Portable.zip डाउनलोड करें, या सोर्स कोड से सीधे python stormcomparing.py चलाएं।

</div>

</details>

<details>
<summary><strong>বাংলা</strong></summary>

<div>

**Windows-এ ফাইল, সোর্স কোড, মেমরি ডাম্প, ROM ইমেজ এবং ডিরেক্টরির ভিজ্যুয়াল ও বাইনারি তুলনার একটি কার্যকর টুল।**

- **লাইন-বাই-লাইন ও ভিজ্যুয়াল কোড ডিফ**: সিঙ্ক্রোনাস স্ক্রলিং, ৫০টির বেশি ভাষার সিনট্যাক্স হাইলাইটিং এবং স্থানান্তরিত ব্লক শনাক্তকরণ।
- **ROM ও EXE বাইনারি তুলনা**: যেকোনো আকারের বাইনারি ফাইল ও মেমরি ডাম্পের বাইট-বাই-বাইট বিশ্লেষণ, হেক্স অফসেট প্রদর্শন এবং প্যাচ জেনারেটর।
- **ডিরেক্টরি কাঠামো তুলনা**: দ্রুত ফোল্ডার স্ক্যান করে নতুন যোগ করা, পরিবর্তিত ও মুছে ফেলা ফাইল চিহ্নিত করা।
- **স্ট্রিমিং হ্যাশ যাচাই**: দ্রুত ও নির্ভুল ফাইল মিল পরীক্ষার জন্য SHA-256, MD5 এবং CRC32 হ্যাশিং।

GitHub Releases থেকে Setup.exe ইনস্টলার বা Portable.zip ডাউনলোড করুন, অথবা সোর্স কোড থেকে python stormcomparing.py চালান।

</div>

</details>

<details>
<summary><strong>日本語</strong></summary>

<div>

**Windows向けのファイル、ソースコード、メモリダンプ、ROMイメージ、ディレクトリの視覚的およびバイナリ比較ツール。**

- **行単位およびビジュアルコード差分**: 同期スクロール、50以上の言語のシンタックスハイライト、移動されたブロックの検出に対応。
- **ROMとEXEのバイナリ比較**: あらゆるサイズのバイナリファイルやメモリダンプをバイト単位で比較し、Hexオフセット表示とパッチ生成を提供。
- **ディレクトリ構造の比較**: フォルダを高速スキャンし、追加・変更・削除されたファイルを明確に検出。
- **ストリーミングハッシュ検証**: SHA-256、MD5、CRC32による高速な整合性チェックと照合を実現。

GitHub ReleasesからSetup.exeまたはPortable.zipをダウンロードするか、ソースコードから直接python stormcomparing.pyを実行してください。

</div>

</details>

<details>
<summary><strong>简体中文</strong></summary>

<div>

**一款面向Windows的文件、源代码、内存转储、ROM镜像及目录结构可视化与二进制对比工具。**

- **逐行与可视化代码对比**: 支持同步滚动、50多种编程语言语法高亮以及已移动代码块识别。
- **ROM与EXE二进制对比**: 对任意大小的二进制文件和内存转储进行逐字节比对，支持十六进制偏移显示和补丁生成。
- **目录结构对比**: 快速扫描文件夹，直观识别新增、修改和删除的文件。
- **流式哈希校验**: 通过SHA-256、MD5和CRC32算法快速验证文件一致性与完整性。

从GitHub Releases下载Setup.exe安装程序或Portable.zip便携包，或直接从源码运行python stormcomparing.py。

</div>

</details>
