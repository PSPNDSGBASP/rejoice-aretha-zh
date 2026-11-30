《Rejoice - 亞蕾莎王國的彼方》(Rejoice - Aretha Oukoku no Kanata)
Windows x64 移植版（繁體中文 / 简体中文）— 免 ROM 版

=====================================================================
1. 呢個係咩
=====================================================================
呢個係 1996 年 Treasure / Japan Art Media 嘅 SNES 動作 RPG
《Rejoice - 亞蕾莎王國的彼方》嘅 Windows x64 原生移植版，
內置繁體中文同簡體中文兩個漢化版本（同一個 EXE 支援兩個 ROM）。

移植基於 snesrecomp 靜態重編譯框架；漢化本身係 ROM 層面嘅 IPS 補丁
（補丁內含 65c816 動態字型引擎，所以譯文係真係由 ROM 自己畫出嚟，
唔係外面配一層圖片）。

⚠️ 本包【唔包含任何 ROM 檔案】。你必須自己準備一份合法擁有嘅
日文原版 ROM，再自行打補丁。

=====================================================================
2. 內容物
=====================================================================
RejoiceSNESRecomp.exe      主程式（Windows x64，無需安裝）
assets/                    啟動器圖像 / 字型資產
config.ini                 畫面 / 聲音 / 快捷鍵設定
keybinds.ini               手掣按鍵設定
mods/                      Mod 載入器目錄（暫時冇嘢）
roms/                      【故意留空】放打好補丁嘅 ROM
patches/                   漢化 IPS 補丁 + 打補丁工具（唔使第三方軟件）
  Rejoice_TC_v2.0.ips        繁體中文補丁（原始版 / absolute offset）
  Rejoice_SC_v2.0.ips        簡體中文補丁（原始版 / absolute offset）
  Rejoice_TC_v2.0_std.ips    繁體中文補丁（標準版 / relative offset，可直接用
                             Floating IPS、Lunar IPS 等免費 patch 工具）
  Rejoice_SC_v2.0_std.ips    簡體中文補丁（標準版 / relative offset，同上）
  Rejoice_TC_v2.0.tbl        繁體中文字碼表（參考用）
  Rejoice_SC_v2.0.tbl        簡體中文字碼表（參考用）
  ips_tool.py                打補丁工具（支援本遊戲嘅 3-byte offset IPS）
  打補丁.bat                 一鍵打補丁（Windows，需要 Python 3）
  IPS格式說明.txt            ⚠️ 必讀：呢個 IPS 唔係標準格式
screenshots/               繁 / 簡 對照截圖
開始遊戲.bat                開始遊戲
README_ZH.txt               本文件

=====================================================================
3. 開始玩（三步）
=====================================================================
第一步：準備乾淨日文原版 ROM
  檔名建議：Rejoice - Aretha Oukoku no Kanata (Japan).sfc
  一定要係【無檔頭 headerless LoROM】嘅版本，先校驗得過：
    大小      2,097,152 bytes (2.00 MB)
    對映      LoROM（無 512 bytes 拷貝檔頭）
    CRC32     c2413bdd
    MD5       448dc6e365739c8166166609782d54ba
    SHA1      50350bef7244c9d668dc1083f0e90aff549b3200
    SHA256    390a111083f68af24c83963987dbf4ee4d0d23553023d9c14694af2808ef4567
    SNES 校驗碼  0x5CC2（complement 0xA33D）
  如果你手上係 .smc 有檔頭版本或者唔同 dump，CRC32 會對唔上，
  補丁就會打歪 —— 請先搵返無檔頭 LoROM 版本。

第二步：打補丁
  方法 A（推薦，唔使裝任何 patch 工具）：
    將原版 ROM 同 patches\ 入面嘅 .ips 放埋一齊，
    雙擊 patches\打補丁.bat，跟畫面指示入面即可。
    （需要 Windows 裝咗 Python 3；冇 Python 就用方法 B）
  方法 B（command line）：
    python patches\ips_tool.py apply "原版.sfc" patches\Rejoice_TC_v2.0.ips 出爐.sfc
    python patches\ips_tool.py apply "原版.sfc" patches\Rejoice_SC_v2.0.ips 出爐.sfc
  方法 C（用 ROM Patcher JS / Flips / Lunar IPS 等免費 patch 工具）：
    直接用 patches\Rejoice_TC_v2.0.ips / Rejoice_SC_v2.0.ips 就行，
    唔使轉格式 —— 呢啲工具全部用 absolute offset，同我哋嘅補丁一致。
    （patches\入面另外嗰兩個 *_delta.ips 係 delta 版，只有極少數特殊工具
      先食到，一般用家唔使理，詳見 patches\IPS格式說明.txt）

  ⚠️ 補丁會將 ROM 由 2 MB 擴容到 4 MB（新增嘅 2 MB 係漢化用嘅
  動態字型引擎同字模），並修正 SNES 校驗碼。
  （附帶嘅 *_delta.ips 打出嚟嘅 ROM 一樣，但主流工具唔食得，唔好揀錯。）

