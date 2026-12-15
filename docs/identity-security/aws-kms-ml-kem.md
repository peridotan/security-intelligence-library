---
title: AWS KMSのML-KEM対応 ― RSA暗号化からの移行で変わるデータ形式と鍵管理
date: 2026-12-15
updated: 2026-12-15
reviewed: 2026-12-15
review_status: Current
source_period: 2026-12
description: AWS KMSでの鍵確立とアプリ側の認証付き暗号の役割を分け、既存データの移行と鍵の世代管理を整理する。
category: Identity Security
collections:
- identity-security
- risk-management
topics:
- PQC / Crypto Agility
tags:
- AWS KMS
- ML-KEM
- RSA
- PQ-HPKE
- PQC
audience:
- Executive
- CISO
management_impact: High
impact_types:
- Cryptography
- Technology Lifecycle
urgency: Near-term
evidence: Mixed
status: published
pptx: ''
media_rights: none
---

# AWS KMSのML-KEM対応 ― RSA暗号化からの移行で変わるデータ形式と鍵管理

<div class="sil-article-meta">
  <div class="sil-meta-item"><span class="sil-meta-label">Published</span><span class="sil-meta-value">2026-12-15</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Source Period</span><span class="sil-meta-value">December 2026</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Updated</span><span class="sil-meta-value">2026-12-15</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Last Reviewed</span><span class="sil-meta-value">2026-12-15</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Review Status</span><span class="sil-review-current">Current</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Category</span><span class="sil-meta-value">Identity Security</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Topics</span><span class="sil-meta-value">PQC / Crypto Agility</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Audience</span><span class="sil-meta-value">Executive / CISO</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Impact Areas</span><span class="sil-meta-value">Cryptography / Technology Lifecycle</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Management Impact</span><span class="sil-impact-high">High</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Urgency</span><span class="sil-meta-value">Near-term</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Evidence</span><span class="sil-meta-value">Mixed</span></div>
</div>

<div class="sil-executive-summary" markdown>

## Executive Summary

AWSは、AWS Key Management Service（KMS）で耐量子方式のML-KEMを使い、送受信者が共有秘密を確立する仕組みを提供しています。RSAで保護していた任意のデータをそのままML-KEMに渡すことはできません。データ本体の暗号化と改ざん検証は別の処理です。[^aws]

**Libraryの評価**　移行費用を左右するのは、旧形式を読める期間と受信側の改修範囲です。長期保存する機密データから、復号・再暗号化・復元試験の責任者を決めることを推奨します。

</div>

## なぜ今なのか

AWSは、現在収集した暗号文を将来解読するリスクを挙げています。第三者が保管済みのRSA暗号文には、自社側で後から再暗号化しても効果が及びません。[^aws]

## 何が起きているのか

### 送信側と受信側の処理

RSA暗号化では送信側が選んだ短い秘密情報を公開鍵で保護できます。ML-KEMでは送信側が受信者の公開鍵でカプセル化し、新たな共有秘密と、相手に渡すカプセル化データ（enc）を得ます。KMSの `Encapsulate` または公開鍵を取得したローカル処理が使えます。受信側は秘密鍵をKMS内に置いたまま `Decapsulate` にencを渡し、共有秘密を得ます。[^jp]

AWSのPQ-HPKE例では、アプリが共有秘密から鍵とノンスを導出し、AES-GCMで平文を保護します。送るのはencと認証付き暗号文です。所定の長さのencが改変されても、カプセル化解除は別の値を返して成功し得ます。受信側は認証タグの検証に成功してから平文を使います。[^aws]

### 標準とサービスの境界

ML-KEMはNIST FIPS 203、HPKEの基本仕様はRFC 9180です。両者を組み合わせるAWSの例はIETFの `draft-ietf-hpke-pq-05` に従います。この草案を確定したRFCとして扱うと、後の仕様変更時に復号できなくなるおそれがあります。[^jp][^ietf]

AWSは `ML_KEM_512`、`ML_KEM_768`、`ML_KEM_1024` と用途 `ENCAPSULATE_DECAPSULATE` を提供しています。中国リージョンは対象外です。[^guide] 鍵はKMS生成に限られ、鍵素材のインポート、カスタムキーストア、自動ローテーションは非対応です。複数リージョンでの復元には同一鍵素材を共有するマルチリージョン鍵を利用できます。[^aws]

## 経営インパクト

**Libraryの評価**　鍵の更新と保存データの移行は別々に進みます。新規書き込みを切り替えても、旧バックアップの復元に必要な鍵を失えば業務を再開できません。予算には二つの形式を維持する運用費と委託先との試験費を含めます。

## 日本企業への示唆

取引先から暗号化ファイルを受け取る企業では、送信側のライブラリー更新と自社のKMS権限変更を同日に実施できるとは限りません。先に受信側で両形式を扱えるようにし、取引先ごとに切り替えます。RSA署名の移行は別に管理します。

<div class="sil-action-box" markdown>

## 推奨アクション

1. RSAで直接保護した値と、データ暗号鍵だけをRSAで包んだ記録を分け、移行対象と保存期限を特定します。
2. 暗号文ごとに鍵の世代を識別できるID、暗号スイート、草案の版を記録します。未知の形式や認証失敗時には処理を止めます。
3. AWSが示す復号後のPQ-HPKEによる再暗号化を隔離環境で試し、平文をログに残さず、件数と復元結果を照合します。[^aws]
4. 手動更新では新しい鍵に書き込みを切り替え、旧世代の読み出しと災害復旧を検証してから旧鍵の廃止を判断します。

</div>

## 用語解説

- **KEM** は公開鍵を使って送受信者が共有秘密を確立する仕組みです。
- **HPKE** は鍵の確立、鍵導出、認証付き暗号を組み合わせてデータを保護する方式です。
- **Crypto Agility** は暗号方式や鍵を変更しても、必要なデータを利用し続けられる設計と運用の能力です。

## 関連記事

- [PQCは通信の暗号化から認証基盤へ ― Cloudflareの2027年全面移行計画](cloudflare-pqc-authentication-migration.md)
- [NIST PIVのPQC対応 ― Identity Credentialも「Crypto Agility」が必要になる](pqc-piv-dual-stack.md)

## 参考情報

- [AWS Security Blog — Using ML-KEM keys](https://aws.amazon.com/blogs/security/using-ml-kem-keys-in-aws-kms-to-replace-rsa-encryption/)
- [AWS Japan — ML-KEMキーによるRSA暗号の置き換え](https://aws.amazon.com/jp/blogs/news/using-ml-kem-keys-in-aws-kms-to-replace-rsa-encryption/)
- [IETF — draft-ietf-hpke-pq](https://datatracker.ietf.org/doc/draft-ietf-hpke-pq/)
- [AWS KMS — Post-quantum keys](https://docs.aws.amazon.com/kms/latest/developerguide/pqkeys.html)


[^aws]: [AWS Security Blog — Using ML-KEM keys](https://aws.amazon.com/blogs/security/using-ml-kem-keys-in-aws-kms-to-replace-rsa-encryption/)
[^jp]: [AWS Japan — ML-KEMキーによるRSA暗号の置き換え](https://aws.amazon.com/jp/blogs/news/using-ml-kem-keys-in-aws-kms-to-replace-rsa-encryption/)
[^ietf]: [IETF — draft-ietf-hpke-pq](https://datatracker.ietf.org/doc/draft-ietf-hpke-pq/)
[^guide]: [AWS KMS — Post-quantum keys](https://docs.aws.amazon.com/kms/latest/developerguide/pqkeys.html)
