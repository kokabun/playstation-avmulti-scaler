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

## ドキュメント

現時点では次の詳細資料が英語で作成されています。大きく更新する際に日本語を正本とする構成へ移行します。

- [アーキテクチャ（英語）](docs/architecture.md)
- [Rev.0計画（英語）](docs/rev0-plan.md)
- [根拠資料一覧（英語）](docs/references.md)
- [予備BOM（英語）](hardware/BOM.md)
- [ハードウェア構成（英語）](hardware/README.md)
- [FPGA／制御計画（英語）](firmware/README.md)
- [開発・ドキュメント・コミット規約](AGENTS.md)

## 現在の状態

計画および根拠資料の収集段階です。回路図の部品値、PCBレイアウト、FPGA I/O割り当ては、まだ確定仕様ではありません。

## 安全上の注意

誤配線や信号の競合により、AV MULTIコネクタやゲーム機の出力を破損する可能性があります。接続前にコネクタの向き、信号、電圧、終端およびGND導通を確認し、初回bring-upでは電流制限付き電源を使用します。
