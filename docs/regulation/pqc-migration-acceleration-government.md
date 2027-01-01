---
title: PQC移行の加速 ― 米国政府・NISTの方針変更が企業の暗号戦略に与える影響
date: 2026-12-07
updated: 2027-01-01
reviewed: 2027-01-01
review_status: Current
source_period: 2026-12
description: 米国政府・NISTの移行加速、各国の制度・ベンダー計画と日本企業への影響を整理する。
category: Regulation
collections:
- regulation
- risk-management
topics:
- PQC / Crypto Agility
- Regulation & Policy
- Security Governance & Risk Management
tags:
- PQC
- CNSA 2.0
- HNDL
- CBOM
- Crypto Agility
- NIST IR 8547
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

# PQC移行の加速 ― 米国政府・NISTの方針変更が企業の暗号戦略に与える影響

<div class="sil-article-meta">
  <div class="sil-meta-item"><span class="sil-meta-label">Published</span><span class="sil-meta-value">2026-12-07</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Source Period</span><span class="sil-meta-value">December 2026</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Updated</span><span class="sil-meta-value">2027-01-01</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Last Reviewed</span><span class="sil-meta-value">2027-01-01</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Review Status</span><span class="sil-review-current">Current</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Category</span><span class="sil-meta-value">Regulation</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Topics</span><span class="sil-meta-value">PQC / Crypto Agility / Regulation &amp; Policy / Security Governance &amp; Risk Management</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Audience</span><span class="sil-meta-value">Executive / CISO</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Impact Areas</span><span class="sil-meta-value">Cryptography / Technology Lifecycle / Strategic Risk</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Management Impact</span><span class="sil-impact-high">High</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Urgency</span><span class="sil-meta-value">Near-term</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Evidence</span><span class="sil-meta-value">Mixed</span></div>
</div>

<div class="sil-executive-summary" markdown>

## Executive Summary

2026年12月2日、米国NSAは国家安全保障システム（NSS）の所有者・運用者・ベンダーにPQC移行の加速を求めました。12月3日、NISTはより積極的な従来暗号廃止スケジュールを公表する予定を示しました。12月30日には米国5機関の追加共同声明とNISTの具体的な移行時期が公表されました。従来暗号の中でも方式・用途・強度によって廃止時期が異なります。[^nsa][^nist][^joint30][^nist30]

12月後半には、Microsoftの目標前倒し、USCCの議会への提言、デジタル庁のタスクフォース設置、金融監督当局の移行促進方針が加わりました。いずれも適用範囲と法的性質が異なります。[^ms18][^usccbrief][^digital25][^ioscofsa][^fma]

Libraryは、これを個々の暗号製品の更新ではなく、企業全体の移行プログラムを見直す契機と評価します。

</div>

## なぜ今なのか

暗号を交換するには、アプリケーション、通信経路、証明書、HSM、ファームウェア、委託先の依存関係を解消する必要があります。NSAは特に更新困難なハードウェアの信頼起点やファームウェア署名を重視しています。[^nsa]

## 何が起きているのか

| 発表主体 | 確認した変更・方針 | 適用範囲・留保 |
|---|---|---|
| NSA（12月2日） | CNSA 2.0、依存関係把握、調達・更改の優先化 | NSS向け。日本企業への一律義務ではない |
| ONCD・NSA・CISA（12月2日） | 政府・産業界の迅速な基盤更新 | 共同声明 |
| NIST（12月3日・30日） | 3日に改訂予告、30日に具体的な方式・用途別の移行時期を公表 | 最新の表を参照。旧来の予告段階から更新 |
| 英国NCSC（12月2日） | 最優先措置を2031年1月1日までに完了するよう強調 | 既存タイムラインの再強調 |
| 豪州ASD（12月3日最終レビュー） | 2026年末までの移行計画具体化を推奨 | 豪州組織への助言 |
[^nsa][^joint][^nist][^uk][^au][^nist30]

NIST IR 8547は2026年10月27日に正式版となっています。12月30日のNIST公開表がSP 800-131AおよびIR 8547の従来の移行指針に優先します。文書の全体が失効したという意味ではありません。[^ir][^nist30]

