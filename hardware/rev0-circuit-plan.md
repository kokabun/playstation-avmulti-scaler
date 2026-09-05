# Rev.0 回路接続案・必要部材

更新: [9K限定の端子設計・KiCad接続初稿](nano9k-design.md)を参照。元のブロック案を具体化しています。

[English](rev0-circuit-plan.en.md)

2026-09-05。これは回路図化前の接続仕様案。製造用KiCad回路図、ERC済みnetlist、確定BOMではない。
[I/O成立性の課題](../docs/fpga-preflight.md)を解決するまでmodule接続を固定しない。

## 機能回路図

```mermaid
flowchart LR
 AV[AV MULTI] --> IN[保護・終端・AC結合]
 IN --> ADC[TVP7002PZP]
 AV --> SYNC[同期抽出・入力選択 TODO]
 SYNC --> ADC
 ADC -->|RGB・DATACLK・HS/VS/FID| FPGA[Tang Nano 9K 接続方式TODO]
 FPGA -->|I2C| ADC
 FPGA --> DAC[RGB565 抵抗DAC 値TODO]
 DAC --> VGA[HD-15 female]
 FPGA --> HS[同期出力buffer 要否TODO]
 HS --> VGA
 PWR[外部電源・保護 TODO] --> REG[3.3V / 1.9V 系統]
 REG --> ADC
 PWR --> MOD[Module給電・USB逆流対策 TODO]
 MOD --> FPGA
```

## sheet別の接続条件

| sheet | 接続 | 部材・未解決項目 |
|---|---|---|
| 入力 | RGB各線→保護→終端/結合→ADC各channel | 終端位置、ESD容量、結合値、AV MULTI向き・pin機能TODO |
| Sync | CVBS/luma候補→同期経路→ADC | composite videoをlogic HSへ直結しない。SOG経路かseparatorかを比較 |
| ADC電源 | A33VDD・IOVDDは3.3V系、AVDD・PLL_AVDD・DVDDは1.9V系 | regulator型番、filter、pinごとのdecouplingとPowerPAD実装TODO |
| ADC制御 | SCL/SDA→FPGA、pull-up先は適合I/O電源 | open-drain、電源OFF時の逆流、address選択、起動状態TODO |
| ADC映像 | digital RGB→FPGA、DATACLK→clock対応端子 | 8bit出力時の有効bit位置、出力edge、遅延、直列終端TODO |
| VGA | DAC→R/G/B、同期driver→HS/VS、return→GND | HD-15の接点向きとpin表、DDC/+5Vの扱い、ESD TODO |
| 電源入口 | 保護→各regulator、module電源とUSBの関係 | 二重給電禁止の回路方針、電流制限、逆接・逆流保護TODO |

根拠: [TI TVP7002 SLES206C Rev.C](https://www.ti.com/lit/ds/symlink/tvp7002.pdf)、端子表pp.3–5、推奨条件p.6、消費電流p.7、timing p.9。
電流表はtypical値で、regulatorの最大電流保証に代用しない。
IOVDDを1.9V系と混同しない。
[TI配置配線ガイド](https://www.ti.com/lit/an/slea084/slea084.pdf)は次回精読対象。
[OSSC](https://github.com/marqs85/ossc)と[PCB資料](https://github.com/marqs85/ossc_pcb)は比較対象であり、本接続図やRTLへ転載していない。
[謝辞・ライセンス方針](../docs/acknowledgements.md)を適用する。

## 必要部材と購入状態

ユーザーより秋葉原で予定した部材は購入済みとの報告あり。
個別の数量・代替型番・module revisionは未照合。次表の型番は設計候補であり、すべてを現物確認済みとは扱わない。

| 部材 | 数量目安 | 状態・選定条件 |
|---|---:|---|
| Tang Nano 9K・socket・配線材・TP・試作用受動部品 | 購入リスト参照 | 店舗購入報告あり、個別照合TODO |
| CviLux CD0515S21G0-C | 1 | 第一候補、現物型番・機構照合TODO |
| HARTING 09561525612 | 代替 | Mouser候補維持、CviLuxとfootprint共用禁止 |
| TVP7002PZP | 1 + 任意予備1 | 入手状況TODO |
| Retro Access kit / spare plug | 1 / 任意 | 入手状況TODO |
| 3.3V/1.9V regulator・filter・bulk capacitor | TODO | 電流/熱/電源入口確定後に選定 |
| RGB終端・AC結合・保護 | 3channel分 | 値・定格・型番TODO |
| I2C pull-up | 2 | 値TODO |
| DAC抵抗 | 16を基本候補 | 計算・drive能力・負荷確認後に選定 |
| Sync separator/buffer | 要否TODO | 同期方式確定後に選定 |
| ADC用発振器 | 要否TODO | moduleの27MHzとADCのclock役割を区別。27MHz品を先買いしない |
| 追加I/O対応部材 | TODO | FPGA接続方式の選択後 |

購入リンクは[購入リスト](../docs/akihabara-shopping.md)および[README](../README.md)に集約。

## 回路図からPCBへの移行

次のレビュー順序: I/O方式決定→全pin表→電源/analog/同期の値計算→KiCad回路図→ERCと回路レビュー→footprint照合→PCB配置配線→DRC。
機械寸法や部品配置の検討は先行可能だが、未確定回路の配線を確定版として製造しない。
