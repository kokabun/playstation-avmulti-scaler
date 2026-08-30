# 秋葉原・Rev.0購入チェックリスト

[English translation](akihabara-shopping.en.md)

このリストは、回路確定前でも用途が変わりにくい部材と、誤発注を避けるため保留する部材を分けています。店舗在庫と価格は購入時に確認してください。

## 秋月電子で今日購入してよいもの

2026-08-30に商品ページを確認した候補です。在庫、価格、売場は来店時に再確認してください。

| 部材 | 秋月商品 | 目安数量 | 条件・用途 |
|---|---|---:|---|
| Tang Nano 9K | [117448: Tang Nano 9K](https://akizukidenshi.com/catalog/g/g117448/) | 1 | GW1NR-9搭載品。購入した基板リビジョンを記録する |
| Tang Nano用2.54mm socket | [110300: 分割ロングピンソケット（メス）1×40](https://akizukidenshi.com/catalog/g/g110300/) | 2 | それぞれ24極に切り、左右の独立した1×24列として使う試作候補。高さ8.5mm。実機との嵌合後にPCB footprintを確定 |
| AV MULTI補助配線 | [111640: 耐熱電子ワイヤー1m×10色 AWG28相当](https://akizukidenshi.com/catalog/g/g111640/) | 1 | 3/6/7番ピン、I²C、制御、低速信号向け。75Ω映像線の代用にはしない |
| 0.1µF MLCC | [114559: 0.1µF 100V X7R 1608M](https://akizukidenshi.com/catalog/g/g114559/) | 3パック（60個） | TVP7002デカップリング／RGB AC結合候補。最終数量は回路図で確定 |
| 22Ωシリーズ抵抗 | [130343: チップ抵抗1608M 22Ω](https://akizukidenshi.com/catalog/g/g130343/) | 1パック | TVP7002デジタル出力終端の評価候補。商品は±5%なので最終BOMで再判定 |
| 0Ωジャンパ抵抗 | [111619: 角形ジャンパーチップ抵抗1608M 0Ω](https://akizukidenshi.com/catalog/g/g111619/) | 1パック | 回路分離、測定、構成オプション用 |
| test point | [112217: TEST-34](https://akizukidenshi.com/catalog/g/g112217/) | 20～30 | Rev.0の電源、GND、I²C、clock、sync、RGB観測用 |

## 秋月で適合品を確認できていないもの

- **R/G/B/Sync用細径75Ω同軸線**: 秋月の細径シールド線には特性インピーダンス75Ωの記載を確認できないため代用しない。店頭で「75Ω、細径、柔軟、外径」を確認する
- **VGA用HD-15 female**: 秋月で、3列15ピンのHD-15／ミニD-sub female適合品を確認できなかった。標準D-sub 15ピン（2列）はVGAと非互換なので購入しない
- **1nF MLCC 1608M**: 秋月で確認できた[116111](https://akizukidenshi.com/catalog/g/g116111/)は0603M（0.6×0.3mm）で手実装には小さすぎるため推奨から外す
- **10µF MLCC、4.7kΩ／10kΩ pull-up、フェライトビーズ**: 回路条件確定後にMouserの一括BOMへ入れる

## マルツで確認するVGAコネクタ

Mouser候補は残し、秋葉原で購入できる可能性があるHD-15 femaleを併記します。

| 優先 | 商品 | 確認済み仕様 | 注意 |
|---|---|---|---|
| **Rev.0第一採用候補** | [CviLux CD0515S21G0-C: ミニD-SUB 15Pメス、基板取付、固定具付](https://www.marutsu.co.jp/GoodsDetail.jsp?q=CviLux%20CD0515S21G0-C&salesGoodsCode=3165811&shopNo=3) | 高密度3列15ピン、female、right-angle、through-hole、#4-40 UNC固定具 | マルツ秋葉原店の店頭在庫表示あり。来店時に再確認し、購入後に現物とdatasheetを照合してfootprintを確定する |
| 店頭の第2候補 | [GB DJ-VGA14.5: VGA用基板ソケット3列15ピン](https://www.marutsu.co.jp/pc/i/838015/) | ミニD-SUB female、3列15ピン、基板取付 | 在庫限り表示。固定ねじ規格とfootprint寸法をdatasheetで確認してから購入する |

Rev.0はCviLux品を第一候補とします。ただしPCB footprintは型番ごとに異なる可能性があるため、Mouser品との共通footprintを推測しません。購入した現物とdatasheetを照合し、採用品を1型番に固定してからKiCad footprintを作成します。

## Mouserで一括購入するもの

回路図、電源計算、I/O割り当て、footprintが確定した後に、メーカー型番を固定して一括発注します。

- [TVP7002PZP（Mouser 595-TVP7002PZP）](https://www.mouser.jp/ProductDetail/Texas-Instruments/TVP7002PZP?qs=0OHPnBYoB%2FlgaFLCNIkynQ%3D%3D): 2個予定（実装用1、予備1）。正規流通品を使用
- 1.9V／3.3V LDOと周辺部品
- clock oscillatorとPLL filter部品
- 1nF、10µFを含む最終MLCC一式
- 精度・電力・packageを確定した抵抗一式
- ferrite bead、ESD保護素子、必要なbuffer／logic
- VGA用HD-15 female候補（継続）: [HARTING 09561525612（Mouser 617-09-56-152-5612）](https://www.mouser.jp/ProductDetail/HARTING/09561525612?qs=qa49y27LPCGeAmTrXDjALA%3D%3D)。3列15ピン、female、right-angle、through-hole、4-40 UNC。マルツ候補とは別footprintとして扱い、採用品確定後にPCBへ反映する
- 電源connector、その他の機構部品

Mouserの注文表には、Mouser番号だけでなくメーカー型番、メーカー、数量、回路参照記号、代替可否、選定根拠を記録します。

## 今日買わない／型番確定まで保留

- TVP7002PZP: 一般店の出所不明品を避け、正規流通から購入する
- 1.9V／3.3V LDO: 電流、ノイズ、PSRR、熱、dropoutの計算後に決定
- 発振器: TVP7002のclock plan確定後に周波数、jitter、電圧を決定
- RGB565 DAC抵抗: 75Ω終端、FPGA出力抵抗、論理電圧を含めて計算後に決定
- ESD保護素子: 容量、clamp電圧、実装位置を決定後に選定
- TVP7002 PowerPAD用ステンシル／変換基板: PCB実装方法決定後に選定
- Tang Nano本採用socket: 今日の110300は試作候補。FPGA入出力バス、VGA出力、機構高さを確定後に本採用品を決める

## 店頭で確認すること

- Tang Nano 9Kの両側headerが実装済みか、付属するか
- socketへ挿したときUSB-C、button、microSD、HDMI、LCD FPCへアクセスできる高さか
- HD-15（3列15ピン）の固定脚、4-40ねじ、基板端からの張り出し寸法
- 同軸線4本と細線を束ねた外径がRetro Accessの約9mm引出口に収まるか
- MLCCと抵抗のサイズ、誘電体、許容差、定格を袋へ記録できるか
