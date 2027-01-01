---
title: AI-assisted Intrusion ― 2週間相当の攻撃工程が10時間未満へ
date: 2026-09-08
updated: 2027-01-01
reviewed: 2027-01-01
review_status: Current
source_period: 2026-09
description: Unit 42が2026年9月2日に公開した実侵害対応を基に、Frontier AI Agentが50超のATT&CK Techniqueを10時間未満で横断し、Identity・Source
  Code・CI/CD・Cloud AIへ波及した攻撃を整理する。
category: Cybersecurity / AI-Enabled Threats
collections:
- cybersecurity
- ai-security
- risk-management
topics:
- AI-Enabled Threats
- AI Agent Security
- Security Governance & Risk Management
tags:
- Palo Alto Networks
- Unit 42
- Agentic AI
- Frontier AI
- AI-assisted Intrusion
- CI/CD
- Credential Theft
- Cloud AI
- Machine-speed Attack
audience:
- Executive
- CISO
- SOC
- Incident Response
management_impact: High
impact_types:
- Threat Landscape
- Identity
- DevSecOps
- Cloud Security
urgency: Immediate
evidence: Observed
status: published
pptx: ''
media_rights: none
---

# AI-assisted Intrusion ― 2週間相当の攻撃工程が10時間未満へ

<div class="sil-article-meta">
  <div class="sil-meta-item"><span class="sil-meta-label">Published</span><span class="sil-meta-value">2026-09-08</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Source Period</span><span class="sil-meta-value">September 2026</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Updated</span><span class="sil-meta-value">2027-01-01</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Last Reviewed</span><span class="sil-meta-value">2027-01-01</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Review Status</span><span class="sil-review-current">Current</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Category</span><span class="sil-meta-value">Cybersecurity / AI-Enabled Threats</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Topics</span><span class="sil-meta-value">AI-Enabled Threats / AI Agent Security / Security Governance &amp; Risk Management</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Audience</span><span class="sil-meta-value">Executive / CISO / SOC / Incident Response</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Impact Areas</span><span class="sil-meta-value">Threat Landscape / Identity / DevSecOps / Cloud Security</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Management Impact</span><span class="sil-impact-high">High</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Urgency</span><span class="sil-meta-value">Immediate</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Evidence</span><span class="sil-meta-value">Observed</span></div>
</div>

<div class="sil-executive-summary" markdown>

## Executive Summary

Unit 42は2026年9月2日、Human AttackerがFrontier AI Modelと攻撃特化型Agentic AI Frameworkを利用した**実際のEnterprise Intrusion**へのIncident Responseを公開しました。Unit 42によれば、通常Human Operatorなら約2週間かかる規模の活動が**10時間未満**に圧縮され、50を超えるMITRE ATT&CK Techniqueが使われました。[^source]

重要な訂正があります。Unit 42は9月3日に記事を更新し、この事例を**Ransomware AttackではなくIntrusion**と明確化しました。本LibraryでもRansomware事例としては扱いません。

また、AI利用については攻撃者自身がNegotiation時にFrontier Model / Agentic Frameworkの利用を述べており、Unit 42はそれと整合するAgentic Operationを調査しています。したがって「完全無人Attack」と断定するのではなく、**Humanが目的・重要判断を担い、AI AgentがTactical Executionを高速並列化した事例**として整理します。

12月のJPCERT/CCとMicrosoftの別調査は、初動での証拠保全と修正後の侵害確認の重要性を示します。以下では9月の事例と分けて扱います。[^jpc][^ms]

</div>

## なぜ今なのか

これまでAI-enabled Attackの議論には、Lab EvaluationやPoCが多く含まれていました。この事例はIncident Responderが実環境で調査したCase Studyであり、AI AgentがAttack SpeedとParallelismをどう変えるかを見る材料になります。

## 何が起きているのか

### Unit 42が観測した攻撃工程

- Internal Architecture / MicroserviceのMapping
- Source Repositoryの探索
- Hard-coded Token / Password等のCredential探索
- Root Credentialの取得
- Unauthorized CI/CD Build
- Cloud AI InfrastructureのKey取得
- Infrastructure-as-CodeへのBackdoor Attempt
- 被害組織のAI ServiceをPost-compromise Infrastructureとして利用

Unit 42は、Novel Zero-dayや特別に高度なTradecraftではなく、**Operational Efficiency**がこの事例の特徴だったとしています。

### 12月の別調査で見えた初動の時間差

**JPCERT/CCの観測**　12月14日の中間報告では、AIを使って判断と操作を繰り返す攻撃用フレームワーク（AOF）の悪用を受け、民間のセキュリティ組織や分析者と攻撃基盤を追跡しています。あるサーバーではARTEXの稼働を確認しました。別の中継サーバーとみられる例では同種のツールを直接確認していません。基盤ごとの観測と推定を分ける必要があります。[^jpc]

同報告によると、攻撃サーバーが2～3日で活動を停止する例があり、被害組織が1～2日で気づいても当局への報告時には追跡が難しくなる場合があります。JPCERT/CCは標的候補への連絡と情報提供の呼びかけも行っています。これは全事案に共通する所要時間ではありません。[^jpc]

**Microsoftの観測**　同社はASP.NETの脆弱性を悪用した多数の攻撃でARTEXを確認し、秘密情報が持ち出された場合は修正後も再侵入され得ると指摘しています。別途言及したIISの事案全体にこの観測を広げることはできません。[^ms]

**Libraryの評価**　9月のUnit 42の「10時間未満」は一つの侵害における活動時間です。12月の基盤の稼働期間とは測定対象が異なり、三者が同一の攻撃者や事件を扱った根拠もありません。

