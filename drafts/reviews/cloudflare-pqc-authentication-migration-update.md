# SIL-20261215-01　PQCは通信の暗号化から認証基盤へ ― Cloudflareの2027年全面移行計画

- P1 / update-existing / docs/identity-security/cloudflare-pqc-authentication-migration.md
- Identity Security / PQC / Crypto Agility、Identity Security
- #88 / run 49266411531（watch、未マージ）。2026-12-15に依頼者が個別採用。自動昇格なし。
- 採用理由・人間の確認点　#87公開分の認証移行計画に具体的な期限が加わった。CAの階層、各社の対象、同日の別義務を照合。旧C01–C08保持。
- drafts/evidence/cloudflare-pqc-authentication-migration-update.json / C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15 / needs_review 0、unsupported 0。人間の承認は未実施。

| ID | 分類 | 主張 | 根拠・理由 |
|---|---|---|---|
| C01 | source_fact | Cloudflareが12月3日に全面移行目標を2029年から2027年に変更すると発表した。 | [冒頭・This is our new timeline](https://blog.cloudflare.com/project-quantum-leap/) |
| C02 | source_fact | 2026年末、2027年Q1末・Q2末・年末のマイルストーンを発表した。 | [This is our new timeline](https://blog.cloudflare.com/project-quantum-leap/) |
| C03 | source_claim | ブラウザー由来接続の73%はPQC暗号化だが従来型証明書による認証を使うとCloudflareは報告した。 | [In 2019, we began the migration of TLS](https://blog.cloudflare.com/project-quantum-leap/) |
| C04 | source_claim | オリジン接続、Tunnel、Cloudflare One、SSHは対応範囲が異なると説明している。 | [How you can use Cloudflare to make the post-quantum transition](https://blog.cloudflare.com/project-quantum-leap/) |
| C05 | library_assessment | 通信区間と鍵共有・認証の対応を分けて管理する。 | ネットワークの一部が対応しても他区間と署名検証側に依存するため。 |
| C06 | source_claim | Cloudflareは対応オリジン接続にX25519MLKEM768とAOP/COTS経由ML-DSA認証をサポートすると説明している。 | [冒頭／Post-quantum signatures](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) |
| C07 | source_claim | Cloudflare Tunnelの当該経路はPQC鍵共有を使用するがPQC署名認証は未対応と説明されている。 | [冒頭第2段落（Cloudflare Tunnel）](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) |
| C08 | source_claim | 検証側が従来型証明書を受け入れる場合はダウングレードのリスクがあると説明されている。 | [Avoid downgrades](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) |
| C09 | source_claim | 1月15日は管理分の目標。リーフも自主更新。自前は2月23日より前。P-384は暫定策。 | [visitor-to-Cloudflare / reissued early](https://blog.cloudflare.com/pq-your-domain/) |
| C10 | source_fact | GTSのR3・R4と中間CAの鍵種は異なり、3月15日までにP-256中間CAを失効予定。発行停止の可能性。 | [Page summary / ECDSA issuing CAs and keys](https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults) |
| C11 | source_fact | WindowsのP-256ルート信頼解除は2月23日の計画。 | [December 4, 2026 / removal implementation timeline](https://github.com/TrustedRootProgram/Program-Requirements/blob/main/Announcements.md) |
| C12 | source_fact | EdgeとWebView2は3月15日までにP-256 CA経路を拒否予定。 | [冒頭とsite certificateの説明](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/) |
| C13 | source_fact | Chromeは3月15日UTCからRoot Store対象のTLSサーバー経路の全CAを検査予定。164以降を想定。 | [冒頭 Due to the increasing urgency](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o) |
| C14 | source_fact | Appleは1月15日から署名制限、3月15日に全信頼用途で該当CAを遮断。 | [v2.1 §1.7.1](https://github.com/apple/apple-root-program/blob/main/policy.md) |
| C15 | library_assessment | 取引先経路も試験する。 | 中間CAの変更で期限前に検証が失敗し得るため。 |
