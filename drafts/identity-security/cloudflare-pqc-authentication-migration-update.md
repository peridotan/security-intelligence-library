---
title: PQCは通信の暗号化から認証基盤へ ― Cloudflareの2027年全面移行計画
date: 2026-12-07
updated: 2026-12-15
reviewed: 2026-12-07
review_status: Needs Review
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
status: draft
pptx: ''
media_rights: none
---

# PQCは通信の暗号化から認証基盤へ ― Cloudflareの2027年全面移行計画

<div class="sil-article-meta">
  <div class="sil-meta-item"><span class="sil-meta-label">Published</span><span class="sil-meta-value">2026-12-07</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Source Period</span><span class="sil-meta-value">December 2026</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Updated</span><span class="sil-meta-value">2026-12-15</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Last Reviewed</span><span class="sil-meta-value">2026-12-07</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Review Status</span><span class="sil-review-pending">Needs Review</span></div>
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

2027年初めには、証明書の有効期限より先にCAへの信頼が失われる場合があります。Cloudflare管理分と自社持ち込み分で再発行の担当と期限が異なります。[^domain]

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

### 12月15日更新　有効期限より先に信頼を失う証明書

サーバーを識別するリーフ証明書、その発行を担う中間CA、信頼の起点となるルートCAを分けて確認します。例えばGoogle Trust Services（GTS）のECDSAルートR3・R4はP-384でも、現行のECDSA中間CAはP-256です。ルートだけを調べると影響を見落とします。[^gts]

| 2027年 | 主体 | 対象と予定 |
|---|---|---|
| 1月15日まで | Cloudflare | 利用者からCloudflareまでの同社管理分で、該当チェーンをP-384のCAに切り替え、リーフのP-256鍵も自主的に更新する目標。オリジン側は別管理。[^domain] |
| 1月15日から | Apple | CA運営者がP-256鍵で加入者証明書や事前証明書に署名することを禁止。[^apple] |
| 2月23日 | Windows | Microsoft Trusted Root ProgramのP-256ルートへの信頼を解除する予定。中間CA全般の一律拒否とは範囲が異なります。[^win] |
| 3月15日 0時 UTC | Chrome | Chrome Root Store収録ルートに至るTLSサーバー認証で、ルートまたは中間CAにP-256鍵があれば遮断予定。164以降を想定。[^chrome] |
| 3月15日まで | Edge | P-256のCAを含むサイト証明書の信頼を停止予定。WebView2利用アプリも対象。[^edge] |
| 3月15日 | Apple | 同プログラム内のP-256 CA証明書を全信頼用途で遮断予定。リーフ鍵の種類には依存しません。[^apple] |
| 3月15日まで | GTS | 自社の全P-256中間CAを失効予定。P-384以上の中間CA導入前にECDSA発行を一時停止する可能性があります。[^gts] |

Cloudflareは自前でアップロードした該当チェーンを**2月23日より前**に再発行するか、同社管理へ移すよう案内しています。P-384は従来方式の強度を高める暫定策です。これで耐量子署名への移行が完了するわけではありません。[^domain]

**Libraryの評価**　国内の取引先向けAPIやSSOでは、証明書の残存期間が十分でも接続が止まり得ます。システム責任者はCDNとオリジンごとに発行元・管理者・実際の検証経路を台帳化し、通常更新で選ばれるチェーンを確認してください。中間CAを固定した取引先や組み込みブラウザーでも再発行後のログインを試験し、障害時には検証済みの代替チェーンへ切り替えられるようにします。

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

- [Cloudflare — Ahead of the deadline](https://blog.cloudflare.com/pq-your-domain/)
- [Google Trust Services — Issuing CA Defaults](https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults)
- [Microsoft Trusted Root Program — Announcements](https://github.com/TrustedRootProgram/Program-Requirements/blob/main/Announcements.md)
- [Microsoft Edge — Post-quantum certificate changes](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/)
- [Chrome Root Program — P-256 CA keys](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o)
- [Apple Root Program Policy §1.7.1](https://github.com/apple/apple-root-program/blob/main/policy.md)

- [Cloudflare, Post-quantum between Cloudflare and origin servers](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/)（2026-12-04更新、確認日 2026-12-07）

- [Cloudflare, Project Quantum Leap: Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap/)（2026-12-03、確認日 2026-12-04）

[^cf]: [Cloudflare, Project Quantum Leap: Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap/)
[^origin]: [Cloudflare, Post-quantum between Cloudflare and origin servers](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/)


[^domain]: [Cloudflare — Ahead of the deadline](https://blog.cloudflare.com/pq-your-domain/)
[^gts]: [Google Trust Services — Issuing CA Defaults](https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults)
[^win]: [Microsoft Trusted Root Program — Announcements](https://github.com/TrustedRootProgram/Program-Requirements/blob/main/Announcements.md)
[^edge]: [Microsoft Edge — Post-quantum certificate changes](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/)
[^chrome]: [Chrome Root Program — P-256 CA keys](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o)
[^apple]: [Apple Root Program Policy §1.7.1](https://github.com/apple/apple-root-program/blob/main/policy.md)
