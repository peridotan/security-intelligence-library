---
title: PQCは通信の暗号化から認証基盤へ ― Cloudflareの2027年全面移行計画
date: 2026-12-07
updated: 2027-01-02
reviewed: 2027-01-02
review_status: Current
source_period: 2026-12
description: Cloudflareの移行目標、OpenSSHの複合署名、AccessのJWT Betaを通じ鍵共有と認証の移行を分析する。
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
  <div class="sil-meta-item"><span class="sil-meta-label">Updated</span><span class="sil-meta-value">2027-01-02</span></div>
  <div class="sil-meta-item"><span class="sil-meta-label">Last Reviewed</span><span class="sil-meta-value">2027-01-02</span></div>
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

2027年初めには、証明書の有効期限より先にCAへの信頼が失われる場合があります。Cloudflare管理分と自社持ち込み分で再発行の担当と期限が異なります。[^domain]

12月28日のOpenSSH 10.7は複合署名を拡充し、12月30日のCloudflare AccessはML-DSA-44によるアプリケーションJWT署名のBetaを提供しました。署名側の対応だけでなく検証側と既存運用の変更が必要です。[^ssh107][^cfjwt][^cfvalidate]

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

### 2027年1月2日追補：SSL.comのP-256 CA移行と再発行の遅延

Mozilla Bugzilla #2104147は、Chrome Root Programが開始した情報共有スレッドであり、インシデント報告ではありません。SSL.comの説明では、Cloudflareとの提携に使用する4つのP-256中間CAを既存のP-384階層の下にある4つのP-384発行CAに切り替え、2026年12月18日に旧CAからの新規発行を停止しました。[^sslca]

一方、2027年3月15日を超えて有効な対象証明書について、SSL.comは当初の2026年末までの再発行完了目標を2027年1月末へ変更しました。12月28日00:00 UTC時点の報告では、旧CA 4とCA 3にそれぞれ779,135件と238,724件、合計1,017,859件の有効かつ未失効の証明書（3月15日を超えて有効）が残っていました。この数は影響サイト数、未配備件数、障害件数ではありません。集計取得時刻の差も報告されています。[^sslca]

| 確認項目 | SSL.comの報告・予定 |
|---|---|
| 新規発行・更新経路の切替 | 2026年12月18日に完了と報告 |
| 旧CA 1・2の失効 | 2026年末目標。12月28日報告で完了の確証なし |
| 3月15日を超えて有効な証明書の再発行 | 2027年1月末目標へ延期 |
| 旧CA 3・4の失効・CCADB更新 | 最後の対象証明書の置換後、2027年2月末〜3月初旬予定 |

SSL.comは新しい中間CAからの発行件数を2026年12月23日14:45 UTC時点で1,343,878件と報告しましたが、実際の配備状況や個々の置換必要性は直接把握していないと説明しています。新規発行数を旧証明書の置換・配備完了数とみなすことはできません。[^sslca]

**Libraryの評価：** これはSSL.comとCloudflareの特定CA階層の進捗であり、Cloudflare全体の1月15日目標変更や3月15日のブラウザー信頼変更の延期を示すものではありません。P-384は従来の楕円曲線暗号でありPQC署名ではありません。利用企業は管理証明書と持込証明書・オリジンを区別し、再発行後に実配備されたチェーン、中間CAの固定依存、各クライアントの検証結果を確認します。1月末までの再発行進捗と旧CA失効・CCADB更新を追跡し、未完了の場合は個別に代替チェーンと切替計画を確保します。実際の信頼失敗・配備完了は未確認です。

### 12月28日：OpenSSH 10.7による署名の移行

OpenSSH 10.7は、ML-DSA-87とECDSA P-384の複合署名および証明書（`ssh-mldsa87-p384` / `ssh-mldsa87-p384-cert`）を追加しました。既存のML-DSA-44とEd25519の複合方式と併せ、既定の公開鍵署名アルゴリズムの選好順でPQC複合方式を優先します。一方、新規鍵生成の既定値はEd25519からECDSA P-384へ変更されました。P-384単独はPQCではありません。ES384のFIDO/U2F鍵対応もPQC認証器の普及までの暫定策です。[^ssh107]

リリースノートが参照するIETF草案は-01であり、12月23日の-04とは版を分けます。草案-04は両方の構成要素の署名検証を要求します。RFC確定や異なる版・実装間の相互運用性を示すものではありません。[^ssh107][^sshdraft]

Libraryの評価：鍵共有、ホスト認証、ユーザー認証を別々に管理し、利用可能な方式の追加と既存鍵の移行・実際のネゴシエーションを混同しないことが重要です。クライアント、サーバー、CA、踏み台、鍵管理、ログ監視で相互運用性を試験します。

### 12月30日：Cloudflare Access のML-DSA-44 JWT署名（Beta）