官民連携では、当局への報告と専門機関への技術情報の共有を並行できるようにします。SOCは初報時点の時刻・認証履歴・アプリの記録を保全し、CSIRTは個人情報や秘密を除いた共有範囲を決め、JPCERT/CCや委託先との窓口を一本化します。復旧判定には修正の適用に加え、漏えいの疑いがある鍵の交換、セッションの失効、再侵入の有無の確認を含めます。

## 2026年12月の追加知見：国内実悪用とクラウド防御

JPCERT/CCは12月22日、.NET Frameworkの脆弱性（CVE-2026-142748）の実悪用を国内組織でも確認し、AIエージェントを使う攻撃を観測したと公表した。ある事例では調査から攻撃終了まで5時間未満だったと報告しているが、復元時系列は攻撃側サーバーに残ったファイルの時刻に基づき、各ファイルが使われたかは未確定である。すべての事案に同じ時間を適用しない。[^jpcdec]

AWSは12月18日の報告で、既知の手口でもAIによる速度・継続性が増し、公開された資格情報、設定不備、未修正のソフトウェア等が問題になったと説明する。攻撃ツール名だけで検知するのではなく、公開面と資格情報の管理、複数の観測シグナルの相関、初動の迅速化を優先する。Microsoftの12月30日報告も、露出の有無、侵害の確認、再侵入防止を別の判断としている。[^awsdec][^msdec]

**Libraryの判断**：パッチ適用には検証時間が必要である一方、侵害の確認・ログ保全・隔離判断は別の工程として並行する。防御の速度と事業継続を両立するため、緊急変更の基準・責任者・切り戻しを平時に定める。

[^jpcdec]: [JPCERT/CC 12/22、Attacks Targeting Organizations in Japan / Case Study](https://blogs.jpcert.or.jp/en/2026/12/ai_using_nemesiis.html)
[^awsdec]: [AWS 12/18、Four things defenders should know](https://aws.amazon.com/blogs/security/how-to-detect-and-defend-against-artex-ai-agent-activity-in-your-aws-environment/)
[^msdec]: [Microsoft 12/30、導入部](https://www.microsoft.com/en-us/security/blog/2026/12/30/turning-threat-intelligence-into-action-strengthening-defenses-against-emerging-ai-powered-attacks/)

## 経営インパクト

| 観点 | 経営上の意味 |
| --- | --- |
| Response Time | 日単位のEscalation / Ticket Relayでは間に合わない可能性 |
| Identity | Credential発見から利用までの時間が短縮 |
| DevSecOps | Source Repo / CI/CD / IaCがAttack Chainへ組み込まれる |
| Cloud / AI | AI EndpointやAPI Key自体がPost-compromise Resourceになる |
| SOC | ParallelなAgent Loopを横断的に相関する必要 |

## 日本企業への示唆

「AI攻撃だから新しい製品が必要」というより、Identity、Source Code、CI/CD、Cloud、AI Platformを別々のTeamで守る構造が弱点になります。High-confidence Compromise時には複数Control Planeを同時にContainする設計が必要です。

<div class="sil-action-box" markdown>

## 推奨アクション

1. Credential Revoke / OAuth Session Termination / Cloud Isolationを同時実行できるPlaybookを作る
2. CI/CDのBranch ProtectionとMulti-party Reviewを強制する
3. Source Repo内のHard-coded Secretを継続検出する
4. AI Endpoint / MCP Gateway / API KeyをCore InfrastructureとしてInventory化する
5. Bursty API、並列Authentication、401→200の高速反復等をHuntする
6. Incident Exerciseを「10時間未満」のAttack Timelineで実施する

</div>

## 確認済み事実と解釈を分ける

**確認された内容**は、Unit 42が実侵害を調査し、10時間未満、50超ATT&CK Technique、Source Repo / Credential / CI/CD / Cloud AIまでの活動を報告したことです。

**慎重に扱うべき点**は、Frontier AI利用の一部がThreat Actorの説明に依存することと、1事例を「今後すべての攻撃が自律化する証拠」と一般化できないことです。

## 用語解説

**Agentic Attack Loop**  
AI Agentが状況を観測し、次のActionを判断・実行し、結果を再評価して次のStepを計画する反復型Operation。

## 関連記事

- [AI as Tradecraft ― 攻撃者は「自律攻撃」より先にAIを日常の攻撃運用へ組み込んだ](ai-as-tradecraft-march-2026.md)
- [AI Infrastructureが攻撃対象へ ― LiteLLM・RAGFlow・Kestraが示すControl Plane Risk](../ai-security/ai-infrastructure-control-plane-attacks.md)

## 参考情報

- [JPCERT/CC — Lessons from Tracking Attack Infrastructure](https://blogs.jpcert.or.jp/en/2026/12/midterm_report_aof_attacks_en.html)
- [Microsoft — Beyond patching](https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/)

- [Unit 42, An AI-Assisted Cyber Attack: Inside a Unit 42 Investigation (2026-09-02, updated 2026-09-04)](https://unit42.paloaltonetworks.com/ai-assisted-cyber-attack-inside-a-unit-42-investigation/)

[^source]: [Unit 42, An AI-Assisted Cyber Attack (2026-09-02)](https://unit42.paloaltonetworks.com/ai-assisted-cyber-attack-inside-a-unit-42-investigation/)


[^jpc]: [JPCERT/CC — Lessons from Tracking Attack Infrastructure](https://blogs.jpcert.or.jp/en/2026/12/midterm_report_aof_attacks_en.html)
[^ms]: [Microsoft — Beyond patching](https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/)
