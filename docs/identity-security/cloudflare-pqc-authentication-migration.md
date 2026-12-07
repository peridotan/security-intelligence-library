---
title: PQCは通信の暗号化から認証基盤へ ― Cloudflareの2027年全面移行計画
date: 2026-12-07
updated: 2026-12-07
reviewed: 2026-12-07
review_status: Current
source_period: 2026-12
description: Cloudflareの移行目標変更と鍵共有・認証の違いを分析する。
category: Identity Security
collections:
- identity-security
- risk-management
topics:
- PQC / Crypto Agility
- Identity Security
tags:
- Cloudflare
- PQC
- TLS
- PKI
- JWT
- SSH
- MTC
- HNDL
audience:
- Executive
- CISO
- IAM
- PKI
management_impact: High
impact_types:
- Cryptography
- Technology Lifecycle
- Identity
urgency: Near-term
evidence: Mixed
status: published
pptx: ''
media_rights: none
---

# PQCは通信の暗号化から認証基盤へ ― Cloudflareの2027年全面移行計画

<div class="sil-article-meta">
  <div class="sil-meta-item"><span class="sil-meta-label">Published</span><span class="sil-meta-value">2026-12-07</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Source Period</span><span class="sil-meta-value">December 2026</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Updated</span><span class="sil-meta-value">2026-12-07</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Last Reviewed</span><span class="sil-meta-value">2026-12-07</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Review Status</span><span class="sil-review-current">Current</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Category</span><span class="sil-meta-value">Identity Security</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Topics</span><span class="sil-meta-value">PQC / Crypto Agility / Identity Security</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Audience</span><span class="sil-meta-value">Executive / CISO / IAM / PKI</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Impact Areas</span><span class="sil-meta-value">Cryptography / Technology Lifecycle / Identity</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Management Impact</span><span class="sil-impact-high">High</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Urgency</span><span class="sil-meta-value">Near-term</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Evidence</span><span class="sil-meta-value">Mixed</span></div>
</div>

<div class="sil-executive-summary" markdown>

## Executive Summary

Cloudflareは2026年12月3日、全面的なPQC移行の目標年を2029年から2027年へ前倒しすると発表しました。鍵共有による機密性保護だけでなく、証明書やトークンによる認証も対象としています。[^cf]

Libraryの評価では、利用企業は通信経路ごとの対応状況と、IdP、PKI、署名検証側の対応を分けて管理すべきです。

</div>

## なぜ今なのか

暗号化通信の将来解読と、認証・署名偽造のリスクは異なります。前者は過去に収集された通信にも影響し得ます。後者は将来のなりすましや信頼起点の侵害、長期署名の検証に影響します。移行に必要な期間は依存する相手側の対応によっても変わります。

## 何が起きているのか

Cloudflareが示した新しい目標は以下のとおりです。いずれも将来の計画であり、実装完了を示すものではありません。[^cf]

| 目標時期 | 対応内容 |
|---|---|
| 2026年末 | 内部CAなどの主要構成要素 |
| 2027年Q1末 | PQC対応MTC証明書の発行準備 |
| 2027年Q2末 | 内部・顧客向けのJWT、TLS、SSH対応 |
| 2027年末 | 全製品・内部基盤、重要ベンダーへのPQC要求 |

同社はブラウザー由来接続の73%がPQCで暗号化されていると報告していますが、これらは従来型証明書による認証を使用していると説明しています。またオリジンへの接続、Cloudflare Tunnel、Cloudflare One、SSHアクセスはそれぞれ対応範囲が異なります。[^cf]

### 12月4日更新：オリジン接続の実装範囲

公式文書では、対応するTLS 1.3オリジンに対しX25519MLKEM768の鍵共有と、Authenticated Origin Pulls／Custom Origin Trust StoreによるML-DSA認証をサポートすると説明しています。Cloudflare Tunnelは鍵共有に対応していますが署名認証は未対応です。ML-DSAを使うだけでは不十分で、検証側が従来型証明書を受け入れる場合のダウングレードにも注意が必要です。[^origin]

## 経営インパクト

| 領域 | 確認する依存関係 |
|---|---|
| TLS | クライアント、エッジ、オリジンの鍵共有・証明書 |
| PKI | CA、トラストストア、署名検証、失効 |
| JWT | 発行者、検証者、鍵公開、署名方式 |
| SSH | 鍵共有、ホスト認証、クライアント認証 |
| VPN | トンネル鍵共有と端点認証 |
| FIDO2 | 認証器、WebAuthn、署名方式、Credentialの移行 |

この表は企業の調査対象であり、Cloudflareが全項目に対応済みという意味ではありません。

## 日本企業への示唆

クラウド側のPQC対応を、自社システム全体の対応済みと解釈しないことが重要です。OIDC、SAML、JWT、サービス間認証などでは、署名を生成する側と検証する側の両方で互換性と更新手順が必要になります。

<div class="sil-action-box" markdown>

## 推奨アクション

1. 利用サービスの対応区間・方式・提供段階を記録する。
2. 公開PKIと社内PKI、JWT署名、SSH認証を別々に調査する。
3. クライアントやオリジンの対応状況を確認する。
4. 非本番で性能、互換性、失効・更新、切り戻しを試験する。
5. 発表されたマイルストーンの実績を追跡する。

</div>

## 用語解説

**Merkle Tree Certificates（MTC）**：Merkle treeを用いる証明書の構成方式。現時点の計画を既存公開WebPKIの全面対応と混同しない。

**JWT**：JSON形式のクレームを運ぶトークン。署名付きJWTでは検証側のアルゴリズム対応も必要。

## 関連記事

- [PQC認証の準備は証明書エコシステムから ― Microsoft TLS Pilotが示す相互運用性の課題](pqc-tls-certificate-ecosystem.md)
- [NIST PIVのPQC対応 ― Identity Credentialも「Crypto Agility」が必要になる](pqc-piv-dual-stack.md)

## 参考情報

- [Cloudflare, Post-quantum between Cloudflare and origin servers](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/)（2026-12-04更新、確認日 2026-12-07）

- [Cloudflare, Project Quantum Leap: Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap/)（2026-12-03、確認日 2026-12-04）

[^cf]: [Cloudflare, Project Quantum Leap: Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap/)
[^origin]: [Cloudflare, Post-quantum between Cloudflare and origin servers](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/)