Cloudflare Accessはオリジンに渡すアプリケーションJWTについてML-DSA-44署名をBetaとして提供しました。アプリケーション単位で選択し、既定はRS256のままです。Cloudflare TunnelのProtect with Accessで検証するcloudflaredはML-DSA-44に未対応なので、その構成ではRS256を維持します。このBetaは単一のML-DSA署名であり、SSHの複合署名やTLSのハイブリッド鍵共有とは別物です。[^cfjwt][^cfvalidate]

IETF RFC 9964はJOSE/COSEのML-DSAを規定するStandards Track（Proposed Standard）です。規格が存在することと製品のBeta・一般提供・全検証ライブラリ対応は別です。ML-DSA-44の生署名は2,420バイトで、JWTエンコードやクレームを含む実際のサイズはさらに構成に依存します。[^rfc9964]

| 確認対象 | 確認・試験内容 |
|---|---|
| 検証実装 | 独立したML-DSA-44対応ライブラリ、許容方式、issuer・audience・期限等の検証を確認 |
| 公開鍵 | 新しいJWKS `/cdn-cgi/access/keys` でkidを照合。旧 `/cdn-cgi/access/certs` はRS256のみ |
| 鍵管理・切り戻し | アカウントで一度作成したPQC鍵は削除不可。アプリ単位でRS256へ復帰可能だが、設定更新が全体置換である点に注意 |
| サイズ・認可 | Cookie・HTTPヘッダー制限、グループ・OIDC/SAMLの任意クレーム欠落を試験。groups欠落を所属なしと判定しない。必要時はユーザー情報エンドポイントで補完 |
| 運用判断 | 検証側の準備が整うまで既定のRS256を維持し、限定アプリから試験する |

製品仕様は公式検証文書によります。試験項目はLibraryの評価であり、実環境での動作・性能測定済みとはみなしません。[^cfvalidate]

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
6. JWTのクレーム欠落、署名検証、切り戻し、SSH鍵・証明書更新を別々に検証する。

</div>

## 用語解説

**Merkle Tree Certificates（MTC）**：Merkle treeを用いる証明書の構成方式。現時点の計画を既存公開WebPKIの全面対応と混同しない。

**JWT**：JSON形式のクレームを運ぶトークン。署名付きJWTでは検証側のアルゴリズム対応も必要。

## 関連記事

- [PQC移行の加速：米国政府・NISTの方針変更](../regulation/pqc-migration-acceleration-government.md)

- [PQC認証の準備は証明書エコシステムから ― Microsoft TLS Pilotが示す相互運用性の課題](pqc-tls-certificate-ecosystem.md)
- [NIST PIVのPQC対応 ― Identity Credentialも「Crypto Agility」が必要になる](pqc-piv-dual-stack.md)

## 参考情報

- [Mozilla Bugzilla #2104147 — SSL.com P-256 TLS CA移行情報共有](https://bugzilla.mozilla.org/show_bug.cgi?id=2104147)（コメント1〜5、12月28日時点の報告、確認日2027-01-02）

- [OpenSSH 10.7 release notes, 2026-12-28](https://www.openssh.org/releasenotes.html)（確認日 2027-01-01）
- [IETF draft-ietf-sshm-composite-sigs-04, 2026-12-23](https://datatracker.ietf.org/doc/draft-ietf-sshm-composite-sigs/)（確認日 2027-01-01）
- [Cloudflare Access, Post-quantum JWT signing (beta), 2026-12-30](https://developers.cloudflare.com/changelog/post/2026-12-30-access-post-quantum-jwt-signing/)（確認日 2027-01-01）
- [Cloudflare One, Validate JWTs — Post-quantum JWT signing](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/authorization-cookie/validating-json/)（確認日 2027-01-01）
- [IETF RFC 9964 — ML-DSA for JOSE and COSE (Proposed Standard, May 2026)](https://datatracker.ietf.org/doc/rfc9964/)（確認日 2027-01-01）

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

[^ssh107]: [OpenSSH 10.7 release notes, 2026-12-28](https://www.openssh.org/releasenotes.html)
[^sshdraft]: [IETF draft-ietf-sshm-composite-sigs-04, 2026-12-23](https://datatracker.ietf.org/doc/draft-ietf-sshm-composite-sigs/)
[^cfjwt]: [Cloudflare Access, Post-quantum JWT signing (beta), 2026-12-30](https://developers.cloudflare.com/changelog/post/2026-12-30-access-post-quantum-jwt-signing/)
[^cfvalidate]: [Cloudflare One, Validate JWTs — Post-quantum JWT signing](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/authorization-cookie/validating-json/)
[^rfc9964]: [IETF RFC 9964 — ML-DSA for JOSE and COSE (Proposed Standard, May 2026)](https://datatracker.ietf.org/doc/rfc9964/)

[^sslca]: [Mozilla Bugzilla #2104147 — SSL.com P-256 TLS CA移行情報共有](https://bugzilla.mozilla.org/show_bug.cgi?id=2104147)
