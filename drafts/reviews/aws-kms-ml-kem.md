# SIL-20261215-02　AWS KMSのML-KEM対応 ― RSA暗号化からの移行で変わるデータ形式と鍵管理

- P1 / new / docs/identity-security/aws-kms-ml-kem.md
- Identity Security / PQC / Crypto Agility
- #88 / run 49266411531（watch、未マージ）。2026-12-15に依頼者が個別採用。自動昇格なし。
- 採用理由・人間の確認点　既存のTLS記事と異なり保存データの移行設計が必要。草案版、鍵の制約、復元責任を確認。
- drafts/evidence/aws-kms-ml-kem.json / C01, C02, C03, C04, C05, C06, C07, C08 / needs_review 0、unsupported 0。人間の承認は未実施。

| ID | 分類 | 主張 | 根拠・理由 |
|---|---|---|---|
| C01 | source_fact | FIPS 203のML-KEMは共有秘密を確立。送信はKMSまたはローカル、受信はDecapsulate。 | [ML-KEMの説明・AliceとBobの例、表1](https://aws.amazon.com/jp/blogs/news/using-ml-kem-keys-in-aws-kms-to-replace-rsa-encryption/) |
| C02 | source_fact | encの改変時にも解除が成功し得る。例は鍵導出とAES-GCMの認証を併用。 | [Implicit rejection / HPKE seal and open](https://aws.amazon.com/blogs/security/using-ml-kem-keys-in-aws-kms-to-replace-rsa-encryption/) |
| C03 | source_fact | HPKEの耐量子拡張第05版はInternet-Draft。 | [表題・Status of This Memo](https://datatracker.ietf.org/doc/draft-ietf-hpke-pq/) |
| C04 | source_fact | 3仕様と専用用途を提供、中国リージョンは対象外。 | [ML-KEM keys / Step 1](https://docs.aws.amazon.com/kms/latest/developerguide/pqkeys.html) |
| C05 | source_fact | KMS生成のみ。インポート・カスタムストア・自動更新非対応。リージョン間複製可。 | [Considerations for using ML-KEM keys / Origin, Rotation, Multi-Region](https://aws.amazon.com/blogs/security/using-ml-kem-keys-in-aws-kms-to-replace-rsa-encryption/) |
| C06 | source_fact | AWS例は草案05。RSA保護データは復号後再暗号化。収集済み暗号文には遡及しない。 | [Considerations / Standards status, Migrating existing data](https://aws.amazon.com/blogs/security/using-ml-kem-keys-in-aws-kms-to-replace-rsa-encryption/) |
| C07 | source_fact | HPKE基本仕様はRFC 9180。KEM・KDF・AEADの組み合わせ。 | [Hybrid Public Key Encryptionの説明](https://aws.amazon.com/jp/blogs/news/using-ml-kem-keys-in-aws-kms-to-replace-rsa-encryption/) |
| C08 | library_assessment | 旧鍵の廃止前に復元を試験する。 | 保存形式と鍵の世代が復元の可否を左右するため。 |
