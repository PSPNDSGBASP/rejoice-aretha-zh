# Rejoice - 亞蕾莎王國的彼方 — 中文漢化補丁 + Windows 移植版

《Rejoice - Aretha Oukoku no Kanata》（SNES, 1996, Treasure / Japan Art Media）
繁體中文 + 简体中文 **IPS 補丁**，同一個 **Windows x64 移植版 EXE**（唔包 ROM）。

| 版本 | 補丁 | 輸出 ROM CRC32 | 輸出 ROM SHA256 |
|---|---|---|---|
| 繁體中文 | `patches/Rejoice_TC_v2.0.ips` | `8a35a80a` | `00d6eb22da6ae7cb4ed8199f7c1ccfc1189f97d76a042499b1e2a016a94fdc8b` |
| 简体中文 | `patches/Rejoice_SC_v2.0.ips` | `7ad0d679` | `c1c4fe7964e42ba9e868b1e8667441714b0169f3fe4a33947dcf9cf0b00c61da` |

### 漢化效果

**6 場景繁簡對照**（同一個 frame index，上繁下簡）：

![繁簡對照](docs/screenshots/繁簡中文對照_對白6場景.png)

| 繁體中文 | 简体中文 |
|---|---|
| ![繁體](docs/screenshots/繁體中文_對白放大.png) | ![简体](docs/screenshots/简体中文_對白放大.png) |
| ![繁體2](docs/screenshots/繁體中文_對白放大2.png) | ![简体2](docs/screenshots/简体中文_對白放大2.png) |

繁簡差異例子：讓/让、說/说、無關緊要/无关紧要、妳/你、王國/王国、擺布/摆布。

---

## 1. 必需嘅原版 ROM（Base ROM）

兩個補丁**只適用於**下面呢一個乾淨日文原版 dump。版本唔對就打唔落。

| 欄位 | 值 |
|---|---|
| 檔案大小 | **2,097,152 bytes**（2.00 MB，16 Mbit） |
| 對映 | **LoROM**、**無 512-byte 拷貝檔頭**（headerless） |
| CRC32 | **`c2413bdd`** |
| MD5 | `448dc6e365739c8166166609782d54ba` |
| SHA1 | `50350bef7244c9d668dc1083f0e90aff549b3200` |
| SHA256 | `390a111083f68af24c83963987dbf4ee4d0d23553023d9c14694af2808ef4567` |
| SNES 校驗碼 | `0x5CC2`（complement `0xA33D`） |

⚠️ 如果你手上嘅 dump 係 `.smc` 有檔頭版本（1,572,864 + 512 = 1,573,376 bytes）或者
CRC32 對唔上，補丁會打歪 —— 請先搵返無檔頭 LoROM 版本。

## 2. ⚠️ 補丁有兩個版本（offset 格式唔同）

| 檔案 | offset 格式 | 適合邊個工具 |
|---|---|---|
| `Rejoice_TC_v2.0.ips` / `Rejoice_SC_v2.0.ips` | **absolute**（絕對位置） | 本 repo 嘅 `ips_tool.py` |
| `Rejoice_TC_v2.0_std.ips` / `Rejoice_SC_v2.0_std.ips` | **relative**（相對位移，標準 IPS） | **Floating IPS / Lunar IPS / 網上免費 patch 工具** |

標準 IPS 每條記錄嘅 offset 係「相對上一次記錄嘅位移 delta」，而原始嗰兩個 `.ips`
用嘅係「絕對位置」。所以用標準 patcher 打原始版 → 位移累積錯亂，ROM 會打壞
（變成 3,937,041 bytes，CRC32 / SHA256 都對唔上）。

✅ **想用免費 patch 網站 / GUI 工具 → 揀 `_std.ips` 嗰兩個檔案。**
兩種格式打出嚟嘅 ROM **byte-identical**。

記錄格式（兩者相同）：

- 3-byte big-endian offset
- 2-byte length + payload（length == 0 → RLE：2-byte count + 1-byte value）
- 頭 5 bytes `PATCH`、尾 3 bytes `EOF`

`patches/ips_tool.py`（無任何 dependency）會**自動判斷** offset 類型，兩種都支援。

詳見 `patches/IPS格式說明.txt`。