12月2日のOpenAI掲載の共同声明によると、Amazon、Anthropic、Apple、Cloudflare、Google、Meta、Microsoft、OpenAI、Oracleの9社が移行加速を支持する声明を発表しました。Googleの12月3日掲載版ではMetaが列挙されていないため、参加者一覧は掲載版ごとに区別します。[^google]個別製品の対応完了を示す声明ではありません。[^openai]

12月5日、OpenAIとAnthropicは自社の移行目標を2027年上半期へ前倒しし、重要システムはさらに早く完了させる計画を発表しました。これは企業の計画であり、政府の新たな法的期限ではありません。[^joint5]

英国NCSCは12月1日の声明で従来の移行勧告を維持すると明示しました。同機関は暗号アジリティを、運用を大きく妨げず新しい暗号を採用し弱い方式を廃止できる能力として説明しています。[^ukcto][^agility]

AWSは12月2日、大多数のAPIエンドポイントがPQCをサポートし移行完了に向け加速していると説明しました。Googleは12月3日、従来発表の2029年目標に言及しました。いずれも各社自身の説明で、全製品の対応完了や追加の具体的期限を示すものではありません。[^aws][^google]

### 12月後半の追加動向

**Microsoft（12月18日）**：同社は、重要な製品・サービスをPQCを含むハイブリッド暗号へ移行する目標を、従来の2029年から2027年末に前倒しすると発表しました。具体的な計画・ロードマップは2027年1月下旬に更新予定です。2027年初めにはMicrosoft Security Exposure ManagementとMicrosoft Perceptionで暗号の把握とPQC準備状況を支援する新たな取り組みを導入するとしています。これらは同社の計画であり、全製品・顧客環境での対応完了、機能の提供開始、法的期限を意味しません。[^ms18][^ms18news]

**米国議会へのUSCC提言（12月21日）**：米中経済安全保障調査委員会（USCC）は、連邦機関の高価値資産、FISMA上の高インパクトシステム、ルート認証局やコード・ファームウェア署名等のPKIを、法律成立後24か月以内にNIST承認のPQCへ移行することを立法措置として議会に求めました。移行専用の予算、NISTの暗号検証能力の強化、半年ごとの進捗認証、調達条件への暗号アジリティ・ベンダーロードマップの追加も提言しています。成立済み法令ではなく、24か月の起算点は発表日ではありません。[^uscc21][^usccbrief]

**デジタル庁（12月25日）**：デジタル監をトップとするPQCタスクフォースを設置・開催しました。デジタル庁所管の政府情報システムの対策方針、対象の現状把握方法、優先順位、実施時期等を検討し、マイナンバーカードについては専門家の知見も活用します。政府機関等のPQC移行ロードマップにも知見を反映する方針です。具体的な期限や民間企業への一律義務がこの発表で決まったわけではありません。国家サイバー統括室との連携にも言及しています。[^digital25]

同日のサイバーセキュリティ戦略本部第8回会合について、国家サイバー統括室の報道資料・資料4の確認できた箇所では、政府情報システムの2035年移行目標を前提に、2026年度のロードマップ策定に際し高優先度システムを早期に移行する期限の設定など、加速の必要性を報告しました。具体的な新期限の確定とは区別します。[^nco25][^ncoreport]

| 主体 | 追加のシグナル | 判断上の区別 |
|---|---|---|
| Microsoft | 重要製品・サービスのハイブリッド移行目標を2027年末へ | ベンダー計画・製品別詳細待ち |
| USCC | 成立後24か月以内の重要資産・PKI移行等を議会に提案 | 議会への勧告・成立済み法律ではない |
| デジタル庁 | 所管システム・マイナンバーカードを含む検討体制 | タスクフォース設置・期限確定ではない |

### 12月30日：米国政府の追加共同声明とNIST移行時期の改訂

ODNI・ONCD・NSA・CISA・NISTの共同声明は、DSA、既に非推奨のDHグループ、楕円曲線ペアリング方式には即時の緩和措置を、P-384/P-521以外の素体楕円曲線方式には迅速な移行を求めています。優先順位は方式だけでなく、重要資産、長期機密性、信頼基盤と認証、外部露出、更改所要時間を考慮します。評価の根拠として研究成果を挙げていますが、全ての従来暗号が既に破られたとする発表ではありません。NSS向けはCNSA 2.0、対応できるまでCNSA 1.0という別の指針があります。[^joint30][^nsa30]

NISTの新しい時期（2026年12月30日公表、個別用途は公式表を優先）を整理すると次のようになります。[^nist30][^timeline]

