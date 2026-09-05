# 開発状況と再開手順

[English translation](status.en.md)

最終更新: 2026-09-05

最新: [9K端子設計](../hardware/nano9k-design.md)、KiCad接続図、端子CSVを追加。
48本の重複なし割当とnetlist一致を検証。LEDパッド追加・9channel変換が条件。RGB565 RTLも追加。
次は対向回路（ADC、起動制御、変換、DAC）を作図し、26件のisolated-label ERC警告を実接続で解消する。

作業branch: `design/fpga-rev0`。ライン複製RTLと単体テストを追加済み。
[FPGA先行設計](fpga-preflight.md)と[回路接続案](../hardware/rev0-circuit-plan.md)から再開する。
48 GPIO要求の解決が次の構成判断。秋葉原購入完了の報告あり、型番・数量の個別照合はTODO。
以下の未着手記載のうちFPGA RTLは一部着手済み。完全な映像処理、KiCad回路図、PCBは未完成。

この文書は、macOS上のChatGPTアプリのセッションや作業場所が変わっても、リポジトリだけを基準に開発を再開できるようにするための引き継ぎ資料です。

## 現在地

- リポジトリ名: `playstation-avmulti-scaler`
- 既定branch: `main`
- 段階: Rev.0の要件整理、一次資料収集、購入候補選定
- 未着手: KiCad回路図、PCB layout、FPGA RTL、制御firmware、実機bring-up
- ドキュメントの正本: 日本語。英訳は対応する `.en.md`
- コミット規約: Conventional Commits 1.0.0
- Git作者: `kokabun`、GitHub提供の非公開用`noreply`アドレス

## Rev.0の確定方針

- PS1 / PS2 / PS3 AV MULTI入力。最初のbring-upはPS1 RGB
- Retro Access PS2 Connector Kitを使用し、必要な3/6/7番ピンは細線で直接取り出す
- TVP7002PZP Video ADC
- 差し込み式Tang Nano 9K（GW1NR-9系）
- RGB888内部処理、240p Line2x、480i Bob
- RGB565抵抗DACとHSYNC/VSYNCによるHD-15 VGA出力
- VGAコネクタ第一候補はCviLux `CD0515S21G0-C`。購入後に現物とdatasheetを照合してfootprintを確定
- MouserのHARTING `09561525612`はVGAコネクタの代替候補として維持

## 未確定事項

次の項目は推測で確定しないでください。

- TVP7002入力終端、AC結合、クランプ、保護回路の値
- 電源rail構成、LDO/DC-DCの型番と電流・熱設計
- 基準clock／oscillatorの周波数、精度、型番
- TVP7002とTang Nano 9Kの全pin assignment
- RGB565抵抗DACの抵抗値、出力電圧、source/load条件
- sync入力回路とHD-15 HSYNC/VSYNC出力方式
- Tang Nano socketの採用品、実装高さ、基板間隔
- AV MULTIの全pin機能とPS2/PS3 RGB・YPbPr切替方式
- プロジェクト全体のライセンス。外部設計の派生範囲を確定するまで再利用許諾を推測しない

## 次の設計タスク

1. TVP7002 datasheet、TI layout guide、OSSCの公開回路を照合し、採用箇所と独自設計箇所を記録する。
2. TVP7002の電源、clock、analog RGB、sync、I2C、digital RGB888をsheet単位で回路図化する。
3. Tang Nano 9Kの実物と公式回路図でheader位置、bank電圧、予約pinを確認し、pin assignment表を作る。
4. HD-15現物とdatasheetからCviLux専用KiCad footprintを作り、pin番号と基板端位置を二重確認する。
5. 電源budget、DAC計算、test point、bring-up手順を確定してからPCB layoutへ進む。

## 別のMacまたは作業場所で再開する

GitHub公開後は次の手順を使用します。

```sh
git clone https://github.com/kokabun/playstation-avmulti-scaler.git
cd playstation-avmulti-scaler
git config user.name kokabun
git config user.email "<GitHub Settingsに表示されるnoreplyアドレス>"
git status
```

最初に `README.md`、`AGENTS.md`、この文書、`docs/rev0-plan.md`、`hardware/BOM.md` を読みます。ChatGPTや他のAIエージェントには、次のように依頼できます。

> このリポジトリのAGENTS.mdとdocs/status.mdを読み、未確定事項を推測で確定せず、次の設計タスクから作業を再開してください。日本語文書を正本とし、変更後は対応する英訳と現在地も更新してください。

## 状態更新ルール

- 設計上の決定、購入、測定、実装、阻害事項が変わったら、この文書の日付と該当節を更新する。
- 完了した次タスクを削除するだけでなく、結果と根拠を対応する設計文書へ残す。
- セッション固有の会話だけを根拠にせず、再開に必要な情報を必ずリポジトリへコミットする。
- API key、認証情報、注文番号、住所、個人メールアドレスは記録しない。