## 3. 打補丁

```bash
# 繁體
python patches/ips_tool.py apply "Rejoice - Aretha Oukoku no Kanata (Japan).sfc" \
    patches/Rejoice_TC_v2.0.ips rejoice_tc.sfc
# 簡體
python patches/ips_tool.py apply "Rejoice - Aretha Oukoku no Kanata (Japan).sfc" \
    patches/Rejoice_SC_v2.0.ips rejoice_sc.sfc
```

打完之後 ROM 會由 2 MB **擴容到 4 MB**（新增嘅 2 MB 係漢化用嘅動態字型引擎同字模），
SNES 校驗碼亦會一齊修正。

| | 繁體 TC | 簡體 SC |
|---|---|---|
| 大小 | 4,194,304 | 4,194,304 |
| CRC32 | `8a35a80a` | `7ad0d679` |
| MD5 | `a9770ff583c24b1051ccaf18925b9b2a` | `f0ad52ec4296718f72dcd7b46e4e9092` |
| SHA1 | `28e395fb05d2811639ca3faf2341622dc021c05b` | `fe12246290cdb00048511bd8a47acceee6ac1b68` |
| SHA256 | `00d6eb22da6ae7cb4ed8199f7c1ccfc1189f97d76a042499b1e2a016a94fdc8b` | `c1c4fe7964e42ba9e868b1e8667441714b0169f3fe4a33947dcf9cf0b00c61da` |
| SNES 校驗碼 | `0x10F3` | `0x99E5` |

## 4. Windows x64 移植版

Release 有 `rejoice-zh-win64-2lang-norom.zip`（**唔包含任何 ROM**）。

流程：準備乾淨原版 ROM → 打補丁 → 改名 `rejoice_tc.sfc` / `rejoice_sc.sfc` → 放入 `roms\`
→ 雙擊 `開始遊戲.bat`。第一次會彈語言選擇器（繁 / 簡），之後記住喺 `lang.cfg`。

移植基於 [snesrecomp](https://github.com/RetroPortingToolKit/snesrecomp) 重編譯框架。
漢化係 ROM 層面嘅 IPS 補丁，補丁內含 65c816 動態字型引擎，所以**譯文係由 ROM 自己畫出嚟**，
唔係外面配一層圖片。

詳情（內容物、快捷鍵、已知限制）見 `docs/WIN64_README_ZH.txt`。

## 5. 驗證記錄

見 `docs/驗證記錄.md`。重點：

- 補丁 round-trip：由乾淨原版重打 TC / SC，產出 ROM 同驗收用嘅 ROM **byte-identical**
- Linux 版同 Windows x64 版（wine）同一份輸入腳本，framebuffer **逐像素一致**
- 漢化驗證：TC / SC 250 frames 中有 60 個 frame 逐像素有差異，差異位置全部落喺對白文字區
  （「讓/让」「費/费」「爾/尔」「這/这」），證明動態字型引擎由 ROM 自己執行

## 6. 已知限制

- 標題畫面（LOGO、OPENING START / LOAD START 選單）同版權文字仍保留原版日文 / 英文 ——
  呢個係補丁作者刻意還原原版程式碼，唔係翻譯漏咗
- 移植目前係 LLE-first：畫面邏輯同音效由 ROM 自己執行，效能同原生模擬器接近而唔會快好多
- 單機遊戲，**冇 netplay**

## 7. 內容

| 路徑 | 內容 |
|---|---|
| `patches/` | TC / SC 兩個 IPS 補丁（absolute）+ 兩個標準版（relative, `_std.ips`）、字碼表 `.tbl`、`ips_tool.py`、`IPS格式說明.txt` |
| `docs/` | Windows 版說明、驗證記錄、截圖 |
| `release/` | 免 ROM 版 Windows x64 zip（Release asset） |

## 8. 署名與授權

- 移植與發佈：**Ashley Yan**
- 漢化補丁：作者提供（v2.0）
- 授權：**CC BY-NC-SA 4.0**（署名 / 非商用 / 相同方式共享）

《Rejoice - Aretha Oukoku no Kanata》版權屬 Treasure / Japan Art Media 所有。
本 repo **不含任何 ROM 內容**；你需要自己合法擁有原版 ROM。
