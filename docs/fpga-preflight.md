# FPGA先行設計（2026-09-05）

更新: [9K端子設計](../hardware/nano9k-design.md)でheader＋FPC＋LEDパッドの48GPIO案を作成。
9channelレベル変換と改造が条件。RGB565 formatterを追加済み。以下の未実装記載のRGB565変換部分は更新済み。

[English](fpga-preflight.en.md)

作業branch: `design/fpga-rev0`。設計開始段階であり、製造可能な回路・bitstreamではありません。

## 成立性

| 対象 | 計算・確認 | 判定 |
|---|---|---|
| 入力 | RGB 24 + DATACLK 1 + HS/VS 2 + FID 1 | 28信号 |
| 制御 | I²C 2 | 2信号 |
| 出力 | RGB565 16 + HS/VS 2 | 18信号 |
| 合計 | 28 + 2 + 18、reset等は別 | 48 GPIOが必要 |
| header | Sipeed資料は2×24端子。電源/GNDも含む | headerだけの48 GPIO確保は不成立 |
| ライン記憶 | 仮定: 1024画素 × 24bit × 2bank | 49,152bitの論理容量 |
| 全画面記憶 | 仮定: 640×480×24bit | 7,372,800bit、内蔵BSRAMだけでは不可 |

[Sipeed公式仕様](https://wiki.sipeed.com/hardware/en/tang/Tang-Nano-9K/Nano-9K.html)のSpecificationsではBSRAM 468Kbit、26block、PLL 2基、27MHz発振器が示される。
ライン容量は収まる見込みだが、RAMのポート幅と深さによる切上げ・合成結果を要確認。
48端子をすべてGPIOと数えていた従来案は修正が必要。以下の選択肢を比較し、採用変更はユーザーと決める。

- RGB888を保ち、別の露出端子・基板改造を使う案: 共有回路と電圧の検証が必要。
- RGB565入力で8本削減し内部RGB888へ拡張する案: 入力精度が低下し、現要件の変更になる。
- 外部DACまたはFPGAモジュール変更: 部材と構成の変更になる。

FIDを省略しても47本であり、単独の解決策とみなさない。パッケージpin、module pad、net名、bank電圧、共有回路、clock対応の表が完成するまでCSTを作成しない。

## 実装した最初の部品

`firmware/rtl/line_replay.sv` はRGB888の1行を蓄積し、同じ行を2回出力する独自RTL。
単一clock・ready/valid付き。入力はWIDTH画素で1行、出力は2×WIDTH画素。
out_eolは各行末のvalid画素に付く。転送はvalidとreadyが両方1のposedge。
stall中は出力を保持し、resetは途中の行を破棄して黒出力へ戻す。WIDTHは1以上。

これはライン複製の機能確認用。再生中は入力を受けられず、ADCへ直接接続できない。
RAM読出しも非同期のためBSRAM推論は保証しない。
実機版は同期読出し二重bufferへ置換し、入力取りこぼしの無いschedulerを追加する。

```sh
make -C firmware test
```

Icarus Verilogで幅1/8/640、連続する異なる3行、2回複製、stall、行末、reset、無効時黒を検証する。
RGB565変換、VGAタイミング、PLL、CDC、I²C、480i Bobは未実装。

## 次のRTL構成

ADC capture → timing detector → dual-clock line banks → Line2x/Bob scheduler → RGB565/blanking → VGA。

- 入力clockはADC DATACLK、出力は入力へ追従する2倍clockを候補とする。
- 独立27MHz固定clockだけで無期限に読み書きするとdriftする。PLL範囲・lock喪失・端数ライン長を検証する。
- bank所有権をtoggle/ackで同期し、RGBバスへ個別2段FFを使わない。
- ADCは停止できないため、overrunは検出してフレーム再同期。未完成bankを表示しない。
- clock停止の監視は独立clockで行い、出力をblankにする。
- 480i Bobはhalf-lineとfield parityが必要。単なる行複製を完成したBobと呼ばない。
- 240p/480iの入力モデルは全ライン長、blanking、equalizing pulse、同期途絶、mode変更を含める。

TI ADCの最小変換rateも確認してsample数を選ぶ。ゲームの論理画素clockをそのままADC clockへ使うと仕様を満たさない場合がある。

## PCBへ進む条件

I/O構成選択、電源budget、同期経路、PLL方針、全pin表、部材値、footprint、ERCが確定してから配置配線へ進む。
[回路接続案と部材](../hardware/rev0-circuit-plan.md)を参照。
