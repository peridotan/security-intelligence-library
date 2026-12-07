# 編集レビュー：cloudflare-pqc-authentication-migration

採用推奨（人間承認待ち）／Evidence status: pending

製品仕様は公式文書に基づく。独立実機検証なし。MTC・JWT・SSHは対応計画と既存実装を区別。

| ID | 主張 | 分類 | 検証 | 根拠 |
|---|---|---|---|---|
| C01 | Cloudflareが12月3日に全面移行目標を2029年から2027年に変更すると発表した。 | source_fact | verified | [冒頭・This is our new timeline](https://blog.cloudflare.com/project-quantum-leap/) |
| C02 | 2026年末、2027年Q1末・Q2末・年末のマイルストーンを発表した。 | source_fact | verified | [This is our new timeline](https://blog.cloudflare.com/project-quantum-leap/) |
| C03 | ブラウザー由来接続の73%はPQC暗号化だが従来型証明書による認証を使うとCloudflareは報告した。 | source_claim | verified | [In 2019, we began the migration of TLS](https://blog.cloudflare.com/project-quantum-leap/) |
| C04 | オリジン接続、Tunnel、Cloudflare One、SSHは対応範囲が異なると説明している。 | source_claim | verified | [How you can use Cloudflare to make the post-quantum transition](https://blog.cloudflare.com/project-quantum-leap/) |
| C05 | 通信区間と鍵共有・認証の対応を分けて管理する。 | library_assessment | not_applicable | ネットワークの一部が対応しても他区間と署名検証側に依存するため。 |
| C06 | Cloudflareは対応オリジン接続にX25519MLKEM768とAOP/COTS経由ML-DSA認証をサポートすると説明している。 | source_claim | verified | [冒頭／Post-quantum signatures](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) |
| C07 | Cloudflare Tunnelの当該経路はPQC鍵共有を使用するがPQC署名認証は未対応と説明されている。 | source_claim | verified | [冒頭第2段落（Cloudflare Tunnel）](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) |
| C08 | 検証側が従来型証明書を受け入れる場合はダウングレードのリスクがあると説明されている。 | source_claim | verified | [Avoid downgrades](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) |

Draft SHA-256: 15077b7a3ce51bf0e0e9760e12870f303e5e496274ba16e324cb53d1b6f7ca68
Evidence SHA-256: cc0a74277c78ab1acef0322686915bb4a91615b28763d7dbe7d59630c1b47858

承認記録ではない。
