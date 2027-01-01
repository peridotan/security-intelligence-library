---
title: ITSM連携資格情報の侵害 ― Storm-3429から考えるアプリケーションIdentityと供給網リスク
date: '2027-01-01'
updated: 2027-01-01
reviewed: 2027-01-01
review_status: Current
source_period: 2026-12
description: Ivanti ITSM連携資格情報の侵害について、顧客テナントにおけるアプリの権限・失効・証拠保全を整理する。
category: Identity Security
collections:
- identity-security
- risk-management
topics:
- Identity Security
- Third-party Risk / C-SCRM
tags:
- ITSM
- NHI
- Service Principal
- Entra ID
- Supply Chain
audience:
- CISO
- IAM
- SOC
- Executive
management_impact: High
impact_types:
- Identity
- Operational Security
- Third-party Risk
urgency: Near-term
evidence: Mixed
status: published
pptx: ''
media_rights: none
---

# ITSM連携資格情報の侵害 ― Storm-3429から考えるアプリケーションIdentityと供給網リスク

<div class="sil-article-meta">
  <div class="sil-meta-item"><span class="sil-meta-label">Published</span><span class="sil-meta-value">2027-01-01</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Source Period</span><span class="sil-meta-value">December 2026</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Updated</span><span class="sil-meta-value">2027-01-01</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Last Reviewed</span><span class="sil-meta-value">2027-01-01</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Review Status</span><span class="sil-review-current">Current</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Category</span><span class="sil-meta-value">Identity Security</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Topics</span><span class="sil-meta-value">Identity Security / Third-party Risk / C-SCRM</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Audience</span><span class="sil-meta-value">CISO / IAM / SOC / Executive</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Impact Areas</span><span class="sil-meta-value">Identity / Operational Security / Third-party Risk</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Management Impact</span><span class="sil-impact-high">High</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Urgency</span><span class="sil-meta-value">Near-term</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Evidence</span><span class="sil-meta-value">Mixed</span></div>
</div>

<div class="sil-executive-summary" markdown>

## Executive Summary

Microsoftは12月22日、Ivanti ITSMとのアプリ連携に用いる資格情報を悪用したとする調査を公表した。アプリケーションの権限でクラウド資産や情報にアクセスした事例を報告している。人向けMFAの対策だけでは、委託先に預けたアプリ用資格情報を統制できない。接続の停止、資格情報の更新、侵害範囲の調査を、自組織の責任として設計する必要がある。

</div>

## なぜ今なのか

ITSMは問い合わせや運用を支援するが、他のシステムに対する権限や資格情報も取り扱う場合がある。自社のID基盤に作成したアプリと事業者側のサービスの責任を混同すると、外部サービスが復旧した後も自社側の信頼関係が危険なまま残り得る。

## 何が起きているのか

Microsoftによれば、Ivantiが顧客から受け取った資格情報を保管するデータベースへのアクセスを確認したことを受け、調査が行われた。MicrosoftはStorm-3429として追跡し、AOF（AIエージェントによる攻撃自動化の仕組み）の利用を評価している。これを独立に確定された攻撃帰属とはみなさない。

同社は、影響を受けたテナントの一部で、アプリの権限に応じたGraph経由の情報へのアクセス、追加の不正な資格情報などを観測したと報告した。顧客自身が登録した連携アプリの資格情報を、Ivantiが顧客に代わって無効化・更新できない場合がある。12月30日の追加説明は、露出・侵害・再侵入防止を分けて評価するよう促している。[^ms][^ms30]

Ivanti公式告知は検索取得本文で照合したが、直接取得したページでは詳細本文が表示されなかった。影響範囲や最新の復旧状況を全契約・全顧客に一般化しない。[^iva]

## 経営インパクト

| リスク | 管理上の判断 |
|---|---|
| 委託先からの資格情報露出 | 事業者の告知と並行して自社の接続を棚卸し |
| サービス停止 | 代替運用、利用部門・契約責任者との調整 |
| 権限の残存 | 失効だけでなく不明な追加資格情報と不要権限を確認 |
| 侵害範囲 | ログ保全、関係システムの調査、報告要否の判断 |

## 日本企業への示唆

委託先の管理策だけでなく、自社テナント側で連携用Identityの所有者、許可範囲、緊急停止権限を定める。これは特定製品の否定ではなく、ITSMやSaaS連携全般の責任分担に関するLibraryの分析である。

## 推奨アクション

1. ITSMと外部SaaSのアプリ連携、サービス所有者、保存先、権限を確認。
2. 侵害が疑われる接続について、業務影響を評価し停止・失効・代替手段を判断。
3. 認証・クラウド操作ログを保全し、不正な権限や追加資格情報の有無を確認。
4. 権限の必要性を再評価してから復旧し、契約上の通知・調査・復旧分担を明記する。

## 用語解説

**Service Principal**：テナント内でアプリを識別し、アクセス権限を管理するための主体。

## 関連記事

- [AI Agent Identity / NHI ― AI Agentを「操作主体」として統制する](ai-agent-identity-nhi.md)
- [ShinyHunters型SaaS Data Theft ― VishingでSSOを奪い、Cloud Dataを直接盗む](shinyhunters-saas-data-theft.md)

## 参考情報

- [Microsoft Security Blog 12/22](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)
- [Microsoft Security Blog 12/30](https://www.microsoft.com/en-us/security/blog/2026/12/30/turning-threat-intelligence-into-action-strengthening-defenses-against-emerging-ai-powered-attacks/)
- [Ivanti公式告知](https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US)

[^ms]: [Microsoft、Attack chain overview、Mitigation and protection guidance](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)
[^ms30]: [Microsoft、What we’re seeing / Determine whether Storm-3429 reached your tenant](https://www.microsoft.com/en-us/security/blog/2026/12/30/turning-threat-intelligence-into-action-strengthening-defenses-against-emerging-ai-powered-attacks/)
[^iva]: [Ivanti IT Service Management Security Incident（公式検索本文）](https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US)

