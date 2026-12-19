# 編集レビュー：pqc-tls-certificate-ecosystem-update

採用推奨（人間承認待ち）／Evidence status: pending

原本の初回公開日とURL、旧本文を保持し11月情報とRFCを追加。Pilot非本番制限。実機検証なし。

| ID | 主張 | 分類 | 検証 | 根拠 |
|---|---|---|---|---|
| C01 | Microsoftは8月27日に適格CA向けML-DSA-87 Pilotを開始した。 | source_fact | verified | [Testing the future certificate ecosystem](https://www.microsoft.com/en-us/security/blog/2026/10/08/post-quantum-authentication-why-organizations-should-start-testing-certificate-ecosystems-now/) |
| C02 | Pilot証明書は公開信頼されず本番用途には使用できない。 | source_fact | verified | [Testing the future certificate ecosystem](https://www.microsoft.com/en-us/security/blog/2026/10/08/post-quantum-authentication-why-organizations-should-start-testing-certificate-ecosystems-now/) |
| C03 | 指定の7月28日更新以降に対応Windows 11の非本番環境で評価できる。 | source_fact | verified | [Expanding end-to-end testing](https://www.microsoft.com/en-us/security/blog/2026/10/08/post-quantum-authentication-why-organizations-should-start-testing-certificate-ecosystems-now/) |
| C04 | Microsoftは10月更新でWindows 11 24H2以降・Windows Server 2025に純粋PQC鍵共有と認証を追加したと説明した。 | source_claim | verified | [冒頭 / The two parts of the TLS transition](https://techcommunity.microsoft.com/blog/microsoft-security-blog/preparing-for-a-post-quantum-future-with-tls-in-windows/4572619) |
| C05 | MicrosoftはAD CSがML-DSA対応済みで、Windows Hello等の移行を進めていると説明した。 | source_claim | verified | [TLS is one step in a broader Windows transition](https://techcommunity.microsoft.com/blog/microsoft-security-blog/preparing-for-a-post-quantum-future-with-tls-in-windows/4572619) |
| C06 | 対応OSであっても実構成で検証しPilot証明書の用途制限を守る。 | library_assessment | not_applicable | OS機能とエコシステム全体の信頼確立は別で、Pilotには用途制限がある。 |
| C07 | RFC 10073は2026年11月のProposed Standardで、X.509 PKI向けML-DSAと従来型署名の複合方式を規定する。 | source_fact | verified | [Abstract / Status of This Memo](https://datatracker.ietf.org/doc/html/rfc10073) |

Draft SHA-256: af5ad3fb4e0783ee74e5986823c635a7e545e8e0a416c446e18df09102b3c2a0
Evidence SHA-256: df7b21e369d84ab342fe2e41663e66c073177f193eb6611e68520b741a5a098a

承認記録ではない。
