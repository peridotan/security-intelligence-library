---
title: AIによる暗号解析の進展 ― PQCは破られたのか、何が変わったのか
date: 2026-12-07
updated: 2026-12-07
reviewed: 2026-12-07
review_status: Current
source_period: 2026-12
description: AIによる格子暗号解析研究と現行標準の安全性評価を区別する。
category: AI Security
collections:
- ai-security
- risk-management
topics:
- PQC / Crypto Agility
- AI Cyber Capability
tags:
- PQC
- Cryptanalysis
- ML-KEM
- ML-DSA
- Crypto Agility
audience:
- Executive
- CISO
management_impact: High
impact_types:
- Cryptography
- Technology Lifecycle
- Strategic Risk
urgency: Near-term
evidence: Mixed
status: published
pptx: ''
media_rights: none
---

# AIによる暗号解析の進展 ― PQCは破られたのか、何が変わったのか

<div class="sil-article-meta">
  <div class="sil-meta-item"><span class="sil-meta-label">Published</span><span class="sil-meta-value">2026-12-07</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Source Period</span><span class="sil-meta-value">December 2026</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Updated</span><span class="sil-meta-value">2026-12-07</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Last Reviewed</span><span class="sil-meta-value">2026-12-07</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Review Status</span><span class="sil-review-current">Current</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Category</span><span class="sil-meta-value">AI Security</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Topics</span><span class="sil-meta-value">PQC / Crypto Agility / AI Cyber Capability</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Audience</span><span class="sil-meta-value">Executive / CISO</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Impact Areas</span><span class="sil-meta-value">Cryptography / Technology Lifecycle / Strategic Risk</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Management Impact</span><span class="sil-impact-high">High</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Urgency</span><span class="sil-meta-value">Near-term</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Evidence</span><span class="sil-meta-value">Mixed</span></div>
</div>

<div class="sil-executive-summary" markdown>

## Executive Summary

2026年11月30日、Cryptography Incident Review Group（CIRG）はAnthropicの格子暗号研究に関する初期評価を公表しました。構造を持つ格子の一部を対象とした量子アルゴリズムの理論的進展ですが、現行のML-KEM・ML-DSAの実用的な解読を示すものではありません。12月3日、NISTも現行PQC標準に対する信頼を維持するとの見解を示しました。[^cirg][^nist]

12月5日、OpenAIとAnthropicは未公開モデルを用いた別々の暗号解析研究について共同声明を発表しました。研究手法は非公開で、11月の格子暗号研究とは別の成果です。[^joint5][^anth5]

Libraryの評価では、PQC移行を止めるのではなく、研究による安全性評価の変化に対応できる設計を強化すべきです。

</div>

## なぜ今なのか

AIを使って暗号実装の不具合を発見することと、数学的な暗号方式そのものの解析を改善することは異なります。7月28日のAnthropicの研究も、候補署名方式HAWKとラウンド数を減らしたAESを対象としており、完全版AESの解読や現行標準全体の破綻を示していません。[^jul]

## 何が起きているのか

CIRGによれば、今回の主な成果は一部の構造化格子問題に対する量子計算の漸近的改善です。現在の標準パラメータでは、従来の最良の既知攻撃よりも計算負荷が大幅に大きいと評価されています。CIRGはOpenAIのETHに関する結果を利用した古典計算の研究にも触れていますが、別系統の成果です。[^cirg]

12月2日の米国政府共同声明は企業から暗号技術に影響する発見の共有を受けたと説明する一方、現時点で広範かつ差し迫った脅威とは評価していません。共有された発見の具体的な内容や企業別の成果はこの声明からは特定できません。[^joint]

### 12月5日：非公開の研究成果

両社は既存暗号の数学的な弱点を発見して米国政府へ報告したと説明しています。NISTのPQC標準には影響せず、差し迫った公衆への脅威ではないという両社の見解です。手法・発見時期の詳細は公開していません。対象方式・鍵長、攻撃計算量、実用性を独立に検証できる情報は示されていません。AIを使った発見そのものが量子計算機による実用解読を意味するわけでもありません。[^joint5][^anth5]

12月1日の英国NCSCは公開された格子暗号研究を理論的量子攻撃と評価し、ML-KEM・ML-DSAへの実用的脅威ではないと説明しました。[^ukcto]

| 対象 | 本調査の結論 |
|---|---|
| RSA-2048 / ECC | 今回の確認済み公開資料から実用解読は立証されない |
| ML-KEM / ML-DSA | CIRGの初期評価では現行パラメータへの実用攻撃に至らない |
| HAWK / reduced-round AES | 7月の別研究。現行PQC標準や完全版AESとは区別 |

## 経営インパクト

安全性評価が短期間で変わる可能性を経営リスクとして扱う必要があります。長期機密データと、署名・認証の信頼基盤を分け、影響範囲と移行に要する期間を把握することが重要です。

## 日本企業への示唆

「PQCも破られた」という解釈に基づく移行中断は避けます。暗号方式の選択を一度きりの判断とせず、標準の変更・新規解析結果を検知し、試験・更新できる能力を整えることを推奨します。

<div class="sil-action-box" markdown>

## 推奨アクション

1. 原著、専門家評価、標準化機関の声明を別々に追跡する。
2. 対象方式、パラメータ、攻撃モデル、実用性を確認する。
3. 暗号資産台帳と交換可能な設計を整備する。
4. 独立評価を経た方式・実装を優先し、独自のハイブリッド構成を安易に採用しない。

</div>

## 用語解説

**暗号解析**：暗号方式の安全性を評価し、攻撃に必要な条件や計算量などを調べる研究。

**漸近的改善**：入力規模が増えた場合の計算量の増え方を改善すること。実際のパラメータで高速とは限らない。

## 関連記事

- [NIST SP 800-133r3 Draft ― PQC移行はAlgorithmだけでなくKey Generation / HSMまで変える](../identity-security/nist-key-generation-pqc-sp800-133r3.md)

## 参考情報

- [NCSC statement on recent post-quantum cryptography research](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)（2026-12-01、確認日 2026-12-07）

- [Anthropic / OpenAI joint statement on recent advances in cryptography](https://www.anthropic.com/news/joint-statement-cryptography)（2026-12-05、確認日 2026-12-07）

- [OpenAI / Anthropic joint statement on recent advances in cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography/)（2026-12-05、確認日 2026-12-07）

- [CIRG, Initial Assessment of Anthropic’s Findings on Lattice Cryptography](https://cirg.org/statements/1/)（2026-11-30、確認日 2026-12-04）
- [NIST Statement on Implications of Recent Research on Cryptographic Security](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security)（2026-12-03、確認日 2026-12-04）
- [Anthropic, Discovering cryptographic weaknesses with Claude](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)（2026-07-28、確認日 2026-12-04）
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)（2026-12-02、確認日 2026-12-04）

[^cirg]: [CIRG, Initial Assessment of Anthropic’s Findings on Lattice Cryptography](https://cirg.org/statements/1/)
[^nist]: [NIST Statement on Implications of Recent Research on Cryptographic Security](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security)
[^jul]: [Anthropic, Discovering cryptographic weaknesses with Claude](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)
[^joint]: [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)
[^joint5]: [OpenAI / Anthropic joint statement on recent advances in cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography/)
[^anth5]: [Anthropic / OpenAI joint statement on recent advances in cryptography](https://www.anthropic.com/news/joint-statement-cryptography)
[^ukcto]: [NCSC statement on recent post-quantum cryptography research](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)
