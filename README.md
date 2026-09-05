# PlayStation AV MULTI Scaler

[English](README.en.md)

Sony PlayStation 1 / 2 / 3のAV MULTI映像を入力し、低遅延でデジタイズ・映像処理・プログレッシブ出力するオープンなハードウェア／FPGAプロジェクトです。

Rev.0は完成品の小型化よりも、信号を観測しやすく、部品を交換でき、問題を切り分けやすいbring-up基板を優先します。

## Rev.0の対象

- 入力元: PS1 / PS2 / PS3 AV MULTI。最初のbring-up対象はPS1 RGB
- 入力部: Retro Access PS2 Connector Kit。必要な3、6、7番ピンは細い絶縁線で直接取り出す
- Video ADC: TI TVP7002PZP
- FPGAモジュール: 差し込み式Sipeed Tang Nano 9K（GW1NR-9系）
- 内部映像形式: RGB888
- 初期映像処理: 240p Line2x、480i Bob
- Rev.0出力: RGB565抵抗DACおよびHSYNC/VSYNCによるVGA（DE-15）出力
- 開発優先順位: 安定した映像を出し、測定後に画質を改善する

## Rev.0で対象外とするもの

- 製品版相当のAV MULTIアダプターや筐体
- PS1 / PS2 / PS3の全映像モードへの最終対応
- 高性能RGB888 Video DAC
- 参照回路と電気的制約を確認する前の部品値やFPGAピン割り当ての確定

## 将来拡張

- 全12pin対応AV MULTIプラグと小型Adapter PCB
- Adapter PCBとMain PCBを接続する短いFFC
- RGB888 Video DAC出力
- PS2 / PS3 RGBおよびYPbPr入力
- 繰り返し使用に適した機構設計と保護回路

## 購入予定部材

数量と選択が決まっている主要部材です。価格と在庫は変動するため、発注時にリンク先で再確認します。

| 部材 | 予定数量 | 選択・用途 | リンク |
|---|---:|---|---|
| Retro Access PS2 Connector Kit | 1 | Rev.0のAV MULTI入力。ケーブルオプションは、約9mmの引出口を持つ **75Ω Coaxial Pro** を選択。ケーブル自体は付属しない | [製品ページ](https://retro-access.com/product/connector-kit-ps2/) |
| AV MULTI Male単体プラグ | 2～3 | 予備および将来の全12pin Adapter PCB試作用 | [製品ページ](https://retro-access.com/product/connector-male-ps/) |
| TVP7002PZP | 2 | Rev.0 Video ADC用1個と実装・故障時の予備1個。PZP 100pin HTQFP PowerPAD品を指定 | [Mouser](https://www.mouser.jp/ProductDetail/Texas-Instruments/TVP7002PZP?qs=0OHPnBYoB%2FlgaFLCNIkynQ%3D%3D) / [TI製品情報](https://www.ti.com/product/TVP7002/part-details/TVP7002PZP) |
| Sipeed Tang Nano 9K | 1 | 差し込み式FPGAモジュール。購入時にGW1NR-9系および基板リビジョンを確認 | [秋月電子](https://akizukidenshi.com/catalog/g/g117448/) / [公式製品資料](https://wiki.sipeed.com/hardware/en/tang/Tang-Nano-9K/Nano-9K) |
| CviLux CD0515S21G0-C | 1 | Rev.0 VGA出力の第一候補。HD-15 female、3列15ピン、right-angle、through-hole。購入後に現物とdatasheetでfootprintを確定 | [マルツ](https://www.marutsu.co.jp/GoodsDetail.jsp?q=CviLux%20CD0515S21G0-C&salesGoodsCode=3165811&shopNo=3) |

次の部材もRev.0で必要ですが、仕様確定前には購入しません。

- Tang Nano 9K用female header: ピン数、高さ、実装間隔、向きを実測後に選定
- R/G/B/Sync用細径75Ω同軸線: 外径、減衰、柔軟性、シールド処理を確認して選定
- 3/6/7番ピン用細径絶縁線: 線径、耐熱性、ストレインリリーフ方法を確認して選定
- VGAコネクタのfootprint: CviLux現物の端子配列、取付穴、基板端位置を確認後に確定。MouserのHARTING 09561525612は代替候補として維持
- 終端／結合／保護部品、LDO、発振器、デカップリング、RGB565抵抗DAC: 回路計算と一次資料の確認後に値と型番を確定

## ドキュメント

現時点では次の詳細資料が英語で作成されています。大きく更新する際に日本語を正本とする構成へ移行します。

- [アーキテクチャ（英語）](docs/architecture.md)
- [Rev.0計画（英語）](docs/rev0-plan.md)
- [根拠資料一覧（英語）](docs/references.md)
- [予備BOM（英語）](hardware/BOM.md)
- [ハードウェア構成（英語）](hardware/README.md)
- [FPGA／制御計画（英語）](firmware/README.md)
- [開発・ドキュメント・コミット規約](AGENTS.md)
- [謝辞・参照プロジェクト・ライセンス方針](docs/acknowledgements.md)
- [秋葉原・Rev.0購入チェックリスト](docs/akihabara-shopping.md)

## 現在の状態

9Kに限定した[端子割り当て・回路図初稿](hardware/nano9k-design.md)を追加しました。
ヘッダ＋FPC＋LEDパッドで48信号を割当。9channelの1.8V変換と基板変更を要する条件付き案です。
KiCadはmodule接続sheetのみで、ADC・電源・DAC回路とPCBは未完成。RGB565変換RTLは全65,536コード検証済み。

2026-09-05: `design/fpga-rev0`で[FPGA先行設計](docs/fpga-preflight.md)を開始。
ライン複製RTLの単体テストと[回路接続案・必要部材](hardware/rev0-circuit-plan.md)を追加。
48 GPIO要求がmodule header容量を超えるためI/O方式の選択が必要。完全なLine2x/Bob、KiCad回路図、PCBは未完成。
以下は初期計画時点の記録です。

2026-08-30時点では、計画、根拠資料、購入候補の整理まで完了しています。回路図、PCBレイアウト、FPGA実装はまだ作成しておらず、部品値、電源、クロック、FPGA I/O割り当ては未確定です。

作業場所やChatGPTセッションが変わった場合は、[開発状況と再開手順](docs/status.md)から再開してください。この文書に、確定事項、未確定事項、直近の次タスク、リポジトリ取得手順をまとめています。

## 安全上の注意

誤配線や信号の競合により、AV MULTIコネクタやゲーム機の出力を破損する可能性があります。接続前にコネクタの向き、信号、電圧、終端およびGND導通を確認し、初回bring-upでは電流制限付き電源を使用します。
