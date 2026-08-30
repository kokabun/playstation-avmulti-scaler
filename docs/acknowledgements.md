# 謝辞・参照プロジェクト・ライセンス方針

[English translation](acknowledgements.en.md)

本プロジェクトは、先行するオープンハードウェア、オープンソースソフトウェア、メーカー公開資料から多くを学んでいます。参照元への敬意を示し、派生利用と単なる技術的参照を区別し、適用ライセンスを守ります。

## Open Source Scan Converter（OSSC）

- 原作者／主要開発者: Markus Hiienkari（marqs）およびOSSC contributors
- プロジェクト: <https://github.com/marqs85/ossc>
- PCB資料: <https://github.com/marqs85/ossc_pcb>
- 本プロジェクトでの参照内容: TVP7002周辺回路、電源分離、デカップリング、入力処理、デジタル出力の直列終端、低遅延line multiplicationの設計上の考え方
- 公開表示されるOSSC本体のライセンス: GPL-3.0
- 現在の扱い: **技術的参照段階**。現時点ではOSSCの回路図、PCB、RTL、ソースコードを本リポジトリへコピーしていない

今後OSSC由来の回路、RTL、コードまたは編集可能な設計データを取り込む場合は、対象ファイルと由来をコミットおよび文書へ記録し、GPL-3.0の条件を満たす形で配布します。`ossc_pcb`リポジトリ固有のライセンス表示が明確でない資料は、権利関係を確認するまで直接コピーしません。

## Sipeed Tang Nano 9K

- 開発元: Sipeed
- 公式資料: <https://wiki.sipeed.com/hardware/en/tang/Tang-Nano-9K/Nano-9K>
- 公式回路図: <https://dl.sipeed.com/fileList/TANG/Nano%209K/2_Schematic/Tang_Nano_9k_3672_Schematic.pdf>
- 本プロジェクトでの参照内容: モジュール寸法、2×24 header、FPGAピン、I/O bank電圧、オンボードクロックおよび周辺回路とのピン共有
- 現在の扱い: メーカー公開資料を接続互換性確認のため参照。Sipeedの回路図そのものを再配布しない

## Texas Instruments TVP7002

- 開発元: Texas Instruments
- 製品ページ: <https://www.ti.com/product/TVP7002>
- データシート: <https://www.ti.com/lit/ds/symlink/tvp7002.pdf>
- PCB Layout Guidelines: <https://www.ti.com/lit/an/slea084/slea084.pdf>
- 本プロジェクトでの参照内容: 絶対最大定格、電源、入力結合、PLL、I²C、出力形式、PowerPAD、配置配線
- 現在の扱い: メーカー仕様への準拠。TI資料の図表を本リポジトリへ転載せず、参照URL、文書番号、版、ページを記録する

## Retro Access

- 製品ページ: <https://retro-access.com/product/connector-kit-ps2/>
- AV MULTI単体プラグ: <https://retro-access.com/product/connector-male-ps/>
- 本プロジェクトでの参照内容: Rev.0コネクタ機構、Connector Kit PCB、3/6/7番ピンの取り扱い、ケーブル引出口寸法
- 現在の扱い: 購入部品として利用。製品写真、PCBデータ、機構データを許可なく再配布しない

## ライセンス決定ルール

- 外部資料を直接取り込む前に、その資料のライセンスと再配布条件を確認します。
- 由来の異なるハードウェア、RTL、ソフトウェア、文書は、必要に応じて別のライセンスファイルまたはSPDX識別子で管理します。
- ライセンスが不明な回路・フットプリント・コードはコピーしません。
- 参照元、対象箇所、変更内容、ライセンス、著作権表示を `docs/acknowledgements.md` と該当ファイルに記録します。
- 本プロジェクト全体の最終ライセンスは、OSSCから実際に派生利用する範囲を確定してから決定します。それまでは「ライセンス未確定」を明示し、第三者による再利用許諾があるとは扱いません。

