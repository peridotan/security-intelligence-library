# SIL-20261215-03　AI-assisted Intrusion ― 2週間相当の攻撃工程が10時間未満へ

- P1 / update-existing / docs/cybersecurity/ai-assisted-intrusion-10-hours.md
- Cybersecurity / AI-Enabled Threats、AI Agent Security、Security Governance & Risk Management
- #88 / run 49266411531（watch、未マージ）。2026-12-15に依頼者が個別採用。自動昇格なし。
- 採用理由・人間の確認点　侵害速度と初動の関係を既存記事に補足。Unit 42との同一性を推定せず、官民連携の実績と提案を区別。
- drafts/evidence/ai-assisted-intrusion-10-hours-update.json / C01, C02, C03, C04, C05, C06 / needs_review 0、unsupported 0。人間の承認は未実施。

| ID | 分類 | 主張 | 根拠・理由 |
|---|---|---|---|
| C01 | source_claim | Unit 42は人手約2週間相当、10時間未満、50超の技法を報告。AI利用には攻撃者の申告を含み、ランサムウェアという表現を訂正。 | [冒頭・Updates Sept. 3/4](https://unit42.paloaltonetworks.com/ai-assisted-cyber-attack-inside-a-unit-42-investigation/) |
| C02 | source_claim | リポジトリ、認証情報、CI/CD、クラウドAIに活動が及んだ。 | [侵害経緯・CI/CD、cloud AIの記述](https://unit42.paloaltonetworks.com/ai-assisted-cyber-attack-inside-a-unit-42-investigation/) |
| C03 | source_claim | 民間組織と基盤を追跡。ARTEX確認例と中継推定例がある。 | [Response Efforts / Figures 5–6](https://blogs.jpcert.or.jp/en/2026/12/midterm_report_aof_attacks_en.html) |
| C04 | source_claim | 2～3日で活動停止する例と1～2日の認知、当局報告の時間差。標的候補へ連絡。 | [Insights from Tracking and Analyzing Attack Infrastructure / 結語](https://blogs.jpcert.or.jp/en/2026/12/midterm_report_aof_attacks_en.html) |
| C05 | source_claim | MicrosoftはASP.NETの多数の攻撃にARTEXを観測。鍵流出時は修正後も再侵入の懸念。 | [冒頭・ASP.NET and IIS](https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/) |
| C06 | library_assessment | 初報から保全と共有を並行する。 | 基盤の短命化で事後の照合が難しくなるため。 |