第三步：放 ROM 落 roms\ 然後開始遊戲
  將打好補丁嘅 ROM 改名、放入 roms\ 資料夾：
    roms\rejoice_tc.sfc     繁體中文
    roms\rejoice_sc.sfc     简体中文
  然後雙擊 開始遊戲.bat。
  第一次會彈一個語言選擇器（繁體 / 簡體），
  選完之後會記住（lang.cfg），下次就直接入遊戲。

=====================================================================
4. 補丁後 ROM 校驗資料（用嚟對照）
=====================================================================
繁體中文（rejoice_tc.sfc）
  大小      4,194,304 bytes (4.00 MB)
  CRC32     8a35a80a
  MD5       a9770ff583c24b1051ccaf18925b9b2a
  SHA1      28e395fb05d2811639ca3faf2341622dc021c05b
  SHA256    00d6eb22da6ae7cb4ed8199f7c1ccfc1189f97d76a042499b1e2a016a94fdc8b
  SNES 校驗碼  0x10F3（complement 0xEF0C）

簡體中文（rejoice_sc.sfc）
  大小      4,194,304 bytes (4.00 MB)
  CRC32     7ad0d679
  MD5       f0ad52ec4296718f72dcd7b46e4e9092
  SHA1      fe12246290cdb00048511bd8a47acceee6ac1b68
  SHA256    c1c4fe7964e42ba9e868b1e8667441714b0169f3fe4a33947dcf9cf0b00c61da
  SNES 校驗碼  0x99E5（complement 0x663A）

（主程式會自動校驗 ROM 係咪呢兩個版本其中之一，唔啱會拒絕啟動。）

=====================================================================
5. 玩法 / 快捷鍵
=====================================================================
《Rejoice》係橫版動作 RPG（1 player）。
標題畫面揀 "OPENING START" 由頭開始， "LOAD START" 讀進度。

手掣（預設，可喺 keybinds.ini 改）：
  方向鍵 = 方向
  X = A掣      Z = B掣      S = X掣      A = Y掣
  C = L掣      V = R掣      Enter = START   Right Shift = SELECT

系統快捷鍵（config.ini）：
  Alt+Enter    全螢幕
  Ctrl+R       重設（Reset）
  Shift+P / P  暫停
  Tab          快轉（Turbo）
  Ctrl+Up/Down 視窗大 / 小
  Keypad +/-   音量
  F11 / F12    存檔 / 讀檔（遊戲內）選單
  F1..F10      讀檔    Shift+F1..F10  存檔

=====================================================================
6. 已知限制 / 注意事項
=====================================================================
· 標題畫面（遊戲 LOGO、OPENING START / LOAD START 選單）同版權
  文字仍然保留原版日文 / 英文 —— 呢個係補丁作者刻意還原嘅（補丁
  README 講明命名畫面 03:$A948 已還原原版程式碼）。劇情對白、
  角色名、地點名、系統選單等則已經係中文。
· 本移植目前係 LLE-first 模式：畫面邏輯同音效由 ROM 自己執行，
  唔係每一段 65816 程式碼都重編譯成原生碼，所以效能同原生模擬器
  接近而唔會快好多。實測約 60 fps。
· 呢個 EXE 只支援單機，冇 netplay。
· 首次啟動如果搵唔到 ROM，會彈 ROM 選擇器；跟住用
  "roms\rejoice_tc.sfc" / "roms\rejoice_sc.sfc" 就得。

=====================================================================
7. 驗證記錄
=====================================================================
· 補丁往返測試：由乾淨原版 ROM 重新打 TC / SC 補丁，產出嘅 ROM
  同本移植驗收時用嘅 ROM byte-identical（SHA256 完全一致）。
· 執行驗證：Linux 版同 Windows x64 版（wine）用同一份輸入腳本跑，
  逐格 framebuffer 逐像素比對結果完全一致。
· 漢化驗證：兩種語言都截到對白框，框內係 16×16 白色彩色中文字；
  TC 同 SC 嘅 frame 逐像素比對喺對白區域有差異（例如
  「讓/让」「費/费」「爾/尔」「這/这」），證明動態字型引擎係
  ROM 自己執行，唔係外面貼圖。

=====================================================================
8. 免責聲明
=====================================================================
《Rejoice - 亞蕾莎王國的彼方》版權屬 Treasure / Japan Art Media 所有。
本包只包含移植程式、漢化補丁同工具，【不含任何 ROM 內容】。
你需要自己合法擁有原版 ROM。