| 時期 | 新しい保護（署名生成・鍵確立等）の扱い |
|---|---|
| 現在 | P-256・Ed25519等の384ビット未満の楕円曲線方式は非推奨。FIPS 186型パラメーターの有限体DH/MQVは禁止 |
| 2027年12月31日後 | 上記楕円曲線方式は新しい保護では禁止。既存署名の検証、既存保護データの鍵再計算等には用途別の例外 |
| 2028年12月31日後 | RSA（2048ビット以上の該当方式）・P-384/P-521等の他の量子脆弱な公開鍵方式は非推奨 |
| 2032年12月31日後 | 量子脆弱な公開鍵方式は原則禁止を予定。既存保護の用途別条件等は表で確認 |

既存署名の検証や既存保護データの処理は、作成時に許容・非推奨だった方式等の条件付きのレガシー利用と、新規の保護を区別します。RSA署名や一部楕円曲線署名には、他の少なくとも一要素が署名生成に承認されている二重署名の構成要素として利用可能な注記があります。任意のハイブリッド方式や製品が承認されたことにはなりません。AESの鍵長128/192/256ビットについては公式表上許容されており、公開鍵方式の廃止時期を共通鍵方式へ横展開しません。P-384は暫定の従来型方式で、PQCではありません。NISTはML-KEM・ML-DSA・SLH-DSAの強度への自らの信頼を表明しており、個別製品の安全性の証明ではありません。[^nist30][^timeline]

### 金融市場における移行調整

金融庁は12月24日、IOSCOが23日に声明を公表したと説明しました。相互接続された市場参加者に対し、リスクに基づく速やかなPQC移行と、国内外での優先順位・時期の調整を促す内容です。ここでは金融庁の公式説明を根拠とし、IOSCO原文PDFの細部は確認できていません。この説明から一律の法的移行期限は導きません。[^ioscofsa]

オーストリアのFMAとOeNBも12月22日に金融事業者へ共同書簡を送ったことを公表し、リスクに比例した準備と2027年の調査予定を示しました。既存規制との関係を重視する監督上の期待であり、この発表自体が全金融機関共通の新期限を設定したわけではありません。[^fma]

比較のための既存制度として、サウジ中央銀行（SAMA）の2026年8月27日付通知482021280（公式ルールブック英訳・施行中）は、対象金融機関に2026年末までの暗号資産識別・分類手続の適切性と網羅性確保、2027年第1四半期末までの組織全体のリスク評価と対応計画を求めています。12月の新規発表ではなく、他国の一律期限でもありません。[^sama]

Libraryの評価：金融取引、決済、外部接続、長期保管、認証・署名の依存先を明確化し、市場インフラや委託先と互換性の検証・移行順序・代替経路を合意することが重要です。

## 経営インパクト

| 論点 | 経営上の対応 |
|---|---|
| 長期機密性 | 保持期間・機密性と鍵共有方式を対応付ける |
| 完全性・真正性 | コード署名、PKI、機器の信頼起点を更改計画に含める |
| 調達 | ベンダーの対応予定、実装済み機能、サポート期限を区別する |
| 費用 | 更新困難な資産と更改周期から必要予算を見積もる |

## 日本企業への示唆

日本企業は米国政府のNSS向け勧告を国内法上の義務と誤認せず、自社の契約・業界規制・調達要件を確認します。一方、共通の製品やクラウドを利用する場合、海外ベンダーの仕様変更が国内の移行時期に影響するため、計画の前倒しを検討する価値があります。

Libraryの評価として、政府方針とベンダー計画を一つの期限にまとめず、暗号資産の棚卸し、調達・更改の計画、PKIや署名基盤の移行、相互接続性の検証を並行して準備することを推奨します。米国政府調達への関与、国内政府との接続、製品依存度により影響は異なります。

<div class="sil-action-box" markdown>

## 推奨アクション

1. 暗号資産・データの台帳を作り、用途・方式・鍵長・依存先・管理者・更新可否を記録する。
2. 機密保持期間、署名の有効期間、更改リードタイムを別々に評価する。
3. 高リスク・長寿命資産から検証と移行計画を開始する。
4. 政策・標準の変更前後と適用対象を継続記録する。
5. 新規調達に暗号アジリティと移行ロードマップの説明を求める。
6. 2027年末までの新規利用廃止対象と既存保護の処理を分け、DSA・非推奨DH等の露出について直ちに調査・対処する。

