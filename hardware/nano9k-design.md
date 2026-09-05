# Tang Nano 9K 接続設計・回路図初稿

[English](nano9k-design.en.md)

2026-09-05 / branch `design/fpga-rev0`。改造を含む案の検討についてユーザー了承済み。
**条件付き接続案**。現物改造、電源投入、PCB製造の指示ではない。

## 回路図と端子表

- [KiCad接続回路図](kicad/nano9k-interface.kicad_sch): module socket、40pin/8pin FPC、LED端子取り出し。製造用全体回路ではない。
- [端子表CSV](nano9k-pinmap.csv): module側のconnector名/contact番号を使用。FPGAパッケージ番号とは別。
- 図面のJ1/J2はmodule J5/J6、J3はmodule J4、J4はmodule P2、J5はLED tapに対応。
- FPCケーブルの表裏、接点番号の反転とMain PCB側footprintは現物確認TODO。
- 回路図上の同じnet名は共有端子であり、独立信号に重複計上しない。
- [生成スクリプト](../scripts/generate_nano9k_interface.py)は独自作成。生成物もレビュー対象として管理。

## 独立GPIOの集計

| 接続口 | 新規GPIO | 注記 |
|---|---:|---|
| module J5 | 24 | 全て3.3V系 |
| module J6 | 21 | 3.3V系13本、1.8V系8本。残りは電源/GND |
| module J4 RGB FPC | 1 | contact40 → FPGA50。他のGPIOはheaderと共有 |
| module P2 SPI FPC | 1 | contact3 → FPGA47。reset用RCの変更が必要 |
| LED用パッド | 1 | FPGA10、1.8V系、追加細線 |
| 合計 | 48 | 3.3V系39本、1.8V系9本、余剰なし |

ヘッダ45本＋FPC2本だけでは47本。RGB FPCはRGB888端子名を持つが低位bitがGND固定されており、24独立GPIOではない。
この案はFIDを残し、24bit入力と16bit出力を削らない。

## 配分

| 機能 | 本数 | 接続方針 |
|---|---:|---|
| ADC R/G/B 各[9:2] | 24 | 3.3V GPIO、物理番号はCSV |
| ADC DATACLK | 1 | FPGA35 / J5 contact14 / GCLKT_4候補 |
| ADC HS / VS / FID | 3 | FPGA34 / 33 / 40 |
| I²C SCL / SDA | 2 | FPGA48 / 49、open-drain、3.3V pull-up |
| DAC D[7:0] | 8 | FPGA79..86、1.8V→3.3V変換 |
| DAC D[15:8] | 8 | FPGA68..75、3.3V、HDMI共有 |
| VGA HS | 1 | FPGA10、1.8V→3.3V変換 |
| VGA VS | 1 | FPGA47、P2 contact3、RC除去後 |

ADC [9:2]は10bitデータの上位8bitを取り込む案。RGB888へ割り当てる際は[9]→[7]、[2]→[0]。
ADC出力formatと速度範囲はI²C設定と合わせて検証し、8bit mode時のbit位置を推測しない。
DACの論理packはD[15:11]=R[7:3]、D[10:5]=G[7:2]、D[4:0]=B[7:3]。
CST/SDCは未作成。clock routing、setup/hold、同時切替電流を合成・配線で検証するまで物理割当を確定しない。

## 回路条件・基板変更

1. SPI LCD用P2 contact3にはR9=0Ωを経由したFPGA47と、reset用C8=100nF/R8=10kΩが接続される。
   VSYNCに使うにはC8の負荷を除去する案。R9のFPGA側へ直接取り出すならR9を外してRCから隔離する別案もある。どちらか一方を現物で確認。
2. FPGA10はLED1に接続され、1.8V bank。LEDの負荷除去・取り出し位置を現物で確認。3.3Vへ直結しない。
3. TF_CARD用FPGA36..39をADC入力に流用するためカード未挿入。
   信号線に接続されたLED負荷とclock経路の直列部品・pull-upを調査し、ADC出力電流/edgeを妨げる負荷を除去する設計。
4. HDMI共有FPGA68..75はDAC論理出力に流用。HDMIは接続しない。
   公式回路図p.5の49.9ΩはAC結合コンデンサのコネクタ側にあり、FPGAに対する直接のDC pull-upではない。
   FPGA側からHDMI経路を隔離するならseries capacitorの取り外し候補を検討。抵抗の一律取り外しを指示しない。
5. 1.8V→3.3V変換は8bit DAC + 1bit HSの計9channel。
   SN74AXC8T245を8bit分の候補とし、残り1bitは別translator候補TODO。
   TSSOP等のMPN、遅延/skew、出力負荷、OE/DIR、電源順序は未確定。
6. moduleには1.8V給電専用headerがない。translator VCCA用の1.8V源（外部regulatorまたは検証済みrail取り出し）を別途設計。
   FPGA信号端子を電源源として使用しない。追加regulatorをmodule内部railへ勝手に並列接続しない。
7. FPGA GPIOに余裕がないのでADC RESETB/PWDNとtranslator OEの安全起動は外部回路で担う必要がある。
   supervisor、手動enable、I²C expander等を比較する。未設定時・clock喪失時の黒出力を含めて未確定。
8. translator経由bitと直接駆動bitの遅延・出力抵抗差を評価する。
   抵抗DACを確定する前に共通3.3V buffer段の要否を判断する。

## ADC端子接続表（次sheet入力資料）

TI SLES206C Rev.C pp.3–5を根拠とする。全電源・未使用端子処理は次sheetで網羅する。

| net群 | TVP7002物理pin |
|---|---|
| R9..R2 | 55,56,57,58,59,61,62,63 |
| G9..G2 | 43,44,45,46,47,48,49,50 |
| B9..B2 | 29,30,31,32,33,34,35,36 |
| DATACLK / HS / VS / FID | 28 / 24 / 23 / 22 |
| SCL / SDA | 74 / 75 |
| RESETB / PWDN | 71 / 70、外部起動回路TODO |
| RGB入力候補 RIN_1 / GIN_1 / BIN_1 | 11 / 2 / 18 |

## 部材追加・未完了

追加候補: 40pin 0.5mm FPC＋ケーブル、8pin 0.5mm FPC＋ケーブル、細線取り出し用connector、
9channel分の方向固定translator、translator用1.8V電源、起動制御回路、出力buffer候補。
既存のCviLux HD-15候補とHARTING代替を維持。新部材は発注確定ではない。

KiCadはmodule connector sheetのみ完成した初稿。ADC電源/入力、translator、DAC、HD-15、起動回路は未作図。
ERCのisolated-pin-labelは対向回路未作成を示し、抑制して完成扱いにしない。
独自symbolはpin contactだけのpassiveモデルなので、ERC通過だけで電圧安全性を証明できない。

## 根拠と権利

- [Sipeed 9K公式回路図](https://dl.sipeed.com/fileList/TANG/Nano%209K/2_Schematic/Tang_Nano_9k_3672_Schematic.pdf)、PDF p.2 module/header/LCD/LED、p.5 HDMI。
  ファイル名3672と内部revision表記は現物revisionに照合する。
- [TI TVP7002 SLES206C Rev.C](https://www.ti.com/lit/ds/symlink/tvp7002.pdf)、pp.3–5。
- [TI SN74AXC8T245](https://www.ti.com/product/SN74AXC8T245)、1.8V→3.3V変換候補、OE/DIRはVCCA基準。
- 本図は接続互換性の事実から独自作図。メーカー回路図・写真・libraryは転載していない。
  [既存の謝辞とライセンス方針](../docs/acknowledgements.md)に従い、全体ライセンスは未確定。
