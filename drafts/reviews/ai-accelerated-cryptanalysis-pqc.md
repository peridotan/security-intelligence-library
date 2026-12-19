# 編集レビュー：ai-accelerated-cryptanalysis-pqc

採用推奨（人間承認待ち）／Evidence status: pending

公開論文原著は取得不可。CIRG・NCSC評価に帰属させる。非公開研究の詳細は断定しない。

| ID | 主張 | 分類 | 検証 | 根拠 |
|---|---|---|---|---|
| C01 | CIRGが11月30日にAnthropicの格子暗号研究の初期評価を公開した。 | source_fact | verified | [冒頭・日付](https://cirg.org/statements/1/) |
| C02 | CIRGは現行ML-KEM・ML-DSAへの計算コストが従来攻撃より大きいと評価した。 | source_claim | verified | [NIST structured-lattice PQC standards](https://cirg.org/statements/1/) |
| C03 | OpenAIのETH関連結果を利用した古典計算の研究は別系統であるとCIRGは説明した。 | source_claim | verified | [脚注1](https://cirg.org/statements/1/) |
| C04 | NISTは現行PQC標準への信頼を維持するとの見解を示した。 | source_claim | verified | [声明本文第2段落](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) |
| C05 | 米政府は企業による発見の共有と、広範かつ差し迫った脅威ではないとの評価を記載した。 | source_claim | verified | [Government-Industry Collaboration on Emerging Technologies and Cybersecurity](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/) |
| C06 | 7月のAnthropic研究はHAWKとラウンド削減AESを対象とし、現行本番システムへの実用的影響はないと説明した。 | source_claim | verified | [Summary / Introduction](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) |
| C07 | 移行を中断せず暗号の交換可能性を強化する。 | library_assessment | not_applicable | 現行標準への実用攻撃を示す根拠がない一方、安全性評価の変化への対応に時間がかかるため。 |
| C08 | 両社は未公開AIモデルの検証で数学的弱点を別々に発見し政府へ報告したと説明した。 | source_claim | verified | [本文第1〜2段落](https://openai.com/index/joint-statement-recent-advances-cryptography/) |
| C09 | 両社はNIST PQC標準への影響と差し迫った公衆への脅威を否定し、公開格子暗号研究とは別と説明した。 | source_claim | verified | [本文第1・3段落](https://www.anthropic.com/news/joint-statement-cryptography) |
| C10 | 攻撃手法と正確な発見時期は非公開で、対象方式・鍵長・計算量・実用性の詳細は声明に示されていない。 | source_fact | verified | [本文第1〜5段落](https://openai.com/index/joint-statement-recent-advances-cryptography/) |
| C11 | NCSC CTOは公開格子暗号研究を理論的量子攻撃と評価し、現行ML-KEM・ML-DSAへの実用的脅威ではないと説明した。 | source_claim | verified | [CTO声明](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research) |

Draft SHA-256: f137a072de5191c6562f6075a84806751d783dacdc7832a4f138d2a2700386d6
Evidence SHA-256: 6aa9475455dfe22380ad7d930b1b2e7a5b014037e9e47cd6d557c85898e721c8

承認記録ではない。