</div>

## 用語解説

**CBOM**：暗号コンポーネントや依存関係を記録するための部品表。

**HNDL**：暗号化データを現在収集し、将来の解析能力で解読するリスク。

**CNSA 2.0**：米国NSS向けの暗号アルゴリズム群。

## 関連記事

- [PQCは通信の暗号化から認証基盤へ](../identity-security/cloudflare-pqc-authentication-migration.md)

- [NIST SP 1800-39 Draft ― Zero Trust・PQC・Secure AIの前に「Dataを見つけて分類する」](../risk-management/nist-data-classification-sp1800-39.md)
- [NIST PIVのPQC対応 ― Identity Credentialも「Crypto Agility」が必要になる](../identity-security/pqc-piv-dual-stack.md)

## 参考情報

- [USG Follow-Up Joint Statement on Post Quantum Cryptography, 2026-12-30](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography)（確認日 2027-01-01）
- [NIST, Accelerating Cryptographic Algorithm Transition Timelines, 2026-12-30](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition)（確認日 2027-01-01）
- [NIST Cryptographic Algorithm Transitions — Timelines](https://csrc.nist.gov/projects/crypto-transitions/timelines)（確認日 2027-01-01）
- [金融庁、IOSCO声明の公表について、2026-12-24](https://www.fsa.go.jp/inter/ios/20261224/20261224.html)（確認日 2027-01-01）
- [FMA/OeNB joint letter announcement, 2026-12-22](https://www.fma.gv.at/en/fma-and-oenb-set-out-their-expectations-for-financial-undertakings-preparing-for-the-transition-to-post-quantum-cryptography/)（確認日 2027-01-01）

- [Microsoft, Accelerating the transition to stronger cryptography](https://www.microsoft.com/en-us/security/blog/2026/12/18/accelerating-the-transition-to-stronger-cryptography/)（2026-12-18、確認日 2026-12-29）
- [Microsoft, Microsoft responds to AI advances with an accelerated post-quantum cryptography timeline](https://news.microsoft.com/microsoft-responds/2026/12/18/microsoft-responds-to-ai-advances-with-an-accelerated-post-quantum-cryptography-timeline/)（2026-12-18、確認日 2026-12-29）
- [USCC, The Threats to America's Encrypted Data: China, AI, and Quantum Computing](https://www.uscc.gov/research/threats-americas-encrypted-data-china-ai-and-quantum-computing)（2026-12-21、確認日 2026-12-29）
- [USCC Issue Brief PDF](https://www.uscc.gov/sites/default/files/2026-12/The_Threats_To_America%27s_Encrypted_Data_China_AI_and_Quantum_Computing.pdf#page=4)（提言部分、印刷ページ4、確認日 2026-12-29）
- [デジタル庁、暗号安全確保およびPQC移行に向けたタスクフォース（PQC TF）を開催しました](https://www.digital.go.jp/press/2b413c2c-c76c-4b3c-a3e9-41b22beb1f1d)（2026-12-25、確認日 2026-12-29）

- [AWS, Accelerating the adoption of post-quantum cryptography](https://aws.amazon.com/blogs/security/accelerating-the-adoption-of-post-quantum-cryptography/)（2026-12-02、確認日 2026-12-07）
- [Google, Supporting the U.S. government’s guidance on post-quantum cryptography](https://blog.google/innovation-and-ai/technology/safety-security/post-quantum-cryptography-statement/)（2026-12-03、確認日 2026-12-07）

- [NCSC, Cryptographic agility: part of your PQC migration](https://www.ncsc.gov.uk/blogs/cryptographic-agility-part-of-your-pqc-migration)（2026-12-03、確認日 2026-12-07）

- [NCSC statement on recent post-quantum cryptography research](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)（2026-12-01、確認日 2026-12-07）

- [OpenAI / Anthropic joint statement on recent advances in cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography/)（2026-12-05、確認日 2026-12-07）

- [NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)（2026-12-02、確認日 2026-12-04）
- [NIST Statement on Implications of Recent Research on Cryptographic Security](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security)（2026-12-03、確認日 2026-12-04）
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)（2026-12-02、確認日 2026-12-04）
- [NCSC advises urgent action on migration to post-quantum cryptography](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography)（2026-12-02、確認日 2026-12-04）
- [ASD, Acting now on post-quantum cryptography](https://www.cyber.gov.au/blog/acting-now-on-post-quantum-cryptography)（発表日の確定なし、確認日 2026-12-04）
- [NIST IR 8547, Transition to Post-Quantum Cryptography Standards (Final)](https://csrc.nist.gov/pubs/ir/8547/final)（2026-10-27、確認日 2026-12-04）
- [Joint statement on transition to post-quantum cryptography](https://openai.com/index/joint-statement-post-quantum-cryptography/)（2026-12-02、確認日 2026-12-04）

[^nsa]: [NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
[^nist]: [NIST Statement on Implications of Recent Research on Cryptographic Security](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security)
[^joint]: [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)
[^uk]: [NCSC advises urgent action on migration to post-quantum cryptography](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography)
[^au]: [ASD, Acting now on post-quantum cryptography](https://www.cyber.gov.au/blog/acting-now-on-post-quantum-cryptography)
[^ir]: [NIST IR 8547, Transition to Post-Quantum Cryptography Standards (Final)](https://csrc.nist.gov/pubs/ir/8547/final)
[^openai]: [Joint statement on transition to post-quantum cryptography](https://openai.com/index/joint-statement-post-quantum-cryptography/)
[^joint5]: [OpenAI / Anthropic joint statement on recent advances in cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography/)
[^ukcto]: [NCSC statement on recent post-quantum cryptography research](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)
[^agility]: [NCSC, Cryptographic agility: part of your PQC migration](https://www.ncsc.gov.uk/blogs/cryptographic-agility-part-of-your-pqc-migration)
[^aws]: [AWS公式発表](https://aws.amazon.com/blogs/security/accelerating-the-adoption-of-post-quantum-cryptography/)
[^google]: [Google公式発表](https://blog.google/innovation-and-ai/technology/safety-security/post-quantum-cryptography-statement/)

[^ms18]: [Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2026/12/18/accelerating-the-transition-to-stronger-cryptography/)
[^ms18news]: [Microsoft Responds](https://news.microsoft.com/microsoft-responds/2026/12/18/microsoft-responds-to-ai-advances-with-an-accelerated-post-quantum-cryptography-timeline/)
[^uscc21]: [USCC公式報告ページ](https://www.uscc.gov/research/threats-americas-encrypted-data-china-ai-and-quantum-computing)
[^usccbrief]: [USCC Issue Brief、印刷ページ4](https://www.uscc.gov/sites/default/files/2026-12/The_Threats_To_America%27s_Encrypted_Data_China_AI_and_Quantum_Computing.pdf#page=4)
[^digital25]: [デジタル庁公式発表](https://www.digital.go.jp/press/2b413c2c-c76c-4b3c-a3e9-41b22beb1f1d)

[^joint30]: [USG Follow-Up Joint Statement on Post Quantum Cryptography, 2026-12-30](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography)
[^nist30]: [NIST, Accelerating Cryptographic Algorithm Transition Timelines, 2026-12-30](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition)
[^timeline]: [NIST Cryptographic Algorithm Transitions — Timelines](https://csrc.nist.gov/projects/crypto-transitions/timelines)
[^ioscofsa]: [金融庁、IOSCO声明の公表について、2026-12-24](https://www.fsa.go.jp/inter/ios/20261224/20261224.html)
[^fma]: [FMA/OeNB joint letter announcement, 2026-12-22](https://www.fma.gv.at/en/fma-and-oenb-set-out-their-expectations-for-financial-undertakings-preparing-for-the-transition-to-post-quantum-cryptography/)

[^nco25]: [国家サイバー統括室 資料4（2ページ目・検索取得本文）](https://www.cyber.go.jp/pdf/council/cs/n08/08document4.pdf#page=2)
[^ncoreport]: [第8回会合報道資料（1ページ目・検索取得本文）](https://www.cyber.go.jp/pdf/council/cs/n08/08cs_press.pdf#page=1)
[^sama]: [SAMA Rulebook, Circular 482021280, 2026-08-27（公式英訳）](https://rulebook.sama.gov.sa/en/enhancement-operational-resilience-address-quantum-computing-risks)
[^nsa30]: [NSA USG Follow-Up Joint Statement, 2026-12-30](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/)
