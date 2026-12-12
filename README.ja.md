<div align="center">

<p align="center">
  <a href="https://iteracompute.com/ja/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/iteracompute-wordmark-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/brand/iteracompute-wordmark-light.svg">
      <img alt="IteraCompute" src="assets/brand/iteracompute-wordmark-light.svg" width="260">
    </picture>
  </a>
</p>

# 🛡️ Agent Skills & MCP セキュリティハブ

**毎日更新・2段階セキュリティ監査済み・700+ 件の SHA-256 検証済み AI Agent Skills & MCP サーバーカタログ**

🌐 [English](README.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md)

<!-- CATALOG:STATS:START -->
<p align="center">
  <a href="#catalog-skills"><img src="https://img.shields.io/badge/Agent_Skills-443-087DFF?style=for-the-badge" alt="Agent Skills"></a>
  <a href="#catalog-mcps"><img src="https://img.shields.io/badge/MCP_Servers-276-6366F1?style=for-the-badge" alt="MCP Servers"></a>
  <a href="catalog/index.json"><img src="https://img.shields.io/badge/Total_Audited-719-10B981?style=for-the-badge" alt="Total Audited"></a>
  <a href="SECURITY_FINDINGS.md"><img src="https://img.shields.io/badge/Blocked_Threats-119-DC2626?style=for-the-badge" alt="Blocked Threats"></a>
  <a href="catalog/categories.json"><img src="https://img.shields.io/badge/Sub--Categories-82-F59E0B?style=for-the-badge" alt="Sub-Categories"></a>
  <a href="SECURITY.md"><img src="https://img.shields.io/badge/Security_Gate-Static_%2B_AI_Audit-090D16?style=for-the-badge" alt="Security Audit"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-64748B?style=for-the-badge" alt="MIT License"></a>
</p>

**収録状況**：監査済み Skills `443` 件 · 監査済み MCP Servers `276` 件 · 掲載中サブカテゴリ `82` 件（登録済み細分類 `84` 件・自動拡張対応）
<!-- CATALOG:STATS:END -->

[⚡ 30秒クイックスタート](#quick-start) · [📦 スターターパック](#starter-packs) · [🚨 ブロック済み脅威](SECURITY_FINDINGS.md) · [🍴 チーム用 Fork](#fork-template) · [Agent Skills](#catalog-skills) · [MCP Servers](#catalog-mcps) · [IteraCompute](https://github.com/IteraCompute/.github/blob/main/profile/README.ja.md)

</div>

---

<a id="quick-start"></a>
## ⚡ 30秒クイックスタート

**Claude Code / Cursor / Codex / Antigravity / Windsurf** へ安全に導入できます：

```bash
# 1. クローン不要で監査済み Skill を単体導入
npx skills add IteraCompute/agent-skills-mcp --skill planning-with-files

# 2. ゼロ依存 CLI で検索・SHA-256 検証インストール・パッケージ一括導入
git clone --depth 1 https://github.com/IteraCompute/agent-skills-mcp.git && cd agent-skills-mcp
python -X utf8 scripts/hub.py search mermaid
python -X utf8 scripts/hub.py install-bundle fullstack-engineer --client claude
python -X utf8 scripts/hub.py print-mcp context7-mcp playwright-mcp mcp-mermaid

# 3. 任意の外部 Skill / MCP リポジトリをローカルで無料スキャン
python -X utf8 scripts/security_preflight.py /path/to/any-skill-or-mcp-repo
```

---

<a id="starter-packs"></a>
## 📦 用途別スターターパック（[`catalog/bundles.json`](catalog/bundles.json)）

| パック | 収録 Skills（SHA-256 検証済み） | 収録 MCP（バージョン固定） | 導入コマンド |
| --- | --- | --- | --- |
| 🏗️ **フルスタック開発** | `brainstorming`, `writing-plans`, `test-driven-development`, `systematic-debugging`, `ponytail`, `planning-with-files` | `context7-mcp`, `playwright-mcp`, `github-mcp-server` | `python -X utf8 scripts/hub.py install-bundle fullstack-engineer --client claude` |
| 🎨 **フロントエンド・図解** | `frontend-ui-engineering`, `accessibility-engineering`, `animate`, `stack-diagram`, `drawio-skill` | `mcp-mermaid`, `shadcn-ui-mcp-server`, `chrome-devtools-mcp` | `python -X utf8 scripts/hub.py install-bundle frontend-design-craft --client cursor` |
| 🎬 **動画・モーション・3D** | `claude-motion-design`, `diagram-design` | `claude-video-vision`, `ffmpeg-skill`, `rust-blender-mcp` | `python -X utf8 scripts/hub.py install-bundle video-3d-creator --client claude` |
| 📊 **データ分析・DB・調査** | `sql-queries`, `database-optimizer`, `ab-test-analysis`, `translate-book` | `dbhub-mcp`, `mcp-server-chart`, `tavily-mcp` | `python -X utf8 scripts/hub.py install-bundle data-db-research --client claude` |
| 🛡️ **セキュリティ監査・監視** | `code-review-and-quality`, `blast-radius`, `observability-and-instrumentation`, `offensive-k8s-attacks` | `cve-mcp-server`, `grafana-mcp`, `sonarqube-mcp-server` | `python -X utf8 scripts/hub.py install-bundle security-ops-audit --client claude` |

---

<a id="fork-template"></a>
## 🍴 Fork して活用する（チーム専用レジストリ & PR 申請）

- **🏢 チーム専用ホワイトリスト**：このリポジトリを Fork し、[`profiles/team-allowlist.example.json`](profiles/team-allowlist.example.json) を編集して `scripts/validate_repo.py` で検証済みレジストリを社内運用できます。
- **🚨 115件の脅威ブロック実績**：未開示テレメトリ、起動時リモートツール注入、`curl | sh` などを実データで公開中（[`SECURITY_FINDINGS.md`](SECURITY_FINDINGS.md)）。
- **🤝 自作 Skill / MCP の無料監査 PR**：Fork 後に `python -X utf8 scripts/hub.py new-entry --kind skill --slug <name> --category <cat>` で雛形を作成して PR 提出できます。

---

<a id="catalog-skills"></a>
## 1. Agent Skills（分野別）

<!-- CATALOG:SKILLS:START -->
**細分類ナビゲーション（クリックで移動）：**

[📢 ソーシャルメディア・コンテンツ配信 (`35`)](#skills-social-media-marketing) · [📝 ドキュメント作成・オフィス業務 (`28`)](#skills-document-writing-publishing) · [🛡️ セキュリティ・コンプライアンス監査 (`26`)](#skills-security-compliance-audit) · [🎨 フロントエンド・UI開発 (`25`)](#skills-frontend-ui-design) · [📱 モバイルアプリ開発 (`23`)](#skills-mobile-app-development) · [🏗️ アーキテクチャ設計・計画 (`21`)](#skills-architecture-planning) · [💳 決済・EC・課金基盤 (`17`)](#skills-payment-ecommerce) · [🎬 動画制作・編集 (`16`)](#skills-video-creation) · [🐛 デバッグ・テスト検証 (`15`)](#skills-debugging-testing) · [🔍 コードレビュー・リファクタリング (`14`)](#skills-code-review-refactoring) · [🤖 AI/ML・モデル運用 (`14`)](#skills-ai-ml-model-ops) · [🔎 Web検索・スクレイピング (`13`)](#skills-web-search-scraping) · [📚 ナレッジベース・チーム連携 (`13`)](#skills-knowledge-base-notes) · [🧩 Agent スキル作成・テスト (`13`)](#skills-agent-skill-authoring) · [☁️ DevOps・クラウド基盤 (`12`)](#skills-devops-cloud-infra) · [📈 金融リサーチ・市場分析 (`12`)](#skills-finance-research-quant) · [🔁 エージェントワークフロー・オーケストレーション (`12`)](#skills-agent-workflow-orchestration) · [📣 デジタルマーケティング・運用型広告 (`12`)](#skills-digital-marketing-ads) · [🧭 SEO・AI検索・ASO最適化 (`11`)](#skills-seo-search-marketing) · [🚀 マーケティング・グロース (`9`)](#skills-marketing-growth) · [⚔️ ペネトレーションテスト・レッドチーム (`8`)](#skills-penetration-testing) · [✍️ 創作・小説執筆 (`8`)](#skills-creative-writing-fiction) · [🌐 ブラウザ自動化 (`7`)](#skills-browser-automation) · [🖼️ 画像生成・ビジュアル素材 (`7`)](#skills-image-generation-design) · [🎯 プロダクトマネジメント・戦略 (`7`)](#skills-product-management) · [🗄️ データベース・ストレージ (`6`)](#skills-database-storage) · [🌿 Git・プロジェクト管理 (`6`)](#skills-git-project-management) · [📊 データ分析・可視化 (`5`)](#skills-data-analysis-visualization) · [🧭 プロダクト管理・ディスカバリー (`5`)](#skills-product-management-discovery) · [💡 スタートアップ戦略・事業検証 (`5`)](#skills-startup-business-validation) · [⚙️ バックエンド・API開発 (`4`)](#skills-backend-api-development) · [🧐 批判的思考・事実確認 (`3`)](#skills-critical-thinking-verification) · [📡 監視・オブザーバビリティ (`3`)](#skills-monitoring-observability) · [🏷️ 製品ポジショニング・ブランド・ローンチ (`3`)](#skills-product-marketing-launch) · [💼 事業戦略・オペレーション (`3`)](#skills-business-strategy-ops) · [📐 技術図解・アーキテクチャ可視化 (`3`)](#skills-diagramming-technical-visuals) · [🎓 教育・学習ガイド (`2`)](#skills-education-learning-guides) · [✨ プロンプト設計・評価 (`2`)](#skills-prompt-engineering-evals) · [📈 マーケティング・プロダクト分析 (`2`)](#skills-marketing-analytics) · [🔌 MCP サーバー開発 (`1`)](#skills-mcp-server-development) · [📑 学術研究・論文 (`1`)](#skills-academic-research-papers) · [✅ 個人の生産性・集中支援 (`1`)](#skills-personal-productivity) · [🖥️ OS・システムユーティリティ (`1`)](#skills-os-system-utilities) · [⌨️ CLI・ターミナル開発 (`1`)](#skills-cli-terminal-tooling) · [⚡ システムプログラミング (`1`)](#skills-systems-programming) · [🎒 進路・キャリア助言 (`1`)](#skills-career-education-advising) · [🧠 エージェント記憶・ナレッジグラフ (`1`)](#skills-agent-memory-context) · [🔬 リバースエンジニアリング・バイナリ解析 (`1`)](#skills-reverse-engineering) · [🎮 ゲーム開発・3Dエンジン (`1`)](#skills-game-development) · [🛰️ OSINT・グローバルインテリジェンス (`1`)](#skills-osint-global-intelligence) · [📖 書籍・長文ドキュメント翻訳 (`1`)](#skills-book-document-translation) · [🪞 メンタルモデル・思考フレームワーク (`1`)](#skills-mental-models-perspectives)

<a id="skills-architecture-planning"></a>
#### 🏗️ アーキテクチャ設計・計画 (21)

_要件整理、ブレインストーミング、システム設計、実装計画の作成。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [並列エージェント実行ディスパッチ](skills/dispatching-parallel-agents) | 共有状態や依存関係のない複数の独立タスクを、分離されたコンテキストで並列サブエージェントに割り振るワークフロー指針。 | `MIT` | 330,792 | [`PASS`](skills/dispatching-parallel-agents/AUDIT.md) (2026-12-02) |
| [実装計画のインライン実行](skills/executing-plans) | 単一セッション内で実装計画をタスク単位で順次実行し、TDD 検証・進捗台帳記録・最終レビューまで行うスキルと補助スクリプト。 | `MIT` | 330,792 | [`PASS_WITH_NOTES`](skills/executing-plans/AUDIT.md) (2026-12-02) |
| [サブエージェント駆動開発](skills/subagent-driven-development) | タスクごとに独立した実装サブエージェント、仕様・品質レビューゲート、修正ループ、最終ブランチレビューで実装計画を実行するスキル。 | `MIT` | 330,792 | [`PASS`](skills/subagent-driven-development/AUDIT.md) (2026-12-02) |
| [実装計画作成スキル](skills/writing-plans) | 正確なファイルパス・インターフェース・TDD検証手順・セルフレビュー・実行引き継ぎを含む段階的な実装計画を作成するスキル。 | `MIT` | 330,792 | [`PASS`](skills/writing-plans/AUDIT.md) (2026-12-02) |
| [Superpowers ブレインストーミング設計](skills/brainstorming) | 実装前の要件整理・複数案比較・設計合意を構造化するワークフロー（ローカル視覚コンパニオン対応）。 | `MIT` | 330,752 | [`PASS_WITH_NOTES`](skills/brainstorming/AUDIT.md) (2026-12-02) |
| [Interview Me（要件明確化インタビュー）](skills/interview-me) | 計画や実装の前に1問ずつ仮説付きで深掘りし、本質的な意図・制約・スコープ外を明確化して合意形成する対話スキル。 | `MIT` | 122,658 | [`PASS`](skills/interview-me/AUDIT.md) (2026-12-05) |
| [アイデア洗練・コンセプト収束](skills/idea-refine) | 発散と収束の思考プロセスを通じて曖昧なアイデアを具体的なコンセプトへ磨き上げ、HMW整理・暗黙の前提監査・MVPワンページャーを作成するスキル。 | `MIT` | 122,455 | [`PASS`](skills/idea-refine/AUDIT.md) (2026-12-04) |
| [API・インターフェース設計](skills/api-and-interface-design) | 契約ファーストのスキーマ、境界バリデーション、一貫したエラー設計、冪等性キーで安定したREST/GraphQL/TSインターフェースを設計。 | `MIT` | 121,920 | [`PASS`](skills/api-and-interface-design/AUDIT.md) (2026-12-02) |
| [非推奨化とマイグレーション](skills/deprecation-and-migration) | 安全なコード廃止、ストラングラー/アダプター移行、フィーチャーフラグ、無停止の Expand/Contract DB スキーマ変更を体系化したエンジニアリングガイド。 | `MIT` | 121,920 | [`PASS`](skills/deprecation-and-migration/AUDIT.md) (2026-12-02) |
| [バックエンド設計パターン (Clean / DDD)](skills/architecture-patterns) | クリーンアーキテクチャ、ヘキサゴナルアーキテクチャ、DDD の実践例を Python コード付きで解説する設計スキル。 | `MIT` | 43,128 | [`PASS`](skills/architecture-patterns/AUDIT.md) (2026-12-02) |
| [EGM Brainstorm](skills/egm-brainstorm) | 対話的な深掘りと 7 つの Goldfish サブエージェントによる多角的レビューで設計ブリーフ concepts_brief.md を作成します。 | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-brainstorm/AUDIT.md) (2026-12-02) |
| [EGM Draft](skills/egm-draft) | 平易な英語と明示的なアーキテクチャ選択ゲート、ブリーフ整合性チェックを用いて技術設計書をセクションごとに作成します。 | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-draft/AUDIT.md) (2026-12-02) |
| [EGM-Lite 高速反復プロトコル](skills/egm-lite) | 小規模な仕様改訂、リファクタリング、バグ修正向けに、分離されたサブエージェントレビューを備えた軽量5段階プロトコルを実行します。 | `Apache-2.0` | 24,448 | [`PASS`](skills/egm-lite/AUDIT.md) (2026-12-02) |
| [EGM Goldfish 指摘解決](skills/egm-resolve) | Goldfish レビュアーの指摘を CONTEST・ESCALATE・PROPOSE FIX・DECLINE に分類し、対話ゲート経由で承認済み修正を適用します。 | `Apache-2.0` | 24,448 | [`PASS`](skills/egm-resolve/AUDIT.md) (2026-12-02) |
| [EGM デザインレビュー](skills/egm-review) | Zoom Out・理解度テスト・設計批評・中間 Zoom Out・実装準備の 5 段階 EGM Goldfish 設計レビューパイプラインを実行します。 | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-review/AUDIT.md) (2026-12-02) |
| [API デザイナー](skills/api-designer) | OpenAPI 3.1 仕様、リソースモデリング、バージョニング、ページネーション、RFC 7807 エラー設計を含む REST/GraphQL API を設計します。 | `MIT` | 12,575 | [`PASS`](skills/api-designer/AUDIT.md) (2026-12-02) |
| [アーキテクチャデザイナー](skills/architecture-designer) | スケーラブルなシステムアーキテクチャの設計、ADR の作成、技術トレードオフの評価、分散コンポーネントの計画を行います。 | `MIT` | 12,575 | [`PASS`](skills/architecture-designer/AUDIT.md) (2026-12-02) |
| [Replica アーキテクチャ設計スキル](skills/replica-architect) | 調査結果をもとに技術スタック、RLS 付き PostgreSQL スキーマ、API ルート表、エッジケース検証、垂直スライス構築順を設計するスキル。 | `MIT` | 11,165 | [`PASS`](skills/replica-architect/AUDIT.md) (2026-12-02) |
| [Replica Recon（アプリ構成調査）](skills/replica-recon) | 公開情報やユーザー自身の画面から画面一覧・ユーザーフロー・UI部品・推定データモデル・機能マトリクスを作成するクリーンルーム調査スキル。 | `MIT` | 11,165 | [`PASS`](skills/replica-recon/AUDIT.md) (2026-12-02) |
| [Think（設計・アーキテクチャ計画）](skills/think) | 曖昧なアイデアを実装前の意思決定済みプランへ落とし込むスキル。構成設計、価値判断、トリアージ、ハンドオフ計画の作成を支援し、承認前の無断実装を防ぎます。 | `MIT` | 7,672 | [`PASS`](skills/think/AUDIT.md) (2026-12-02) |
| [アーキテクチャ設計](skills/architect) | 実装前に影響範囲を把握し、型・シグネチャ・モジュール境界の2案を比較して単一責任の状態設計を選ぶ設計スキル。 | `MIT` | 5,673 | [`PASS`](skills/architect/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-debugging-testing"></a>
#### 🐛 デバッグ・テスト検証 (15)

_根本原因の調査、テスト駆動開発、不安定テストの切り分け、品質検証。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Superpowers 診断](skills/diagnosing-superpowers) | セッションログを根拠付きで調査し、問題報告用のサマリー作成や機密情報のマスキング済みバンドル出力を支援する読み取り専用スキル。 | `MIT` | 330,792 | [`PASS`](skills/diagnosing-superpowers/AUDIT.md) (2026-12-02) |
| [テスト駆動開発 (TDD)](skills/test-driven-development) | Red-Green-Refactorサイクルに基づき、失敗テスト先行・実挙動アサーション・ミューテーション確認を徹底するTDDスキル。 | `MIT` | 330,792 | [`PASS`](skills/test-driven-development/AUDIT.md) (2026-12-02) |
| [完了前検証ゲート](skills/verification-before-completion) | タスク・テスト・ビルド・バグ修正の完了を主張する前に、最新の検証コマンド実行と全出力確認を義務付けるスキル。 | `MIT` | 330,792 | [`PASS`](skills/verification-before-completion/AUDIT.md) (2026-12-02) |
| [Superpowers 体系的デバッグ・根本原因調査](skills/systematic-debugging) | 4段階の根本原因調査メソッド（呼び出し追跡・多層防御・条件待機・テスト汚染二分探索）。 | `MIT` | 330,752 | [`PASS`](skills/systematic-debugging/AUDIT.md) (2026-12-02) |
| [Playwright Web アプリテストツールキット](skills/webapp-testing) | Playwright を用いてローカル Web アプリのサーバー起動・終了管理、DOM 検査、スクリーンショット取得、コンソールログ収集を行うテストスキル。 | `Apache-2.0` | 203,366 | [`PASS`](skills/webapp-testing/AUDIT.md) (2026-12-02) |
| [制約駆動開発](skills/constraint-driven-development) | CONSTRAINTS.mdに品質基準を明文化し、差分ベースのフロア監視とSemgrep/axeゲートで基準の緩みを防ぐスキル。 | `MIT` | 121,920 | [`PASS_WITH_NOTES`](skills/constraint-driven-development/AUDIT.md) (2026-12-02) |
| [デバッグとエラー復旧](skills/debugging-and-error-recovery) | 再現、git bisect による切り分け、最小再現ケース、回帰テスト、信頼できないエラー出力の安全な扱いを網羅した体系的な根本原因デバッグガイド。 | `MIT` | 121,920 | [`PASS`](skills/debugging-and-error-recovery/AUDIT.md) (2026-12-02) |
| [並列デバッグと根本原因調停](skills/parallel-debugging) | 競合仮説分析（ACH）、並列調査テンプレート、ファイル行番号付き証拠収集、根本原因の調停プロトコルで複雑なバグをデバッグします。 | `MIT` | 43,128 | [`PASS`](skills/parallel-debugging/AUDIT.md) (2026-12-02) |
| [スクリーンリーダーテスト](skills/screen-reader-testing) | VoiceOver、NVDA、JAWS、TalkBackを用いたWebアプリのアクセシビリティ検証に向け、ARIAテストシナリオや操作手順、チェックリストを提供します。 | `MIT` | 43,128 | [`PASS`](skills/screen-reader-testing/AUDIT.md) (2026-12-02) |
| [ダミーデータセット生成](skills/dummy-dataset) | カスタム列や業務制約を指定して、テスト・デモ用のリアルなダミーデータ（CSV・JSON・SQL・Python スクリプト）を生成します。 | `MIT` | 28,445 | [`PASS`](skills/dummy-dataset/AUDIT.md) (2026-12-02) |
| [Replica Diff（機能パリティ・レイアウト差分検証）](skills/replica-diff) | CSV機能マトリクスによるパリティ採点と、配色変更を除外したエッジ密度ベースのスクリーンショット比較ツールで完成度を検証します。 | `MIT` | 11,165 | [`PASS`](skills/replica-diff/AUDIT.md) (2026-12-02) |
| [Replica Test（E2E・QAテスト）](skills/replica-test) | 構築したクローンアプリ向けにテスト計画、Playwright＋axe-coreによるE2Eテスト、再現手順付きバグ報告を作成するQAスキル。 | `MIT` | 11,165 | [`PASS`](skills/replica-test/AUDIT.md) (2026-12-02) |
| [Hunt 根本原因デバッグ手法](skills/hunt) | 修正前にソース追跡・再現手順・隔離された git bisect・影響範囲調査・回帰テストで根本原因を特定するデバッグスキル。 | `MIT` | 7,672 | [`PASS`](skills/hunt/AUDIT.md) (2026-12-02) |
| [Hunt 根本原因デバッグ](skills/tw93-hunt) | 修正前に一行の仮説、git bisect保護、ランタイム証拠ラダー、類似バグ横断調査を強制する体系的な根本原因デバッグスキル。 | `MIT` | 7,672 | [`PASS`](skills/tw93-hunt/AUDIT.md) (2026-12-02) |
| [不具合再現と修正ワークフロー](skills/reproduce-and-fix-issues) | アプリ制御アダプタで Slack 報告の不具合を実 UI 上で二重再現し、既存修正の検証や証跡付きドラフト PR 作成を行う自動化スキル。 | `MIT` | 5,673 | [`PASS`](skills/reproduce-and-fix-issues/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-code-review-refactoring"></a>
#### 🔍 コードレビュー・リファクタリング (14)

_PRレビュー、安全なリファクタリング、性能改善、保守性向上。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [コードレビューの受領と検証](skills/receiving-code-review) | レビュー指摘を盲目的に適用せず、コードベースとの整合性・YAGNI・互換性を技術的に検証してから修正または反論するガイド。 | `MIT` | 330,792 | [`PASS`](skills/receiving-code-review/AUDIT.md) (2026-12-02) |
| [コードレビュー依頼とテンプレート](skills/requesting-code-review) | 実装完了やマージ前に専用の読み取り専用レビュアーサブエージェントへ正確な Git 差分範囲と要件を渡して品質検証するスキル。 | `MIT` | 330,792 | [`PASS`](skills/requesting-code-review/AUDIT.md) (2026-12-02) |
| [Ponytail（YAGNI・最小差分モード）](skills/ponytail) | 最小限の変更と YAGNI 原則を徹底するコーディング・リファクタリングスキル。過剰な抽象化を抑えつつ境界検証と安全性は維持します。 | `MIT` | 204,896 | [`PASS`](skills/ponytail/AUDIT.md) (2026-12-05) |
| [パフォーマンス最適化](skills/performance-optimization) | 計測ファーストのアプリケーション性能最適化ワークフロー。Core Web Vitals、TTFB診断、SQL実行計画、接続プール、キャッシュ戦略、回帰ガードを網羅。 | `MIT` | 123,080 | [`PASS`](skills/performance-optimization/AUDIT.md) (2026-12-07) |
| [コードレビューと品質管理](skills/code-review-and-quality) | 正確性・可読性・アーキテクチャ・セキュリティ・パフォーマンスの5軸でレビューし、依存関係管理まで網羅するガイド。 | `MIT` | 121,920 | [`PASS`](skills/code-review-and-quality/AUDIT.md) (2026-12-02) |
| [コード簡素化](skills/code-simplification) | 既存の挙動やテストを保ったまま、プロジェクト規約に沿って複雑なコードを段階的に整理・簡素化するスキル。 | `MIT` | 121,920 | [`PASS`](skills/code-simplification/AUDIT.md) (2026-12-02) |
| [マルチレビュアー・コードレビューパターン](skills/multi-reviewer-patterns) | 各観点のチェックリスト、指摘事項の重複排除、重大度キャリブレーション、統合レポートを用いて並列コードレビューを調整します。 | `MIT` | 43,128 | [`PASS`](skills/multi-reviewer-patterns/AUDIT.md) (2026-12-02) |
| [EGM ドリフトレポート](skills/egm-drift-report) | 設計書や README とソースコード間の乖離を検出し、具体的な {YYYY-MM-DD}_DRIFT_REPORT.md レポートを生成します。 | `Apache-2.0` | 24,448 | [`PASS`](skills/egm-drift-report/AUDIT.md) (2026-12-02) |
| [コードレビュアー](skills/code-reviewer) | 仕様準拠、バグ、OWASPセキュリティリスク、N+1クエリを網羅した構造化PR・コードレビューを実施します。 | `MIT` | 12,575 | [`PASS`](skills/code-reviewer/AUDIT.md) (2026-12-02) |
| [Check コードレビュー・リリース検証](skills/check) | 差分やPRのレビュー、コード品質スコアカード監査、リリース準備・公開ゲート検証を行うエンジニアリングスキル。 | `MIT` | 7,672 | [`PASS`](skills/check/AUDIT.md) (2026-12-02) |
| [Check（コードレビュー・リリース判定）](skills/tw93-check) | 差分・PRレビュー、Issueトリアージ、Release Gate 2.0 によるリリース準備確認、コード品質監査を行うスキル。読み取り専用の静的シグナル収集スクリプトを同梱しています。 | `MIT` | 7,672 | [`PASS`](skills/tw93-check/AUDIT.md) (2026-12-02) |
| [ベンチマーク検証チェックリスト](skills/benchmark-checklist) | ボトルネック特定、チューニング、理論限界、エラー集計、再現性、実処理確認の7項目で性能計測の妥当性を検証するスキル。 | `MIT` | 5,673 | [`PASS`](skills/benchmark-checklist/AUDIT.md) (2026-12-02) |
| [変更影響範囲（ブラストラディウス）分析](skills/blast-radius) | 差分の先にある潜在的な破壊箇所を特定し、安全性の根拠を実コードやテストの実行で証明する変更影響分析スキル。 | `MIT` | 5,673 | [`PASS`](skills/blast-radius/AUDIT.md) (2026-12-02) |
| [再発ミス防止・リポジトリ構造改善](skills/correct) | エージェントが繰り返すミスを分析し、設計・型・Lint・テスト・ルール表の順で再発不可能な構造へ改善します。 | `MIT` | 5,673 | [`PASS`](skills/correct/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-frontend-ui-design"></a>
#### 🎨 フロントエンド・UI開発 (25)

_Web/モバイルUI構築、デザインシステム、アクセシビリティ、プロトタイプ制作。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [フロントエンドデザイン指針](skills/frontend-design) | テンプレート感を排した独自の配色、タイポグラフィ、レイアウト設計と簡潔な UI コピーライティングを支援するフロントエンド設計ガイド。 | `Apache-2.0` | 203,366 | [`PASS`](skills/frontend-design/AUDIT.md) (2026-12-02) |
| [Theme Factory テーマ・スタイル適用スキル](skills/theme-factory) | 10 種類の厳選された配色・フォントテーマの適用やカスタムテーマ生成により、スライド・ドキュメント・HTML 成果物を統一感のあるデザインに仕上げます。 | `Apache-2.0` | 203,366 | [`PASS`](skills/theme-factory/AUDIT.md) (2026-12-02) |
| [Web アーティファクトビルダー（React + shadcn/ui）](skills/web-artifacts-builder) | React、TypeScript、Tailwind CSS、shadcn/ui を用いたマルチコンポーネント Web アプリを初期化し、単一 HTML ファイルへバンドルするスキル。 | `Apache-2.0` | 203,366 | [`PASS`](skills/web-artifacts-builder/AUDIT.md) (2026-12-02) |
| [フロントエンド UI エンジニアリング](skills/frontend-ui-engineering) | デザインシステム準拠・WCAG 2.1/2.2 AA アクセシビリティ・レスポンシブ設計を備えた本番品質の UI コンポーネントを構築するスキル。 | `MIT` | 122,142 | [`PASS`](skills/frontend-ui-engineering/AUDIT.md) (2026-12-03) |
| [アクセシビリティエンジニアリング](skills/accessibility-engineering) | axe-core、pa11y、キーボード・スクリーンリーダー・コントラストの手動検証でWCAG 2.2 AA準拠を監査・修正するスキル。 | `MIT` | 121,920 | [`PASS`](skills/accessibility-engineering/AUDIT.md) (2026-12-02) |
| [Web UIアニメーション設計・実装](skills/animate) | 頻度ゲート、目的定義、CSS/WAAPI/Motion選定、コンポジタ専用プロパティ、イージングとreduced-motion対応を組み込んだWebアニメーション実装スキル。 | `MIT` | 61,969 | [`PASS`](skills/animate/AUDIT.md) (2026-12-02) |
| [Webアニメーション性能診断・最適化](skills/animation-performance) | コンポジタ専用プロパティやCSS/WAAPI移行、再レンダリング・CSS変数継承の解消により、8〜16msのフレーム予算内でWebアニメーションのカクつきを診断・修正するスキル。 | `MIT` | 61,969 | [`PASS`](skills/animation-performance/AUDIT.md) (2026-12-02) |
| [アニメーション用語逆引き辞書](skills/animation-vocabulary) | 曖昧な動きの説明からCSSやUIモーションの正確な専門用語（Stagger、Rubber-banding等）を逆引きできる用語集スキル。 | `MIT` | 61,969 | [`PASS`](skills/animation-vocabulary/AUDIT.md) (2026-12-02) |
| [Apple流インタラクション設計（Web実装）](skills/apple-design) | AppleのFluid Interface原則（スプリング、割り込み可能なジェスチャー、半透明マテリアル、タイポグラフィ等）をWeb向けに解説するガイド。 | `MIT` | 61,969 | [`PASS`](skills/apple-design/AUDIT.md) (2026-12-02) |
| [Ask Emil（UIスキルルーター）](skills/ask-emil) | UI設計・アニメーション開発の状況に応じてemilkowalski/skills内の最適なスキルや作業フローを案内するルータースキル。 | `MIT` | 61,969 | [`PASS_WITH_NOTES`](skills/ask-emil/AUDIT.md) (2026-12-02) |
| [Sonner トースト実装・APIガイド](skills/ask-sonner) | React用トースト通知ライブラリ「Sonner」の導入、カスタマイズ、トラブルシューティング、APIリファレンスをまとめたガイド。 | `MIT` | 61,969 | [`PASS`](skills/ask-sonner/AUDIT.md) (2026-12-02) |
| [Emil流デザインエンジニアリング実践ガイド](skills/emil-design-eng) | UIの磨き上げ、イージング曲線、スプリング、clip-path、パフォーマンス最適化、レビュー基準を網羅したデザインエンジニアリング指針。 | `MIT` | 61,969 | [`PASS`](skills/emil-design-eng/AUDIT.md) (2026-12-02) |
| [ジェスチャーUI実装ガイド](skills/gestures) | 指に1:1で追従するドラッグ・スワイプ・ドロワーUIを、速度引き継ぎと割り込み可能なスプリング物理で実装するためのガイド。 | `MIT` | 61,969 | [`PASS`](skills/gestures/AUDIT.md) (2026-12-02) |
| [WCAG 2.2 アクセシビリティ監査パターン](skills/wcag-audit-patterns) | POURチェックリスト、axe-core/Playwright自動テスト例、HTML/CSS/ARIA修正パターンを用いてWCAG 2.2アクセシビリティ監査を実施します。 | `MIT` | 43,128 | [`PASS`](skills/wcag-audit-patterns/AUDIT.md) (2026-12-02) |
| [React コンポジションパターン](skills/composition-patterns) | コンパウンドコンポーネント、Context 状態分離、React 19 API を扱うスケーラブルな React コンポーネント設計ガイド。 | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/composition-patterns/AUDIT.md) (2026-12-02) |
| [Vercel React ベストプラクティス](skills/react-best-practices) | ウォーターフォール解消、バンドル最適化、SSR/RSC、再レンダリング対策など 70 項目の React / Next.js 最適化ガイド。 | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/react-best-practices/AUDIT.md) (2026-12-02) |
| [React View Transitions ガイド](skills/react-view-transitions) | React の `<ViewTransition>`、`addTransitionType`、CSS レシピ、Next.js 連携を用いた View Transition API アニメーション実装ガイド。 | `NOASSERTION` | 35,322 | [`PASS`](skills/react-view-transitions/AUDIT.md) (2026-12-02) |
| [Web デザインガイドライン監査](skills/web-design-guidelines) | バンドル済みの Vercel Web Interface Guidelines に基づき、アクセシビリティ・フォーカス・フォーム・性能・i18n をレビューするスキル。 | `NOASSERTION` | 35,322 | [`PASS`](skills/web-design-guidelines/AUDIT.md) (2026-12-02) |
| [Angular アーキテクト](skills/angular-architect) | Standalone コンポーネント、Signals、RxJS、NgRx、ルーティング、テストを網羅した Angular 21+ 設計スキル。 | `MIT` | 12,575 | [`PASS`](skills/angular-architect/AUDIT.md) (2026-12-02) |
| [Hugging Face Gradio UI 開発](skills/huggingface-gradio) | Interface、Blocks、ChatInterface、カスタム HTML コンポーネント、ワークフロー、MCP サーバー対応のインタラクティブな Python Web UI と ML デモを構築します。 | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-gradio/AUDIT.md) (2026-12-02) |
| [Replica Build（クリーンルームUI構築）](skills/replica-build) | 設計マップとデザイントークンに基づき、全画面状態・アクセシビリティ・レスポンシブ対応を備えたUIをクリーンルームで画面単位に構築します。 | `MIT` | 11,165 | [`PASS`](skills/replica-build/AUDIT.md) (2026-12-02) |
| [Replica Design（デザイントークン・コントラスト検証）](skills/replica-design) | 固有アセットを排除した意味的デザイントークンとコンポーネント仕様を構築し、標準ライブラリ製ツールでWCAGコントラスト比を検証します。 | `MIT` | 11,165 | [`PASS`](skills/replica-design/AUDIT.md) (2026-12-02) |
| [UI（プロダクションUI・ビジュアル設計）](skills/ui) | 独自の視点を持ったプロダクション品質のUI構築やスクリーンショットに基づく視覚改善を行うスキル。デザインシステム、モーション、タイポグラフィ、アクセシビリティ基準を徹底します。 | `MIT` | 7,672 | [`PASS`](skills/ui/AUDIT.md) (2026-12-02) |
| [Expo デザインシステム](skills/expo-design-system) | セマンティックトークン、タイポグラフィ、再利用可能なコンポーネント規約、ネイティブUIアンチパターン監査を用いてExpoアプリのデザインシステムを構築・維持します。 | `MIT` | 4,278 | [`PASS`](skills/expo-design-system/AUDIT.md) (2026-12-02) |
| [Expo ネイティブUI](skills/expo-native-ui) | Apple HIGやMaterial 3に準拠し、セマンティックカラーやSF Symbols、ネイティブ操作部品、メディア、視覚効果を備えたExpo画面を構築します。 | `MIT` | 4,278 | [`PASS`](skills/expo-native-ui/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-browser-automation"></a>
#### 🌐 ブラウザ自動化 (7)

_ブラウザ操作、アクセシビリティツリー解析、フォーム操作、E2E自動化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [ego-browser (skills ミラー)](skills/citrolabs-ego-browser) | ログイン済み ego lite ブラウザ状態を共有する Chromium 自動化スキル（plugins/ego/skills/ego-browser と同一）。 | `MIT` | 25,738 | [`PASS_WITH_NOTES`](skills/citrolabs-ego-browser/AUDIT.md) (2026-12-02) |
| [ego-browser](skills/ego-browser) | ログイン済み ego lite ブラウザ状態を AI エージェントと安全に共有する Chromium 自動化スキル。 | `MIT` | 25,738 | [`PASS_WITH_NOTES`](skills/ego-browser/AUDIT.md) (2026-12-02) |
| [ego-browser ランタイムガイド (skill-body)](skills/skill-body) | TaskSpace、Page、セレクタ、ダウンロード、ユーザー引き継ぎを網羅する ego-browser Node.js API リファレンス。 | `MIT` | 25,738 | [`PASS_WITH_NOTES`](skills/skill-body/AUDIT.md) (2026-12-02) |
| [Browser CDP（Chromeログイン状態再利用）](skills/browser-cdp) | ユーザーのChromeプロファイルをローカルデバッグ用に複製し、CDP経由でログイン状態を維持したブラウザ操作や情報取得を行うスキル。 | `MIT` | 9,064 | [`PASS_WITH_NOTES`](skills/browser-cdp/AUDIT.md) (2026-12-02) |
| [Amazon Alexa/Rufus Q&A 自動化](skills/amazon-alexa-qa) | ログイン済みの browser-act セッション上で Amazon の Alexa/Rufus ショッピングアシスタントへの質問送信と構造化 JSON 回答の抽出を自動化します。 | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/amazon-alexa-qa/AUDIT.md) (2026-12-02) |
| [BrowserAct（AIエージェント向けブラウザ自動化CLI）](skills/browser-act) | 独立したマルチセッション環境、JSレンダリング取得、ネットワークキャプチャ、フォーム操作を提供するBrowserAct CLI連携スキル。 | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/browser-act/AUDIT.md) (2026-12-02) |
| [BrowserAct Skill Forge（Web自動化スキル生成）](skills/browser-act-skill-forge) | browser-act で対象サイトのAPIやDOMを調査し、再利用可能な SKILL.md と Python/JS スクリプト群を自動生成するスキル。 | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/browser-act-skill-forge/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-web-search-scraping"></a>
#### 🔎 Web検索・スクレイピング (13)

_Web検索、Markdown抽出、サイトクロール、構造化データ収集。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Defuddle WebページMarkdown抽出](skills/defuddle) | Defuddle CLIを使ってWebページからナビや広告を除去し、クリーンなMarkdownやメタデータを抽出するスキル。 | `MIT` | 55,691 | [`PASS_WITH_NOTES`](skills/defuddle/AUDIT.md) (2026-12-02) |
| [AIHOT 中国語 AI ニュース検索](skills/aihot) | API キー不要で aihot.news から最新の中国語 AI ニュース、日次・週次ダイジェスト、注目トピックをリアルタイム検索します。 | `MIT` | 22,746 | [`PASS_WITH_NOTES`](skills/aihot/AUDIT.md) (2026-12-02) |
| [長編Web小説ランキング分析 (story-long-scan)](skills/story-long-scan) | 起点・番茄・晋江・七猫などの長編Web小説ランキングを取得・集計し、市場トレンドと有望ジャンルを抽出するスキル。 | `MIT` | 9,064 | [`PASS_WITH_NOTES`](skills/story-long-scan/AUDIT.md) (2026-12-02) |
| [ScrapeCreators API ルーター](skills/scrapecreators-api) | ScrapeCreators REST API を使って27以上のSNSから公開プロフィール、投稿、コメント、文字起こし、広告ライブラリを取得・抽出します。 | `MIT` | 8,549 | [`PASS`](skills/scrapecreators-api/AUDIT.md) (2026-12-02) |
| [Read（URL・PDF・ドキュメント取得）](skills/read) | URLやPDF、Feishu/WeChat記事を取得し、出典に基づいた要約やクリーンなMarkdownに変換。標準ではローカル抽出のみ行い、プロキシ利用は明示的なオプトイン方式です。 | `MIT` | 7,672 | [`PASS_WITH_NOTES`](skills/read/AUDIT.md) (2026-12-02) |
| [1688 商品詳細データ抽出](skills/1688-product-detail) | browser-act 経由で 1688.com 商品ページから価格帯、SKU仕様、クーポン、店舗評価などの卸売データを抽出するスキル。 | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/1688-product-detail/AUDIT.md) (2026-12-02) |
| [Airbnb リスティング詳細取得](skills/airbnb-listing-detail) | browser-act 内の内部 GraphQL API を使って Airbnb 物件の詳細情報、設備、写真、ハウスルール、評価を取得するスキル。 | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/airbnb-listing-detail/AUDIT.md) (2026-12-02) |
| [Airbnb 検索結果抽出](skills/airbnb-search-listing) | browser-act 経由で Airbnb 検索ページの SSR データから宿泊施設一覧、座標、価格、評価、写真、ページネーションカーソルを抽出します。 | `MIT` | 6,454 | [`PASS`](skills/airbnb-search-listing/AUDIT.md) (2026-12-02) |
| [Amazon ASIN 商品詳細取得 API スキル](skills/amazon-asin-lookup-api-skill) | BrowserAct ワークフロー API を使用して、ASIN から Amazon 商品の詳細情報、価格、評価、仕様を構造化データとして取得します。 | `MIT` | 6,454 | [`PASS`](skills/amazon-asin-lookup-api-skill/AUDIT.md) (2026-12-02) |
| [Amazon ベストセラー商品検索 API スキル](skills/amazon-best-selling-products-finder-api-skill) | BrowserAct API を介してキーワードから Amazon のベストセラー商品情報、価格、販売数、評価を構造化抽出します。 | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/amazon-best-selling-products-finder-api-skill/AUDIT.md) (2026-12-02) |
| [Amazon ベストセラーランキング抽出](skills/amazon-bestseller-listing) | browser-act 経由で Amazon ベストセラーカテゴリページからランキング順位、ASIN、価格、評価、ページネーション情報を抽出します。 | `MIT` | 6,454 | [`PASS`](skills/amazon-bestseller-listing/AUDIT.md) (2026-12-02) |
| [Amazon Buy Box 監視 API スキル](skills/amazon-buy-box-monitor-api-skill) | BrowserAct API を使用して ASIN ごとに Amazon Buy Box の獲得状況、配送方式、競合価格、出品者評価を監視します。 | `MIT` | 6,454 | [`PASS`](skills/amazon-buy-box-monitor-api-skill/AUDIT.md) (2026-12-02) |
| [Amazon 競合分析スキル](skills/amazon-competitor-analyzer) | BrowserAct API で複数の Amazon ASIN データを収集し、CSV・Markdown・JSON 形式の競合比較レポートを生成します。 | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/amazon-competitor-analyzer/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-video-creation"></a>
#### 🎬 動画制作・編集 (16)

_AI動画生成、絵コンテ作成、FFmpeg編集、字幕処理、ショート動画制作。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Stitch to Remotion ウォークスルー動画制作](skills/stitch-remotion) | Stitch の画面取得と Remotion の React 動画合成を組み合わせ、ズームやトランジション、テキストオーバーレイ付きのアプリ紹介動画を生成します。 | `Apache-2.0` | 17,735 | [`PASS`](skills/stitch-remotion/AUDIT.md) (2026-12-11) |
| [Remotion ベストプラクティス](skills/remotion-best-practices) | Reactによる動画コンポジション作成、Studioプレビュー、字幕、地図アニメーション、マルチメディア処理、SaaSレンダリングを網羅するRemotion統合スキル。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-best-practices/AUDIT.md) (2026-12-02) |
| [Remotion 字幕・文字起こし](skills/remotion-captions) | Whisper WebGPUによる音声文字起こし、SRT取り込み、Studio編集可能な字幕表示・アニメーションを行う公式Remotionスキル。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-captions/AUDIT.md) (2026-12-02) |
| [Remotion プロジェクト作成](skills/remotion-create) | create-videoによる新規プロジェクト作成、Studio起動、コンポジション設計を行う公式Remotionスキル。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-create/AUDIT.md) (2026-12-02) |
| [Remotion ドキュメント検索](skills/remotion-docs) | Algolia検索とMarkdownページ取得で最新のRemotion公式ドキュメントを参照するスキル。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-docs/AUDIT.md) (2026-12-02) |
| [Remotion Elements管理](skills/remotion-elements) | 再利用可能な動画コンポーネントElementの検索、ライブラリ登録、プロジェクトへの導入を行う公式Remotionスキル。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-elements/AUDIT.md) (2026-12-02) |
| [Remotion インタラクティブ編集設計](skills/remotion-interactivity) | Interactiveスキーマやインラインスタイル、タイムライン構造を用いてRemotion Studioで編集可能な動画コードを書く公式スキル。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-interactivity/AUDIT.md) (2026-12-02) |
| [Remotion ライセンス案内](skills/remotion-license) | Remotionの公式ライセンス文書、FAQ、利用規約、価格ページを参照するための公式スキル。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-license/AUDIT.md) (2026-12-02) |
| [Remotion マップアニメーション](skills/remotion-maps) | 静止マップ、Mapbox、MapLibre、MapTiler、CesiumJS を用いて Remotion 動画内で決定論的な 2D・3D マップアニメーションを作成するガイドと再利用コンポーネント集。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-maps/AUDIT.md) (2026-12-02) |
| [Remotion マークアップ・アニメーション指針](skills/remotion-markup) | フレーム駆動アニメーション、メディア要素、エフェクト、音声・フォント設定、FFmpeg 連携など Remotion React マークアップのベストプラクティス集。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-markup/AUDIT.md) (2026-12-02) |
| [Remotion マルチメディア (Mediabunny)](skills/remotion-multimedia) | Mediabunny ライブラリを使用してブラウザ、Node.js、Bun 環境で音声の長さや動画の解像度・再生時間を取得するためのガイド。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-multimedia/AUDIT.md) (2026-12-02) |
| [Remotion レンダー & タイムライン書き出し](skills/remotion-render) | Remotion で動画・静止画・透過 ProRes/WebM 動画、および編集ソフト向け OpenTimelineIO (.otio) タイムラインを書き出すための手順ガイド。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-render/AUDIT.md) (2026-12-02) |
| [Remotion SaaS アプリ構築ガイド](skills/remotion-saas) | React フレームワーク、@remotion/player、Node.js SSR、AWS Lambda を用いて Remotion ベースの Web アプリや動画 SaaS を構築するための設計ガイド。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-saas/AUDIT.md) (2026-12-02) |
| [Remotion Studio プレビュー](skills/remotion-studio) | ブラウザやエディタ内ブラウザで Remotion Studio を起動し、ポート・ログ・多重起動フラグを用いて動画プレビューを確認するためのワークフロー指針。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-studio/AUDIT.md) (2026-12-02) |
| [Remotion アップグレード](skills/remotion-upgrade) | Remotion および @remotion/* 依存関係、関連パッケージ、ロックファイル、ローカルスキルを一貫してアップグレードします。 | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-upgrade/AUDIT.md) (2026-12-02) |
| [コードベース・モーションデザイン動画制作](skills/claude-motion-design) | 決定的な seek(t) HTML エンジン、Playwright サブフレームモーションブラー、FFmpeg BT.709 エンコード、-14 LUFS 音声ミックスで動画を制作・検証するスキルです。 | `MIT` | 937 | [`PASS_WITH_NOTES`](skills/claude-motion-design/AUDIT.md) (2026-12-09) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-image-generation-design"></a>
#### 🖼️ 画像生成・ビジュアル素材 (7)

_AI画像生成、図解・SVG生成、画像加工、ブランドビジュアル制作。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [アルゴリズミック・アート (p5.js)](skills/algorithmic-art) | 計算美学の理念とシード制御された p5.js アルゴリズムを組み合わせ、パラメータ探索可能な単一 HTML ジェネレーティブアートを生成します。 | `Apache-2.0` | 203,366 | [`PASS`](skills/algorithmic-art/AUDIT.md) (2026-12-02) |
| [Anthropic ブランドガイドライン](skills/brand-guidelines) | ドキュメントや視覚成果物に Anthropic 公式カラーパレットと Poppins/Lora タイポグラフィ基準を適用するスタイルガイド。 | `Apache-2.0` | 203,366 | [`PASS`](skills/brand-guidelines/AUDIT.md) (2026-12-02) |
| [キャンバスデザイン](skills/canvas-design) | 視覚デザイン哲学と同梱の 81 個の OFL フォント資産を活用し、PNG・PDF 形式のオリジナルポスターやアート作品を制作します。 | `Apache-2.0` | 203,366 | [`PASS`](skills/canvas-design/AUDIT.md) (2026-12-02) |
| [Slack アニメーション GIF・絵文字クリエーター](skills/slack-gif-creator) | Pillow によるフレーム描画、イージング曲線、減色最適化、バリデーション機能を用いて Slack 向けのアニメーション GIF やカスタム絵文字を作成するスキル。 | `Apache-2.0` | 203,366 | [`PASS`](skills/slack-gif-creator/AUDIT.md) (2026-12-02) |
| [Story Cover（小説表紙デザイン＆生成）](skills/story-cover) | 小説のタイトル・著者名・ジャンルに合わせてプラットフォーム規格の表紙プロンプトを作成し、内蔵生成またはAPI経由で表紙画像を出力するスキル。 | `MIT` | 9,064 | [`PASS`](skills/story-cover/AUDIT.md) (2026-12-02) |
| [ロゴデザイン・ブランドシステム](skills/logo-design) | 1,400点以上のSVGロゴライブラリ、自動SVG品質監査、テストシート、モックアップ、Webアイコン出力を備えた包括的なロゴ制作ワークフロー。 | `MIT` | 8,310 | [`PASS`](skills/logo-design/AUDIT.md) (2026-12-02) |
| [Expo マスコット設計・Rive アニメーション](skills/expo-mascot) | コンセプトシート、透過 WebP 素材、Rive リグと衣装バインド、React Native 組み込みまで Expo 用 2D マスコット制作を支援します。 | `MIT` | 4,278 | [`PASS`](skills/expo-mascot/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-document-writing-publishing"></a>
#### 📝 ドキュメント作成・オフィス業務 (28)

_PDF/Word/PPT/Excel処理、技術文書作成、翻訳・ローカライズ、公開作業。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [ドキュメント共同執筆ワークフロー](skills/doc-coauthoring) | コンテキスト収集、反復ドラフト作成、読者テストの3段階で技術仕様書・PRD・提案書を共同執筆するための構造化ワークフロー。 | `NOASSERTION` | 203,366 | [`PASS_WITH_NOTES`](skills/doc-coauthoring/AUDIT.md) (2026-12-02) |
| [DOCX 文書作成・編集・検証](skills/docx) | OOXML XSD 検証、変更履歴の検査、コメント付与、LibreOffice 変換に対応した Word (.docx/.dotx) 作成・編集スキル。 | `Apache-2.0` | 203,366 | [`PASS`](skills/docx/AUDIT.md) (2026-12-02) |
| [社内コミュニケーション作成支援](skills/internal-comms) | 3P 週報、全社ニュースレター、社内 FAQ、一般アナウンスを作成するための社内広報フォーマット・執筆ガイド。 | `Apache-2.0` | 203,366 | [`PASS`](skills/internal-comms/AUDIT.md) (2026-12-02) |
| [PDF 処理・フォーム入力ガイド](skills/pdf) | Python と CLI ツールを用いて PDF の抽出、結合・分割、OCR、作成、入力可能/注釈フォーム記入を行う包括的スキル。 | `Apache-2.0` | 203,366 | [`PASS`](skills/pdf/AUDIT.md) (2026-12-02) |
| [PPTX プレゼンテーション作成・編集](skills/pptx) | pptxgenjs、OOXML スクリプト、LibreOffice レンダリングを用いて PowerPoint（.pptx/.potx）を作成・編集・検証・テキスト抽出するスキル。 | `Apache-2.0` | 203,366 | [`PASS`](skills/pptx/AUDIT.md) (2026-12-02) |
| [XLSX スプレッドシート作成・編集](skills/xlsx) | openpyxl、pandas、LibreOffice 数式再計算を用いて .xlsx/.xlsm/.csv スプレッドシートを作成・編集・検証します。 | `Apache-2.0` | 203,366 | [`PASS`](skills/xlsx/AUDIT.md) (2026-12-02) |
| [ドキュメント作成と ADR](skills/documentation-and-adrs) | アーキテクチャ決定記録（ADR）、API 仕様書、変更履歴、理由重視のインラインコメント、および Git を用いたドキュメント乖離検知を扱う技術文書スキル。 | `MIT` | 121,920 | [`PASS`](skills/documentation-and-adrs/AUDIT.md) (2026-12-02) |
| [Humanizer（AI文章の自然なリライト）](skills/humanizer) | 26種類のAI特有の文体パターンを取り除き、事実や書き手の声・文脈を保ったまま自然な人間の文章へと書き換える編集スキル。 | `MIT` | 76,005 | [`PASS`](skills/humanizer/AUDIT.md) (2026-12-02) |
| [Knap](skills/knap) | Knap CLIを用いてテンプレートやJSON・CSV・Defuddleの構造化データからMarkdownノートを描画・一括生成します。 | `MIT` | 55,691 | [`PASS`](skills/knap/AUDIT.md) (2026-12-02) |
| [AI 感の排除ライティング監査](skills/avoid-ai-writing) | AI 特有の言い回しや定型リズムを検出し、筆者の文体を保ったまま自然な文章へ書き直す編集スキル。 | `MIT` | 43,128 | [`PASS`](skills/avoid-ai-writing/AUDIT.md) (2026-12-02) |
| [Writing Guidelines 文書レビュー](skills/writing-guidelines) | Vercel の writing-guidelines リポジトリから最新ルールを取得し、ドキュメントや文章の文体・表記準拠をレビューするスキル。 | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/writing-guidelines/AUDIT.md) (2026-12-02) |
| [Google ドキュメント操作](skills/gws-docs) | gws CLI を使って Google ドキュメントの作成、読み取り、一括更新を行います。 | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-docs/AUDIT.md) (2026-12-02) |
| [Google ドキュメント追記](skills/gws-docs-write) | gws CLI のヘルパーコマンドを使って既存の Google ドキュメントにプレーンテキストを追記します。 | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-docs-write/AUDIT.md) (2026-12-02) |
| [EGM Bootstrap](skills/egm-bootstrap) | リポジトリのサブツリーを走査し、Interface・Invariants・Side Effects を備えた README.md 設計契約を生成します。 | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-bootstrap/AUDIT.md) (2026-12-02) |
| [横縦分析ディープリサーチ](skills/hv-analysis) | 製品・企業・概念・人物について時系列と競合比較の二軸で体系的に調査し、Markdown・HTML・PDF レポートを作成します。 | `MIT` | 22,746 | [`PASS`](skills/hv-analysis/AUDIT.md) (2026-12-02) |
| [Khazix 長文ライティング (WeChat)](skills/khazix-writer) | 人間味のある会話調とHKR企画チェックでWeChat向けの長文記事を執筆する中国語ライティングスキル。 | `MIT` | 22,746 | [`PASS`](skills/khazix-writer/AUDIT.md) (2026-12-02) |
| [コードドキュメンター](skills/code-documenter) | Docstring、JSDoc、OpenAPI/Swagger 仕様、開発者ガイド、静的ドキュメントポータルを生成・検証します。 | `MIT` | 12,575 | [`PASS`](skills/code-documenter/AUDIT.md) (2026-12-02) |
| [Learn（リサーチ＆構成執筆）](skills/learn) | 一次情報の収集・精読・構成・執筆・推敲・自己レビューの6段階リサーチワークフローで、未経験領域の資料を体系的な記事やリファレンスにまとめるスキル。 | `MIT` | 7,672 | [`PASS`](skills/learn/AUDIT.md) (2026-12-02) |
| [Learn 体系的リサーチ＆執筆](skills/tw93-learn) | 一次情報収集から消化、アウトライン作成、執筆、推敲、公開前セルフレビューまでを行う6段階のリサーチ・技術文書作成ワークフロー。 | `MIT` | 7,672 | [`PASS`](skills/tw93-learn/AUDIT.md) (2026-12-02) |
| [Write（文章推敲・AI表現除去・多言語校正）](skills/write) | 中国語・英語の文章、技術ドキュメント、リリースノート、多言語コピーからAI特有の表現を取り除き自然な文体に整えるスキル。ローカルの句読点・CJK混在チェッカーを含みます。 | `MIT` | 7,672 | [`PASS`](skills/write/AUDIT.md) (2026-12-02) |
| [Humanize Korean (本体スキル)](skills/epoko77-ai-humanize-korean) | 85パターンの分類体系、語彙レイヤー、Python定量指標・ゲートを組み合わせ、翻訳調を除去して自然な韓国語に整える本体スキル。 | `MIT` | 6,882 | [`PASS`](skills/epoko77-ai-humanize-korean/AUDIT.md) (2026-12-02) |
| [Humanize Korean (Copilot CLI版)](skills/epoko77-ai-humanize-korean-copilot) | 事実や文体を保持したまま、1回の呼び出しで韓国語AI文章を自然な表現に書き換えるGitHub Copilot CLI向けスキル。 | `MIT` | 6,882 | [`PASS_WITH_NOTES`](skills/epoko77-ai-humanize-korean-copilot/AUDIT.md) (2026-12-02) |
| [/humanize コマンド入口](skills/humanize) | 韓国語AI文章を自然な表現に整えるhumanize-koreanパイプライン（route_hintまたは--strict）を起動するスラッシュコマンド入口スキル。 | `MIT` | 6,882 | [`PASS_WITH_NOTES`](skills/humanize/AUDIT.md) (2026-12-02) |
| [Humanize Korean (Codex版)](skills/humanize-korean) | 翻訳調や機械的表現など85パターンを検出し、変更率ゲート付きで韓国語AI文章を自然な文体に整えるCodex CLI向けスキル。 | `MIT` | 6,882 | [`PASS_WITH_NOTES`](skills/humanize-korean/AUDIT.md) (2026-12-02) |
| [Humanize Redo（韓国語文章の再推敲）](skills/humanize-redo) | 既存の humanize-korean ワークスペース出力に対し、カテゴリ・段落・強度を指定して2次推敲や部分再実行を行う韓国語リライトスキル。 | `MIT` | 6,882 | [`PASS_WITH_NOTES`](skills/humanize-redo/AUDIT.md) (2026-12-02) |
| [Humanize Scan（韓国語AI文章診断）](skills/humanize-scan) | 実証的に判別力の高い6つのAI特有の表現シグナルで韓国語テキストを簡易診断し、全面的なリライトの必要性を判定するスキル。 | `MIT` | 6,882 | [`PASS`](skills/humanize-scan/AUDIT.md) (2026-12-02) |
| [Answer Me With HTML（ビジュアルHTML解説生成）](skills/answer-me-with-html) | Markdown原稿から図解・グラフ・ナレーション付き解説動画を含む自己完結型の1ページHTMLを自動生成するスキル。 | `MIT` | 6,766 | [`PASS_WITH_NOTES`](skills/answer-me-with-html/AUDIT.md) (2026-12-02) |
| [平易な言葉への言い換え（Bro）](skills/bro) | 直前のAI応答を専門用語なしの分かりやすい自然な言葉で簡潔に言い換えます。 | `MIT` | 5,673 | [`PASS_WITH_NOTES`](skills/bro/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-knowledge-base-notes"></a>
#### 📚 ナレッジベース・チーム連携 (13)

_Wiki、ノート管理、カレンダー・メール、チャット連携などの協業ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [JSON Canvas](skills/json-canvas) | テキスト・ファイル・リンク・グループノードやエッジ、配色、CJK対応レイアウトを備えたObsidian JSON Canvas（.canvas）ファイルを作成・編集します。 | `MIT` | 55,691 | [`PASS`](skills/json-canvas/AUDIT.md) (2026-12-02) |
| [Obsidian Bases](skills/obsidian-bases) | フィルター・数式・集計やテーブル／カード／リスト／カンバン／マップビューを備えたObsidian Bases（.base）YAMLファイルを作成・編集します。 | `MIT` | 55,691 | [`PASS`](skills/obsidian-bases/AUDIT.md) (2026-12-02) |
| [Obsidian CLI](skills/obsidian-cli) | 公式Obsidian CLIを使って起動中のObsidianボールトを操作し、ノート・タスク・プロパティ管理やプラグイン開発・デバッグを行います。 | `MIT` | 55,691 | [`PASS`](skills/obsidian-cli/AUDIT.md) (2026-12-02) |
| [Obsidian Headless](skills/obsidian-headless) | デスクトップアプリ不要のObsidian Headless（ob）を用い、コマンドラインからObsidianボールトの同期や公開を実行・設定します。 | `MIT` | 55,691 | [`PASS`](skills/obsidian-headless/AUDIT.md) (2026-12-02) |
| [Obsidian Markdown](skills/obsidian-markdown) | ウィキリンク、ブロックID、埋め込み、コールアウト、YAMLフロントマター、タグ、数式、Mermaidを用いたObsidian向けMarkdownを記述します。 | `MIT` | 55,691 | [`PASS`](skills/obsidian-markdown/AUDIT.md) (2026-12-02) |
| [Google カレンダー管理 (gws)](skills/gws-calendar) | gws CLI を通じて Google カレンダーの予定、ACL、空き時間照会、設定、監視チャンネルを管理するスキル。 | `Apache-2.0` | 32,600 | [`PASS_WITH_NOTES`](skills/gws-calendar/AUDIT.md) (2026-12-02) |
| [Google カレンダー予定一覧 (gws +agenda)](skills/gws-calendar-agenda) | 日付範囲やタイムゾーンを指定して全カレンダーの直近予定を読み取り専用で取得する gws 補助スキル。 | `Apache-2.0` | 32,600 | [`PASS_WITH_NOTES`](skills/gws-calendar-agenda/AUDIT.md) (2026-12-02) |
| [Google カレンダー予定作成](skills/gws-calendar-insert) | gws CLI を使って参加者・場所・説明・Google Meet リンク付きの Google カレンダー予定を作成します。 | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-calendar-insert/AUDIT.md) (2026-12-02) |
| [Google Chat 管理](skills/gws-chat) | gws CLI を使って Google Chat のスペース、メンバー、メッセージ、メディア添付ファイル、カスタム絵文字を管理します。 | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-chat/AUDIT.md) (2026-12-02) |
| [Google Chat メッセージ送信](skills/gws-chat-send) | gws CLI のヘルパーコマンドを使って Google Chat スペースにプレーンテキストメッセージを送信します。 | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-chat-send/AUDIT.md) (2026-12-02) |
| [GWS イベント](skills/gws-events) | gws CLI を使用して Google Workspace Events API のサブスクリプション管理、タスク更新のストリーミング、長時間実行操作を行います。 | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-events/AUDIT.md) (2026-12-02) |
| [ライブ投票・アンケートの進行](skills/live-polls) | 会議やワークショップで意思決定につながるライブ投票、ドット投票、自信度投票、クイズ、ワードクラウドを設計・進行します。 | `MIT` | 28,445 | [`PASS_WITH_NOTES`](skills/live-polls/AUDIT.md) (2026-12-02) |
| [ライブ Q&A 進行・FAQ 化](skills/live-qa) | 全社集会・ウェビナー・スプリントレビューでの匿名 Q&A の募集・モデレーション・回答、および担当者付きフォローアップ FAQ 化を支援します。 | `MIT` | 28,445 | [`PASS_WITH_NOTES`](skills/live-qa/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-data-analysis-visualization"></a>
#### 📊 データ分析・可視化 (5)

_データ探索、BIレポート、統計分析、インタラクティブグラフ生成。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [A/B テスト設計と分析](skills/ab-testing) | 仮説構築、サンプルサイズ・期間算出、ピーキング防止、統計的有意性と信頼区間の解釈、実験プレイブックを網羅した A/B・多変量テスト設計スキル。 | `MIT` | 63,864 | [`PASS`](skills/ab-testing/AUDIT.md) (2026-12-02) |
| [A/B テスト分析](skills/ab-test-analysis) | 統計的有意性検定、サンプルサイズ検証、信頼区間、ガードレール指標を用いて A/B テスト結果を評価し意思決定を支援するスキル。 | `MIT` | 28,445 | [`PASS`](skills/ab-test-analysis/AUDIT.md) (2026-12-02) |
| [コホート分析・リテンション探索](skills/cohort-analysis) | ユーザーエンゲージメントデータからコホート別の継続率、機能定着トレンド、離脱パターンを分析・可視化するスキル。 | `MIT` | 28,445 | [`PASS`](skills/cohort-analysis/AUDIT.md) (2026-12-02) |
| [Stripe BFCM ダッシュボード](skills/stripe-bfcm-dashboard) | Stripe MCPのAnalyticsとQuery Runs APIを使い、2026年BFCM期間の決済・顧客・継続収益ダッシュボードを構築します。 | `MIT` | 2,107 | [`PASS`](skills/stripe-bfcm-dashboard/AUDIT.md) (2026-12-02) |
| [Stripe BFCM 分析ダッシュボード](skills/stripe-stripe-bfcm-dashboard) | 接続された Stripe MCP アカウントから決済・顧客・MRR/ARR データを取得し、ブラックフライデー／サイバーマンデー向け分析ダッシュボードを生成します。 | `MIT` | 2,107 | [`PASS_WITH_NOTES`](skills/stripe-stripe-bfcm-dashboard/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-database-storage"></a>
#### 🗄️ データベース・ストレージ (6)

_SQL/NoSQLデータベース、ベクトルDB、オブジェクトストレージ、クラウドドライブ。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Google ドライブ管理](skills/gws-drive) | gws CLI を使って Google ドライブのファイル、フォルダ、権限、コメント、リビジョン、共有ドライブを管理します。 | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-drive/AUDIT.md) (2026-12-02) |
| [GWS Drive アップロード](skills/gws-drive-upload) | gws CLI を使用して MIME タイプ自動検出、カスタムファイル名、親フォルダ指定で Google Drive にファイルをアップロードします。 | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-drive-upload/AUDIT.md) (2026-12-02) |
| [SQL クエリ生成](skills/sql-queries) | 自然言語とデータベーススキーマから BigQuery・PostgreSQL・MySQL・Snowflake 向けの最適化された SQL クエリと解説を生成します。 | `MIT` | 28,445 | [`PASS`](skills/sql-queries/AUDIT.md) (2026-12-02) |
| [データベース最適化エキスパート](skills/database-optimizer) | EXPLAIN ANALYZE による実行計画分析、カバリング/部分インデックス設計、クエリ書き換え、PostgreSQL/MySQL チューニングを行います。 | `MIT` | 12,575 | [`PASS`](skills/database-optimizer/AUDIT.md) (2026-12-02) |
| [Supabase 開発・運用ガイド](skills/supabase) | Postgres、Auth、RLS セキュリティ、Edge Functions、Storage、CLI マイグレーション、MCP 接続トラブルシューティングを網羅する公式 Supabase スキル。 | `MIT` | 3,178 | [`PASS`](skills/supabase/AUDIT.md) (2026-12-02) |
| [Supabase Postgres ベストプラクティス](skills/supabase-postgres-best-practices) | インデックス設計、接続プーリング、RLS、スキーマ設計、ロック制御、EXPLAIN 解析を網羅した Supabase 公式 PostgreSQL 最適化ガイド。 | `MIT` | 3,178 | [`PASS`](skills/supabase-postgres-best-practices/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-devops-cloud-infra"></a>
#### ☁️ DevOps・クラウド基盤 (12)

_コンテナ、Kubernetes、クラウド/エッジ基盤、監視、デプロイ自動化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [CI/CD と自動化](skills/ci-cd-and-automation) | 品質ゲート付きCI/CDパイプライン、GitHub Actionsワークフロー、段階的ロールアウト、機能フラグ、安全なロールバック手順を設計。 | `MIT` | 121,920 | [`PASS`](skills/ci-cd-and-automation/AUDIT.md) (2026-12-02) |
| [Vercel デプロイガイド](skills/deploy-to-vercel) | Git 連携、Vercel CLI、または認証不要の一時プレビューデプロイでアプリを Vercel に公開するワークフロー。 | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/deploy-to-vercel/AUDIT.md) (2026-12-02) |
| [Vercel CLI（トークン認証）](skills/vercel-cli-with-tokens) | `VERCEL_TOKEN` を用いたトークン認証で Vercel CLI からデプロイ、環境変数、ドメイン、ログを管理するスキル。 | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/vercel-cli-with-tokens/AUDIT.md) (2026-12-02) |
| [Vercel Optimize（コスト・パフォーマンス監査）](skills/vercel-optimize) | Vercel CLI のメトリクスと静的スキャナーを用い、Next.js/SvelteKit/Nuxt/Astro アプリのコストと性能を監査するスキル。 | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/vercel-optimize/AUDIT.md) (2026-12-02) |
| [カオスエンジニアリング](skills/chaos-engineer) | 制御されたカオス実験、障害注入フレームワーク、影響範囲制御、ロールバック手順、ゲームデイ演習を設計します。 | `MIT` | 12,575 | [`PASS`](skills/chaos-engineer/AUDIT.md) (2026-12-02) |
| [クラウドアーキテクト](skills/cloud-architect) | AWS、Azure、GCP 向けにマルチクラウドアーキテクチャ、移行計画、災害復旧戦略、FinOps コスト最適化を設計します。 | `MIT` | 12,575 | [`PASS_WITH_NOTES`](skills/cloud-architect/AUDIT.md) (2026-12-02) |
| [AWS コンテキスト検出（Hugging Face Cloud）](skills/hf-cloud-aws-context-discovery) | AWS や SageMaker タスク開始前に、ローカルの有効な AWS プロファイル・リージョン・アカウント ID・呼び出し元 ARN・SSO ロール制約を検出するスキル。 | `Apache-2.0` | 11,456 | [`PASS_WITH_NOTES`](skills/hf-cloud-aws-context-discovery/AUDIT.md) (2026-12-02) |
| [SageMaker 用 Python 環境セットアップ](skills/hf-cloud-python-env-setup) | uv または venv を使って SageMaker / AWS 向けの隔離された Python 3.10–3.12 環境と最新の boto3・awscli を構築します。 | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-python-env-setup/AUDIT.md) (2026-12-02) |
| [SageMaker IAM 事前チェック](skills/hf-cloud-sagemaker-iam-preflight) | SageMaker デプロイ前に既存の実行ロールを検出・検証し、必要な場合のみ最小権限の IAM ロールを作成します。 | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-sagemaker-iam-preflight/AUDIT.md) (2026-12-02) |
| [Replica Deploy（本番公開チェックリスト）](skills/replica-deploy) | 事前ゲート検証、本番DB・環境変数設定、DNS・メール認証、Stripe本番化、OAuth設定、監視およびモバイル公開を網羅するデプロイ手順です。 | `MIT` | 11,165 | [`PASS`](skills/replica-deploy/AUDIT.md) (2026-12-02) |
| [EAS Hosting デプロイ](skills/eas-hosting) | Expo Web アプリと +api.ts ルートを EAS Hosting（Cloudflare Workers）へデプロイし、シークレットや独自ドメインを管理します。 | `MIT` | 4,278 | [`PASS`](skills/eas-hosting/AUDIT.md) (2026-12-02) |
| [EAS ワークフロー](skills/eas-workflows) | Expo プロジェクト向けの EAS CI/CD ワークフロー YAML の作成・編集・検証を支援し、公式スキーマと構文ドキュメントを参照します。 | `MIT` | 4,278 | [`PASS_WITH_NOTES`](skills/eas-workflows/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-git-project-management"></a>
#### 🌿 Git・プロジェクト管理 (6)

_GitHub/GitLab操作、Issue・タスク管理、リリース進行管理。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [開発ブランチの完了処理](skills/finishing-a-development-branch) | テスト通過を確認した上で、ローカルマージ・PR作成・保持の選択肢を提示し、安全なワークツリー後処理を行う Git ワークフロー。 | `MIT` | 330,792 | [`PASS`](skills/finishing-a-development-branch/AUDIT.md) (2026-12-02) |
| [Git Worktree 分離ワークスペース](skills/using-git-worktrees) | 既存のworktreeやサブモジュールを検出し、ネイティブツールまたはgit worktreeで作業環境を分離してベースラインテストを確認するスキル。 | `MIT` | 330,792 | [`PASS`](skills/using-git-worktrees/AUDIT.md) (2026-12-02) |
| [Git ワークフロー・バージョニング](skills/git-workflow-and-versioning) | トランクベース開発、アトミックコミット、並行エージェント向け Worktree 分離、セマンティックバージョニング、変更履歴作成を体系化するスキル。 | `MIT` | 122,142 | [`PASS`](skills/git-workflow-and-versioning/AUDIT.md) (2026-12-03) |
| [Atlassian MCP ガイド](skills/atlassian-mcp) | Jira の JQL クエリ、Confluence の CQL 検索、スプリント運用、OAuth/PAT 認証向け Atlassian MCP サーバーの設定と活用を案内します。 | `MIT` | 12,575 | [`PASS`](skills/atlassian-mcp/AUDIT.md) (2026-12-02) |
| [Commit-ko 韓国語コミット整形](skills/commit-ko) | Conventional Commitsの接頭辞や意味を保ったまま、AI生成の韓国語Gitコミットメッセージから翻訳調や硬い表現を取り除くスキル。 | `MIT` | 6,882 | [`PASS`](skills/commit-ko/AUDIT.md) (2026-12-02) |
| [Issue レポートのトリアージ](skills/triage-issue-reports) | Slack の不具合報告を調査・分類し、原因に基づくルーティング、重複排除、スレッド限定の結果投稿を行うフェイルクローズ型スキル。 | `MIT` | 5,673 | [`PASS`](skills/triage-issue-reports/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-ai-ml-model-ops"></a>
#### 🤖 AI/ML・モデル運用 (14)

_モデルハブ、データセット管理、ファインチューニング、評価・推論API。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [SageMaker デプロイプランナー](skills/hf-cloud-sagemaker-deployment-planner) | リアルタイム・ゼロスケール・非同期など Amazon SageMaker の最適な推論構成を選択し、GPU クォータを確認してデプロイを計画します。 | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-sagemaker-deployment-planner/AUDIT.md) (2026-12-02) |
| [SageMaker 本番デフォルトデプロイ](skills/hf-cloud-sagemaker-production-defaults) | 自動スケーリングと CloudWatch アラーム付きのリアルタイム／ゼロスケール／非同期 SageMaker エンドポイントを構築・テスト・削除します。 | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-sagemaker-production-defaults/AUDIT.md) (2026-12-02) |
| [SageMaker 推論コンテナイメージ選定](skills/hf-cloud-serving-image-selection) | LLM・埋め込み・リランカー・画像生成向けに最適な AWS DLC イメージ URI、CUDA AMI、環境変数設定を選定・ミラーリングします。 | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-serving-image-selection/AUDIT.md) (2026-12-02) |
| [Hugging Face モデル VRAM 見積もり (hf-mem)](skills/hf-mem) | 重みをダウンロードせずに、Safetensors・GGUF・ONNX 形式の Hugging Face モデルの必要 GPU VRAM とマルチ GPU 適合性を推定します。 | `Apache-2.0` | 11,456 | [`PASS_WITH_NOTES`](skills/hf-mem/AUDIT.md) (2026-12-02) |
| [Hugging Face ベストモデル検索](skills/huggingface-best) | 公式ベンチマークリーダーボード、パラメータ数、ライセンス、デバイスのメモリ制約をもとにタスク最適な Hugging Face モデルを検索・比較します。 | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-best/AUDIT.md) (2026-12-02) |
| [Hugging Face データセットビューア](skills/huggingface-datasets) | Dataset Viewer API を用いて Hugging Face データセットの検索・フィルタ・ページングや Parquet 取得を行い、データセットやトレースの作成・アップロードを支援します。 | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-datasets/AUDIT.md) (2026-12-02) |
| [Hugging Face LoRA Space ビルダー](skills/huggingface-lora-space-builder) | 画像・動画拡散パイプライン向けの Hugging Face LoRA モデルに合わせた ZeroGPU Gradio Space を設計・生成・公開・スモークテストします。 | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-lora-space-builder/AUDIT.md) (2026-12-02) |
| [Hugging Face Spaces 構築・運用](skills/huggingface-spaces) | ZeroGPU、永続バケット、Inference Providers を活用して Hugging Face Spaces 上の Gradio / Docker / Static アプリを作成・設定・デプロイ・デバッグします。 | `Apache-2.0` | 11,456 | [`PASS_WITH_NOTES`](skills/huggingface-spaces/AUDIT.md) (2026-12-02) |
| [Hugging Face Trackio 実験トラッキング](skills/huggingface-trackio) | TrackioのPython APIとCLIでML学習メトリクスを記録・可視化し、診断アラート送信やHugging Face Spacesへのダッシュボード同期を行うスキル。 | `Apache-2.0` | 11,456 | [`PASS_WITH_NOTES`](skills/huggingface-trackio/AUDIT.md) (2026-12-02) |
| [Hugging Face ビジョンモデル学習](skills/huggingface-vision-trainer) | TransformersとHugging Face JobsのクラウドGPUを使い、物体検出・画像分類・SAM/SAM2セグメンテーションモデルを学習・ファインチューニングします。 | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-vision-trainer/AUDIT.md) (2026-12-02) |
| [Hugging Face ZeroGPU 開発ガイド](skills/huggingface-zerogpu) | Hugging Face Spaces ZeroGPU上のGradio MLデモ向けに、@spaces.GPU、クォータ管理、Pickleプロセス分離、並行性、CUDAホイール制約を解説します。 | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-zerogpu/AUDIT.md) (2026-12-02) |
| [Transformers.js ML 推論ガイド](skills/transformers-js) | Transformers.jsを用いてブラウザやNode.js/Bun/Deno上でWebGPUまたはWASMによりNLP・画像・音声・マルチモーダルMLモデルを実行するスキル。 | `Apache-2.0` | 11,456 | [`PASS`](skills/transformers-js/AUDIT.md) (2026-12-02) |
| [TRL LLM ポストトレーニング](skills/trl-training) | Hugging Face TRLのPython APIやCLIを使い、SFT・DPO・GRPO・KTO・報酬モデル学習やvLLM連携によるLLMの事後学習を行うスキル。 | `Apache-2.0` | 11,456 | [`PASS`](skills/trl-training/AUDIT.md) (2026-12-02) |
| [Inference Optimisation（ローカルLLM推論最適化）](skills/inference-optimisation) | ローカル LLM 推論サーバー（vLLM、SGLang、llama.cpp 等）向けのハードウェア別性能最適化ワークフローと計測ハーネス。理論上限算出、対照実験、投機的デコード、KV キャッシュ最適化を網羅。 | `MIT` | 3,249 | [`PASS`](skills/inference-optimisation/AUDIT.md) (2026-12-06) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-security-compliance-audit"></a>
#### 🛡️ セキュリティ・コンプライアンス監査 (26)

_静的解析、サプライチェーン監査、シークレット検出、脆弱性トリアージ。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [APK レッドチームパイプライン](skills/apk-redteam-pipeline) | Android APK の取得、jadx 逆コンパイル、シークレット・JWT・Firebase 検査、証明書抽出、Frida 動的解析を網羅する認可済みセキュリティ評価手順。 | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/apk-redteam-pipeline/AUDIT.md) (2026-12-02) |
| [バグバウンティ手法と検証規律](skills/bb-methodology) | 5段階の非線形バグバウンティ・セキュリティ評価ワークフロー、思考フレームワーク、誤検知防止ゲートを提供するガイド。 | `MIT` | 32,109 | [`PASS`](skills/bb-methodology/AUDIT.md) (2026-12-02) |
| [Bugcrowd レポート作成戦術](skills/bugcrowd-reporting) | Bugcrowd 向けの VRT 分類選択、重大度変更申請、スコープ外反論テンプレート、チェーン報告、テスター衛生管理をまとめたガイド。 | `MIT` | 32,109 | [`PASS`](skills/bugcrowd-reporting/AUDIT.md) (2026-12-02) |
| [クラウド IAM セキュリティ深層評価](skills/cloud-iam-deep) | AWS・Azure・GCP・Kubernetes を対象に、認証情報の検証、IMDS チェック、権限昇格パス分析を行う認可済みクラウド IAM 評価手順。 | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/cloud-iam-deep/AUDIT.md) (2026-12-02) |
| [エンタープライズ VPN セキュリティ評価](skills/enterprise-vpn-attack) | SSL VPN アプライアンスの製品特定、CVE トリアージ、SAML メタデータ確認、AAA バックエンド識別を行う認可済み境界診断マトリクス。 | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/enterprise-vpn-attack/AUDIT.md) (2026-12-02) |
| [バグバウンティ証拠サニタイズ手順](skills/evidence-hygiene) | バグバウンティのPoC証拠を安全に取得・墨消しするための手順。Cookieのマスク、PIIの黒塗り、HAR/PCAP/Burp出力のサニタイズ、テスト認証情報のローテーションを解説。 | `MIT` | 32,109 | [`PASS`](skills/evidence-hygiene/AUDIT.md) (2026-12-02) |
| [脆弱性検証・PoC完了手法](skills/exploit-completion) | セキュリティ検証でPoCを途中で諦めず完遂する手法。3xxリダイレクト追跡、事前定義マーカーとのレスポンス差分確認、2回連続失敗時のアプローチ変更を解説。 | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/exploit-completion/AUDIT.md) (2026-12-02) |
| [API設定不備のセキュリティ診断](skills/hunt-api-misconfig) | 認可されたAPI診断向けに、マスアサインメント、プロトタイプ汚染、サーバー側パラメータ汚染、OData WAF回避、OpenAPI仕様露出の検証手法を解説。 | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/hunt-api-misconfig/AUDIT.md) (2026-12-02) |
| [ASP.NET・SharePoint脆弱性診断](skills/hunt-aspnet) | ASP.NET WebForms、WCF、SharePoint向けのセキュリティ診断手法。ViewState署名・暗号化確認、trace/ELMAH露出、Telerikフィンガープリンティングを解説。 | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/hunt-aspnet/AUDIT.md) (2026-12-02) |
| [アカウント乗っ取り(ATO)脆弱性診断](skills/hunt-ato) | パスワードリセット汚染、トークン漏洩、再認証なしのメール変更、JWT不備、OAuthリダイレクト問題など11のアカウント乗っ取り(ATO)経路を検証する認可診断ガイド。 | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/hunt-ato/AUDIT.md) (2026-12-02) |
| [AIエージェントスキル安全検査ガイド](skills/skill-inspector) | NVIDIA SkillSpectorによる静的スキャンと読み取り専用の意味的ソースレビュー、ピン留め済み成果物の検証を組み合わせ、AIスキルの安全性を導入前に監査します。 | `Apache-2.0` | 28,488 | [`PASS`](skills/skill-inspector/AUDIT.md) (2026-12-02) |
| [オフェンシブ API セキュリティテスト](skills/offensive-api-security) | OWASP API Top 10 2023、REST・gRPC・WebSocket 攻撃手法、SSRF 検証、検知指標を網羅した認可済みペネトレーションテスト向け API セキュリティ診断手法。 | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-api-security/AUDIT.md) (2026-12-02) |
| [オフェンシブ JWT セキュリティテスト](skills/offensive-jwt) | アルゴリズム混同、alg:none、弱い HMAC 総当たり、kid/jku/jwk インジェクション、タイミング攻撃と対策を網羅した JWT セキュリティ診断手法。 | `MIT` | 11,796 | [`PASS`](skills/offensive-jwt/AUDIT.md) (2026-12-02) |
| [オフェンシブ OAuth セキュリティテスト](skills/offensive-oauth) | redirect_uri バイパス、CSRF/state 不備、PKCE、スコープ昇格、トークンリプレイ、OAuth 2.1 強化策を網羅した OAuth 2.0/OIDC セキュリティ診断チェックリスト。 | `MIT` | 11,796 | [`PASS`](skills/offensive-oauth/AUDIT.md) (2026-12-02) |
| [Algorand脆弱性スキャナー (algorand-vulnerability-scanner)](skills/algorand-vulnerability-scanner) | AlgorandのTEAL/PyTealスマートコントラクトにおける11種の代表的な脆弱性パターンを網羅的に監査するスキル。 | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/algorand-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [監査コンテキスト構築 (audit-context-building)](skills/audit-context-building) | 脆弱性調査や脅威モデリングの前に、関数の前提条件・不変条件・依存関係を体系的に整理するセキュリティ監査準備スキル。 | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/audit-context-building/AUDIT.md) (2026-12-02) |
| [監査準備アシスタント](skills/audit-prep-assistant) | Trail of Bits のチェックリストに基づき、静的解析、テスト網羅率、ドキュメント整備で外部セキュリティ監査の準備を支援します。 | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/audit-prep-assistant/AUDIT.md) (2026-12-02) |
| [Cairo 脆弱性スキャナー](skills/cairo-vulnerability-scanner) | Cairo/StarkNet スマートコントラクトの felt252 オーバーフローや L1-L2 連携、リプレイ攻撃など6つの重大脆弱性を診断します。 | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/cairo-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [コード成熟度評価アシスタント](skills/code-maturity-assessor) | Trail of Bits の9カテゴリ評価基準に基づき、スマートコントラクトの成熟度を根拠付きで採点し改善計画を作成します。 | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/code-maturity-assessor/AUDIT.md) (2026-12-02) |
| [Cosmos 脆弱性スキャナー](skills/cosmos-vulnerability-scanner) | Cosmos SDK モジュールと CosmWasm コントラクトのコンセンサス停止・資産流出・IBC/EVM 脆弱性を網羅的に監査します。 | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/cosmos-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [スマートコントラクト設計ガイドライン助言](skills/guidelines-advisor) | Trail of Bits の開発指針に基づき、設計・アップグレード性・プロキシ・落とし穴・テスト体制を体系的にレビューします。 | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/guidelines-advisor/AUDIT.md) (2026-12-02) |
| [セキュア開発ワークフローガイド](skills/secure-workflow-guide) | Slither 解析、アップグレード/ERC検証、図示、ファジング、手動レビューの5段階でスマートコントラクトの安全性を高めます。 | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/secure-workflow-guide/AUDIT.md) (2026-12-02) |
| [Solana 脆弱性スキャナー](skills/solana-vulnerability-scanner) | Solana/Anchor プログラムの任意 CPI、PDA 検証不備、署名者・所有者チェック漏れなど6つの重大脆弱性を監査します。 | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/solana-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [Substrate 脆弱性スキャナー](skills/substrate-vulnerability-scanner) | Substrate/Polkadot の FRAME パレットを対象に、算術オーバーフロー、パニック DoS、不適切な Weight、Origin 検証不備など7つの重大脆弱性を監査します。 | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/substrate-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [トークン統合セキュリティアナライザー](skills/token-integration-analyzer) | Trail of Bits のチェックリストと24種以上の特殊トークンパターンに基づき、ERC20/ERC721 の実装およびプロトコル統合の安全性を分析します。 | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/token-integration-analyzer/AUDIT.md) (2026-12-02) |
| [Health（エージェント設定・保守性・安全性監査）](skills/tw93-health) | Claude/Codex/Piの設定ドリフト、フック・MCP構成、スキル供給網の安全性、AI保守性を監査・整理するスキル。機密情報の自動マスキングとパイプ実行ブロックを備えています。 | `MIT` | 7,672 | [`PASS_WITH_NOTES`](skills/tw93-health/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-finance-research-quant"></a>
#### 📈 金融リサーチ・市場分析 (12)

_財務諸表分析、バリュエーション、市場データ取得、投資リサーチ。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [トレーダー価格アラート](skills/trader-alerts) | NYSE取引時間・祝日カレンダーと遅延株価（Yahoo/Stooq）に基づき、損切り・利確・大引け前リマインダーを監視する注文非実行型アラートCLIスキル。 | `MIT` | 10,531 | [`PASS`](skills/trader-alerts/AUDIT.md) (2026-12-02) |
| [トレーダー決算アナリスト](skills/trader-analyst) | SEC EDGARのXBRL企業データと10-Q/10-K/8-K決算資料から、四半期ごとの売上・利益率・EPS・前年同期比成長率・TTM指標を抽出する分析スキル。 | `MIT` | 10,531 | [`PASS`](skills/trader-analyst/AUDIT.md) (2026-12-02) |
| [トレーダー注文チケット管理](skills/trader-broker) | 日次リスクチェック、単一注文ごとの明示的な承認記録、およびペーパートレード優先のAlpaca/IBKR連携手順を強制する注文チケット・約定台帳CLIスキル。 | `MIT` | 10,531 | [`PASS_WITH_NOTES`](skills/trader-broker/AUDIT.md) (2026-12-02) |
| [トレーダー予算・ポジションサイズ管理](skills/trader-budget) | 1回あたりの最大損失・保有比率上限・現金バッファ規則に基づき、発注せずに株式ブラケット注文や配分比率の株数を算出します。 | `MIT` | 10,531 | [`PASS`](skills/trader-budget/AUDIT.md) (2026-12-02) |
| [トレーダー・エントリータイマー](skills/trader-entry) | Yahoo Financeの1分・5分確定足からオープニングレンジブレイクや指定価格突破を監視し、発注せずにエントリー時刻を通知します。 | `MIT` | 10,531 | [`PASS`](skills/trader-entry/AUDIT.md) (2026-12-02) |
| [トレーダー・イグジット計画ツール](skills/trader-exit) | エントリー前にオープニングレンジ・価格・割合・ATRルールで損切りとR倍数利確目標を算出し、決済計画を作成します。 | `MIT` | 10,531 | [`PASS`](skills/trader-exit/AUDIT.md) (2026-12-02) |
| [トレーダー・ニュース＆8-K監視ツール](skills/trader-news) | ウォッチリストや保有銘柄について、Yahoo Financeの最新見出し・SEC EDGARの8-K提出書類・前日比変動率を追跡します。 | `MIT` | 10,531 | [`PASS`](skills/trader-news/AUDIT.md) (2026-12-02) |
| [米国議会株取引（PTR）トラッカー](skills/trader-pelosi) | 米下院書記局が公開するSTOCK法に基づく定期取引報告書（PTR）を取得・解析し、新規開示や取引内容を整理します。 | `MIT` | 10,531 | [`PASS`](skills/trader-pelosi/AUDIT.md) (2026-12-02) |
| [トレーダー・リスク検証ゲート](skills/trader-risk) | 注文提案が損切り・日次損失上限・時間帯・重複・PDT規則に適合するかを事前検証し、PASS/BLOCKと指紋を記録します。 | `MIT` | 10,531 | [`PASS`](skills/trader-risk/AUDIT.md) (2026-12-02) |
| [米国株チャートスキャナー](skills/trader-scanner) | Nasdaq Traderの銘柄一覧とYahoo Financeのデータを用い、日足テクニカル条件や5分足オープニングレンジブレイクをスキャンします。 | `MIT` | 10,531 | [`PASS`](skills/trader-scanner/AUDIT.md) (2026-12-02) |
| [トレード・タイムマシン](skills/trader-timemachine) | 過去60日分の5分足を用いたモンテカルロ再生と過去セッション検証により、デイトレード計画の目標・損切り到達確率を算出するスキル。 | `MIT` | 10,531 | [`PASS`](skills/trader-timemachine/AUDIT.md) (2026-12-02) |
| [Founder CFO（ユニットエコノミクス分析）](skills/founder-cfo) | 追跡可能なコスト入力に基づき、ユニットエコノミクス、損益分岐点、初年度月次キャッシュフロー、回収期間、価格・販売数感度分析を算出します。 | `MIT` | 5,664 | [`PASS`](skills/founder-cfo/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-agent-workflow-orchestration"></a>
#### 🔁 エージェントワークフロー・オーケストレーション (12)

_スキルルーティング規約、マルチハーネスツールマッピング、エージェント実行オーケストレーション。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Superpowers スキルルーティング規約](skills/using-superpowers) | 応答前のスキル優先確認と実行順序を定義し、Claude Code・Codex・Gemini CLI・Antigravity等へのツールマッピングを提供するスキル。 | `MIT` | 330,792 | [`PASS`](skills/using-superpowers/AUDIT.md) (2026-12-02) |
| [コンテキストエンジニアリング](skills/context-engineering) | ルールファイル、選択的コンテキスト投入、予算管理、信頼境界、セッション引き継ぎでAIエージェントの出力品質を最適化。 | `MIT` | 121,920 | [`PASS`](skills/context-engineering/AUDIT.md) (2026-12-02) |
| [並列機能開発オーケストレーション](skills/parallel-feature-development) | ファイル所有権の境界、インターフェース契約、垂直・水平スライス分割、マージ戦略によりマルチエージェントでの並列機能実装を調整します。 | `MIT` | 43,128 | [`PASS`](skills/parallel-feature-development/AUDIT.md) (2026-12-02) |
| [マルチエージェント・タスク調整戦略](skills/task-coordination-strategies) | 複雑な作業を並列タスクに分解し、依存関係グラフの設計、明確なタスク仕様作成、エージェントチーム間の負荷分散を行います。 | `MIT` | 43,128 | [`PASS`](skills/task-coordination-strategies/AUDIT.md) (2026-12-02) |
| [エージェントチーム通信プロトコル](skills/team-communication-protocols) | ダイレクトとブロードキャストの使い分け、計画承認フロー、チームメイト検出、グレースフルシャットダウンを扱う構造化通信プロトコルです。 | `MIT` | 43,128 | [`PASS`](skills/team-communication-protocols/AUDIT.md) (2026-12-02) |
| [エージェントチーム構成パターン](skills/team-composition-patterns) | チーム規模の指針、プリセットチーム構成、サブエージェントの役割選定、表示モード設定により最適なマルチエージェントチームを設計します。 | `MIT` | 43,128 | [`PASS`](skills/team-composition-patterns/AUDIT.md) (2026-12-02) |
| [EGM レビューループ](skills/egm-review-loop) | 複数の Goldfish サブエージェント監査役と Elephant 解決役を調整し、収束するまで設計文書レビューを反復実行します。 | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-review-loop/AUDIT.md) (2026-12-02) |
| [Leader (エージェント目標仕様書作成)](skills/leader) | 曖昧なアイデアを検証・停止条件・マルチエージェント境界付きの4000文字以内の/goal仕様書へ変換するスキル。 | `MIT` | 22,746 | [`PASS`](skills/leader/AUDIT.md) (2026-12-02) |
| [Neat Freak (知識・ルール・メモリ整合)](skills/neat-freak) | プロジェクト文書、CLAUDE.md/AGENTS.md規約、エージェント記憶をコードと本番の現状に一致させる知識整理スキル。 | `MIT` | 22,746 | [`PASS`](skills/neat-freak/AUDIT.md) (2026-12-02) |
| [PMスキルナビゲーター](skills/pm-skills-navigator) | 検証済み事項と仮定を整理して製品ライフサイクル上の現在地を判定し、最適なPMスキルと実行順序を提案するナビゲーションスキル。 | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/pm-skills-navigator/AUDIT.md) (2026-12-02) |
| [Arena 並列設計コンペ](skills/arena) | 複数のサブエージェントに同一課題を並列実行させ、別ベンダーの審査役で評価・最良案の統合と検証を行うオーケストレーションスキル。 | `MIT` | 5,673 | [`PASS`](skills/arena/AUDIT.md) (2026-12-02) |
| [Benny 自動化セットアップ](skills/setup-benny) | Benny のトリアージ・不具合再現自動化パックをリポジトリへ導入し、Slack・トラッカー・制御アダプタを設定するガイド。 | `MIT` | 5,673 | [`PASS_WITH_NOTES`](skills/setup-benny/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-agent-skill-authoring"></a>
#### 🧩 Agent スキル作成・テスト (13)

_AI エージェント用スキルの設計・構造化・発見性最適化およびテスト手法。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Superpowers スキル作成ガイド](skills/writing-skills) | テスト駆動手法による AI エージェント用スキルの設計・構造化・発見性最適化・サブエージェント検証ガイド（Graphviz 描画スクリプト付き）。 | `MIT` | 330,792 | [`PASS`](skills/writing-skills/AUDIT.md) (2026-12-02) |
| [Distilly](skills/distilly) | チャット、文書、メール、公開情報から再利用可能な人物プロファイルSkillやオーナー設定を生成します。 | `MIT` | 26,981 | [`PASS_WITH_NOTES`](skills/distilly/AUDIT.md) (2026-12-02) |
| [SkillOpt-Sleep (DSH)](skills/microsoft-skillopt-sleep) | 過去セッションを収集・リプレイし、ホールドアウト検証ゲート付きでSKILL.mdやAGENTS.mdを安全に自己改善するSkillOpt-Sleep連携スキル。 | `MIT` | 19,495 | [`PASS`](skills/microsoft-skillopt-sleep/AUDIT.md) (2026-12-02) |
| [SkillOpt-Sleep (Codex用)](skills/microsoft-skillopt-sleep-codex) | Codexの過去セッションから反復タスクを抽出し、ホールドアウト検証付きでスキルとメモリを最適化するスキル。 | `MIT` | 19,495 | [`PASS_WITH_NOTES`](skills/microsoft-skillopt-sleep-codex/AUDIT.md) (2026-12-02) |
| [SkillOpt-Sleep (Cursor用)](skills/microsoft-skillopt-sleep-cursor) | Cursorのローカルセッション履歴を分析・検証し、ホールドアウト評価付きでプロジェクトスキルを改善するスキル。 | `MIT` | 19,495 | [`PASS_WITH_NOTES`](skills/microsoft-skillopt-sleep-cursor/AUDIT.md) (2026-12-02) |
| [SkillOpt-Sleep (Claude Code用)](skills/skillopt-sleep) | 過去のClaude Codeセッションを再生・検証し、ホールドアウトゲート付きでCLAUDE.mdとSKILL.mdを改善する自己最適化スキル。 | `MIT` | 19,495 | [`PASS_WITH_NOTES`](skills/skillopt-sleep/AUDIT.md) (2026-12-02) |
| [Skill Builder (Skill Seekers プラグイン)](skills/skill-builder) | ドキュメント、GitHubリポジトリ、PDF、動画などを検出し、Skill Seekers MCPサーバーまたはCLIでAIスキルを構築するスキル。 | `MIT` | 15,402 | [`PASS_WITH_NOTES`](skills/skill-builder/AUDIT.md) (2026-12-02) |
| [Skill Seekers スキルビルダー](skills/skill-seekers) | Skill Seekers MCPサーバーを用いて、ドキュメントサイト、GitHubリポジトリ、PDF、動画をAIスキルに変換する手順を案内するスキル。 | `MIT` | 15,402 | [`PASS_WITH_NOTES`](skills/skill-seekers/AUDIT.md) (2026-12-02) |
| [PMスキルクリエイター](skills/pm-skill-creator) | 最大5つの対話的質問を通じて、PMフレームワークやメモを規約準拠のSKILL.mdドラフトへ構造化するスキル。 | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/pm-skill-creator/AUDIT.md) (2026-12-02) |
| [Health エージェント設定・保守性監査](skills/health) | Claude/Codex/Pi の設定ドリフト、フック・MCP、スキルのサプライチェーン安全性、AIコード保守性を監査・整理するスキル。 | `MIT` | 7,672 | [`PASS_WITH_NOTES`](skills/health/AUDIT.md) (2026-12-02) |
| [Automate Me（個人モードスキル生成）](skills/automate-me) | 現在ワークスペースの対話履歴とユーザー確認から作業スタイルを抽出し、個人用 -mode スキルを作成するガイド付きワークフロー。 | `MIT` | 5,673 | [`PASS`](skills/automate-me/AUDIT.md) (2026-12-02) |
| [形式検証スキル生成](skills/create-formal-verification-skill) | 対象コードに最適なTLA+やモデル検査などのプロジェクト固有スキルを生成し、意図的な破壊変更の検知まで検証します。 | `MIT` | 5,673 | [`PASS`](skills/create-formal-verification-skill/AUDIT.md) (2026-12-02) |
| [E2E検証スキル生成](skills/create-verification-skill) | リポジトリを調査して起動・疎通・操作・証跡取得・片付けを備えたプロジェクト固有の検証スキルと機能マップを生成・実証します。 | `MIT` | 5,673 | [`PASS`](skills/create-verification-skill/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-education-learning-guides"></a>
#### 🎓 教育・学習ガイド (2)

_製品オンボーディング、チュートリアル案内、コース推薦および学習リソース探索。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Claude Academy ガイド](skills/academy-guide) | Claude や関連製品の使い方を尋ねられた際、Anthropic 公式カタログから該当コース・チュートリアル・活用事例を推薦するスキル。 | `Apache-2.0` | 203,366 | [`PASS_WITH_NOTES`](skills/academy-guide/AUDIT.md) (2026-12-02) |
| [Google Classroom 管理](skills/gws-classroom) | gws CLI を使って Google Classroom のクラス、課題、名簿、招待、成績期間、ユーザープロファイルを管理します。 | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-classroom/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-critical-thinking-verification"></a>
#### 🧐 批判的思考・事実確認 (3)

_事実確認プロンプト、前提条件の検証、推論チェックおよびAI出力の吟味。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [批判的検証ナッジ (Discernment Nudge)](skills/discernment-nudge) | 実質的な助言や分析の末尾に2〜3個の具体的な確認質問を添え、利用者が事実確認・前提検証・文脈不足に気づけるよう支援します。 | `Apache-2.0` | 203,366 | [`PASS`](skills/discernment-nudge/AUDIT.md) (2026-12-02) |
| [Doubt-Driven Development（懐疑駆動開発）](skills/doubt-driven-development) | 重要な設計・実装判断を独立コンテキストの敵対的レビューにかけ、境界付き照合ループと任意・承認制のクロスモデル検証を行う検証プロトコル。 | `MIT` | 121,920 | [`PASS`](skills/doubt-driven-development/AUDIT.md) (2026-12-02) |
| [自律型リサーチ・プロトコル](skills/autonomous-investigation) | 質問予算、検索計画ゲート、Fact/Inference/Assumption ラベリング、比較可能な出力スキーマを備えた自律型AI調査プロトコル。 | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/autonomous-investigation/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-mcp-server-development"></a>
#### 🔌 MCP サーバー開発 (1)

_Model Context Protocol (MCP) サーバーの設計、SDK 実装、スキーマ検証、評価ハーネス構築に関するスキル。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [MCP サーバー開発・評価ガイド](skills/mcp-builder) | TypeScript (v1/v2) や Python (FastMCP) で高品質な MCP サーバーを設計・実装・評価するための開発ガイドと評価ハーネス。 | `Apache-2.0` | 203,366 | [`PASS`](skills/mcp-builder/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-prompt-engineering-evals"></a>
#### ✨ プロンプト設計・評価 (2)

_AI エージェントおよびスキルの設計・ベンチマーク評価・プロンプト/トリガー最適化のためのツール群。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Agent Skill 作成・評価オプティマイザー](skills/skill-creator) | 構造化評価、ブラインド比較、HTML レビュービューア、トリガー説明チューニングを通じて Agent Skill を作成・ベンチマーク・継続改善するスキル。 | `Apache-2.0` | 203,366 | [`PASS`](skills/skill-creator/AUDIT.md) (2026-12-02) |
| [Prompt Master](skills/prompt-master) | 14種のツール別テンプレートに振り分け、スコープや根拠付けの制約を適用し、無駄なトークンを削減するプロンプト設計スキル。 | `MIT` | 16,511 | [`PASS`](skills/prompt-master/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-mobile-app-development"></a>
#### 📱 モバイルアプリ開発 (23)

_iOS、Android、React Native、Expo などのモバイルアプリ開発とパフォーマンス最適化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Expo / React Native アニメーション実装](skills/animate-expo) | Reanimated・Gesture Handler・Expo Router・Hapticsを用い、UIスレッド上で60〜120fpsの滑らかなモバイルアニメーションとジェスチャーを実装するスキル。 | `MIT` | 61,969 | [`PASS`](skills/animate-expo/AUDIT.md) (2026-12-02) |
| [React Native & Expo ベストプラクティス](skills/react-native-skills) | FlashList 仮想化、Reanimated アニメーション、ネイティブナビゲーション、UI 最適化を扱う React Native / Expo ガイド。 | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/react-native-skills/AUDIT.md) (2026-12-02) |
| [Appllama モバイルアプリ設計スキル](skills/appllama-app-design-skill) | Apple HIG 準拠、セマンティックカラー、Reanimated モーション、シミュレーター動画検証を備えた Expo / React Native 画面実装ガイド。 | `MIT` | 5,747 | [`PASS`](skills/appllama-app-design-skill/AUDIT.md) (2026-12-02) |
| [Appllama 活用スキル](skills/appllama-usage) | Appllama MCP を活用し、人気モバイルアプリの画面・導線・UI要素を調査して高品質なモバイル画面構築へ活かすための実践ガイド。 | `MIT` | 5,747 | [`PASS`](skills/appllama-usage/AUDIT.md) (2026-12-02) |
| [Expo ネイティブモジュール移行](skills/expo-migrate-module) | Apple/Swift 製 Expo ネイティブモジュールを Modules API 1.0 DSL から 2.0 マクロ API（@ExpoModule / @JS / @Event / @SharedObject / @Record）へ JS/TS 契約を保ったまま移行するスキル。 | `MIT` | 4,290 | [`PASS`](skills/expo-migrate-module/AUDIT.md) (2026-12-04) |
| [EAS アプリストア公開](skills/eas-app-stores) | EAS を使って iOS/Android アプリをビルドし、TestFlight、App Store、Google Play へ提出します。 | `MIT` | 4,278 | [`PASS`](skills/eas-app-stores/AUDIT.md) (2026-12-02) |
| [Expo Simulators (EAS Simulator)](skills/eas-simulator) | クラウド上のリモート iOS/Android シミュレータでアプリを実行・操作し、ブラウザプレビューや Fast Refresh で検証します。 | `MIT` | 4,278 | [`PASS_WITH_NOTES`](skills/eas-simulator/AUDIT.md) (2026-12-02) |
| [EAS Update (OTA 更新)](skills/eas-update) | expo-updates と EAS CLI を用いて OTA JavaScript/アセット更新の設定・配信・テスト・デバッグを行います。 | `MIT` | 4,278 | [`PASS`](skills/eas-update/AUDIT.md) (2026-12-02) |
| [EAS Update インサイト](skills/eas-update-insights) | 公開済み EAS Update の健全性（クラッシュ率、インストール数、ユニークユーザー数、ペイロードサイズ、OTA 比率）を確認します。 | `MIT` | 4,278 | [`PASS_WITH_NOTES`](skills/eas-update-insights/AUDIT.md) (2026-12-02) |
| [Expo アニメーション](skills/expo-animation) | Reanimated、Gesture Handler、Expo Router、expo-haptics を用いて滑らかな React Native / Expo モバイルアニメーションを実装します。 | `MIT` | 4,278 | [`PASS`](skills/expo-animation/AUDIT.md) (2026-12-02) |
| [Expo App Clip](skills/expo-app-clip) | Expo アプリに iOS App Clip ターゲットを追加し、AASA 設定、関連ドメイン、Smart App Banner、TestFlight 配布までを構成します。 | `MIT` | 4,278 | [`PASS_WITH_NOTES`](skills/expo-app-clip/AUDIT.md) (2026-12-02) |
| [Expo ブラウンフィールド統合](skills/expo-brownfield) | 既存の iOS / Android ネイティブアプリへ Expo と React Native を組み込むための設計・実装ガイド（分離型 AAR/XCFramework・統合型対応）。 | `MIT` | 4,278 | [`PASS`](skills/expo-brownfield/AUDIT.md) (2026-12-02) |
| [Expo データ取得・通信](skills/expo-data-fetching) | Expo アプリにおける fetch、React Query、認証トークン管理、オフライン対応、リクエストキャンセル、Expo Router ローダーの実装・デバッグを支援します。 | `MIT` | 4,278 | [`PASS`](skills/expo-data-fetching/AUDIT.md) (2026-12-02) |
| [Expo 開発クライアント](skills/expo-dev-client) | 実機でのネイティブコード検証向けに、ローカルまたはEAS Build・TestFlight経由でExpo開発クライアントをビルド・配布します。 | `MIT` | 4,278 | [`PASS`](skills/expo-dev-client/AUDIT.md) (2026-12-02) |
| [Expo DOM コンポーネント](skills/expo-dom) | Expoの 'use dom' ディレクティブを使い、ネイティブのWebViewとWeb上でReactのWebコードをそのまま動作させます。 | `MIT` | 4,278 | [`PASS`](skills/expo-dom/AUDIT.md) (2026-12-02) |
| [Expo サンプル集](skills/expo-examples) | 公式 expo/examples の各種連携テンプレートを検索・参照して既存アプリへ安全に組み込み、または @expo/agent-cli で新規作成します。 | `MIT` | 4,278 | [`PASS`](skills/expo-examples/AUDIT.md) (2026-12-02) |
| [Expo ネイティブモジュール](skills/expo-module) | Swift・Kotlin・TypeScriptを用いたExpo Modules APIでネイティブモジュールやビュー、ライフサイクルフック、Config Pluginを開発します。 | `MIT` | 4,278 | [`PASS`](skills/expo-module/AUDIT.md) (2026-12-02) |
| [Expo 概要・タスクルーター](skills/expo-overview) | Expo および EAS タスクのエントリーポイント。SDK バージョン判定、共通セットアップ規則適用、適切な leaf スキルへの振り分けを行います。 | `MIT` | 4,278 | [`PASS`](skills/expo-overview/AUDIT.md) (2026-12-02) |
| [Expo プロジェクト構成](skills/expo-project-structure) | 新規 Expo Router アプリ向けの推奨ディレクトリ構成ガイド。routes 専用の src/app、screens、components、サーバーコード分離を定義します。 | `MIT` | 4,278 | [`PASS`](skills/expo-project-structure/AUDIT.md) (2026-12-02) |
| [Expo Router ナビゲーション](skills/expo-router) | Expo Router のファイルベースルーティング、NativeTabs、ネイティブ Stack、モーダル、フォームシート、ヘッダー検索バーの実装ガイドです。 | `MIT` | 4,278 | [`PASS`](skills/expo-router/AUDIT.md) (2026-12-02) |
| [Expo UI (@expo/ui)](skills/expo-ui) | @expo/ui を用いた SwiftUI / Jetpack Compose ネイティブ UI 構築ガイド。ユニバーサルコンポーネントと型定義検査スクリプトを提供します。 | `MIT` | 4,278 | [`PASS`](skills/expo-ui/AUDIT.md) (2026-12-02) |
| [Expo SDK アップグレード](skills/expo-upgrade) | Expo SDK のアップグレード、依存関係の修復、React 19 / React Compiler 対応、非推奨パッケージ移行のための手順ガイドです。 | `MIT` | 4,278 | [`PASS`](skills/expo-upgrade/AUDIT.md) (2026-12-02) |
| [Web から Expo ネイティブ移行](skills/expo-web-to-native) | Next.js・Vite などの Web React アプリを段階的に Expo ネイティブ iOS/Android アプリへ移行・再設計する実践ガイドです。 | `MIT` | 4,278 | [`PASS`](skills/expo-web-to-native/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-academic-research-papers"></a>
#### 📑 学術研究・論文 (1)

_学術論文の検索、arXiv・PDF・Markdown 閲覧、書誌メタデータ取得、研究文献ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Hugging Face 論文ページ連携](skills/huggingface-papers) | Hugging Face Paper Pages や arXiv の論文を Markdown で取得し、構造化メタデータや関連モデル・データセット・Space を検索・照会します。 | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-papers/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-monitoring-observability"></a>
#### 📡 監視・オブザーバビリティ (3)

_アプリケーション性能監視（APM）、テレメトリ計測、メトリクス照会、エラー追跡、分散トレーシング。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Observability and Instrumentation（可観測性・計装）](skills/observability-and-instrumentation) | 本番環境向けの可観測性計装ガイド。相関 ID 付き構造化 JSON ログ、RED/USE メトリクス、OpenTelemetry 分散トレース、症状ベースのアラートとランブック設計を網羅。 | `MIT` | 122,891 | [`PASS`](skills/observability-and-instrumentation/AUDIT.md) (2026-12-06) |
| [Google Workspace 管理レポート (gws)](skills/gws-admin-reports) | gws CLI 経由で Google Workspace Admin SDK の監査ログ、利用状況レポート、通知チャンネルを操作するスキル。 | `Apache-2.0` | 32,600 | [`PASS_WITH_NOTES`](skills/gws-admin-reports/AUDIT.md) (2026-12-02) |
| [EAS Observe 監視・計測](skills/eas-observe) | expo-observe を導入し、EAS CLI で起動・画面遷移・イベント・エラー・ネットワークトレースを調査します。 | `MIT` | 4,278 | [`PASS`](skills/eas-observe/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-payment-ecommerce"></a>
#### 💳 決済・EC・課金基盤 (17)

_決済処理、請求・課金、チェックアウト、マーケットプレイス送金、KYC 本人確認、EC 収益ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Amazonリスティング競合分析スキル](skills/amazon-listing-competitor-analysis-skill) | BrowserAct APIでAmazon商品のASINデータを抽出し、SEO・コピー・画像・レビューのギャップと戦略的機会を分析します。 | `MIT` | 6,454 | [`PASS`](skills/amazon-listing-competitor-analysis-skill/AUDIT.md) (2026-12-02) |
| [Stripe Connect 構成レコメンド](skills/connect-recommend) | ビジネスモデルとコードベースを分析し、Stripe Connect のアカウント構成、課金パターン、負債責任、埋め込みコンポーネントを提案します。 | `MIT` | 2,107 | [`PASS`](skills/connect-recommend/AUDIT.md) (2026-12-02) |
| [Stripe Connect 本人確認要件照会](skills/connect-required-verification-information) | プラットフォーム国、アカウント国、事業形態、ケイパビリティ別に Stripe Connect のオンボーディング・KYC 必要情報を照会します。 | `MIT` | 2,107 | [`PASS`](skills/connect-required-verification-information/AUDIT.md) (2026-12-02) |
| [Metronome 従量課金・Stripe 連携ガイド](skills/metronome) | イベント取り込み、課金メトリクス、契約・レートカード、クレジット管理、Stripe 請求書同期まで Metronome の従量課金実装を支援します。 | `MIT` | 2,107 | [`PASS`](skills/metronome/AUDIT.md) (2026-12-02) |
| [Stripe Apps 開発ガイド](skills/stripe-apps) | Stripe Apps、Dashboard UI拡張、スクリプト拡張、バックエンド、Webhook、Secret Storeの設計と構築を支援します。 | `MIT` | 2,107 | [`PASS`](skills/stripe-apps/AUDIT.md) (2026-12-02) |
| [Stripe 実装ベストプラクティス](skills/stripe-best-practices) | Checkout、PaymentIntents、Connect v2、Billing、Metronome、Stripe Tax、Treasuryを網羅する公式設計・セキュリティ指針。 | `MIT` | 2,107 | [`PASS`](skills/stripe-best-practices/AUDIT.md) (2026-12-02) |
| [Stripe Connect 構成レコメンド](skills/stripe-connect-recommend) | 事業URLや説明、コードベースを基に最適な Stripe Connect v2 構成、課金パターン、手数料負担、埋め込みコンポーネントを提案します。 | `MIT` | 2,107 | [`PASS`](skills/stripe-connect-recommend/AUDIT.md) (2026-12-02) |
| [Stripe Connect 本人確認要件チェッカー](skills/stripe-connect-required-verification-information) | Stripe 公式ドキュメント API を参照し、国・事業形態・機能ごとの Connect アカウント KYC/KYB 提出要件を正確に解決します。 | `MIT` | 2,107 | [`PASS`](skills/stripe-connect-required-verification-information/AUDIT.md) (2026-12-02) |
| [Stripe ドキュメント検索](skills/stripe-docs) | Stripe CLIの `stripe docs` を使って、制限付きドキュメントを含むStripe公式文書やAPIリファレンスを端末から検索・閲覧します。 | `MIT` | 2,107 | [`PASS`](skills/stripe-docs/AUDIT.md) (2026-12-02) |
| [Stripe 実装プランナー](skills/stripe-implementation-planner) | ビジネスモデルや決済要件に基づき、`stripe tools plan` CLIやMCPで最適なStripe製品選定と連携構成を設計します。 | `MIT` | 2,107 | [`PASS`](skills/stripe-implementation-planner/AUDIT.md) (2026-12-02) |
| [Stripe & Metronome 従量課金ガイド](skills/stripe-metronome) | Metronome の従量課金設計、イベント取り込み、契約・レートカード、クレジット管理、Stripe 請求書連携の実装をガイドします。 | `MIT` | 2,107 | [`PASS_WITH_NOTES`](skills/stripe-metronome/AUDIT.md) (2026-12-02) |
| [Stripe Pay 企業間送金](skills/stripe-pay) | `stripe pay` とStripe Directoryを用い、事前確認・ドライラン保護付きで他のStripe事業者へ送金や決済リンク取得を行います。 | `MIT` | 2,107 | [`PASS_WITH_NOTES`](skills/stripe-pay/AUDIT.md) (2026-12-02) |
| [Stripe Apps & 拡張機能開発](skills/stripe-stripe-apps) | Stripe Apps、ダッシュボード UI 拡張、スクリプト拡張、カスタムワークフローアクション、認証・Secret Store の開発と公開を支援します。 | `MIT` | 2,107 | [`PASS`](skills/stripe-stripe-apps/AUDIT.md) (2026-12-02) |
| [Stripe 統合ベストプラクティス](skills/stripe-stripe-best-practices) | Checkout Sessions、PaymentIntents、Connect v2、Billing、Tax、Treasury、API キーや Webhook のセキュリティベストプラクティスを案内します。 | `MIT` | 2,107 | [`PASS`](skills/stripe-stripe-best-practices/AUDIT.md) (2026-12-02) |
| [Stripe ドキュメント検索](skills/stripe-stripe-docs) | 公式 Stripe CLI を使って Stripe ドキュメント、API リファレンス、限定ドキュメントをターミナルから検索・閲覧するスキル。 | `MIT` | 2,107 | [`PASS`](skills/stripe-stripe-docs/AUDIT.md) (2026-12-02) |
| [Stripe 実装プランナー](skills/stripe-stripe-implementation-planner) | ビジネスモデルや決済要件に基づき、Stripe CLI の `stripe tools plan` を用いて最適な Stripe 製品構成と導入設計を立案するスキル。 | `MIT` | 2,107 | [`PASS`](skills/stripe-stripe-implementation-planner/AUDIT.md) (2026-12-02) |
| [Stripe Pay 送金ワークフロー](skills/stripe-stripe-pay) | 公式 Stripe CLI（`stripe directory` / `stripe pay`）を使い、事前確認とドライランを徹底した上で他の Stripe 事業者へ送金するスキル。 | `MIT` | 2,107 | [`PASS_WITH_NOTES`](skills/stripe-stripe-pay/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-seo-search-marketing"></a>
#### 🧭 SEO・AI検索・ASO最適化 (11)

_テクニカルSEO監査、キーワード調査、順位トラッキング、Search Console分析、AI検索対策（AEO/GEO）、ASO最適化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [AI検索最適化 (AI SEO / AEO・GEO)](skills/ai-seo) | ChatGPT、Perplexity、Google AI OverviewsなどのAI検索で引用・推薦されるためのサイト構造化とコンテンツ最適化を支援。 | `MIT` | 63,864 | [`PASS`](skills/ai-seo/AUDIT.md) (2026-12-02) |
| [アプリストア最適化 (ASO Audit)](skills/aso) | Apple App Store・Google Playの掲載情報を監査・最適化。タイトル、キーワード、スクリーンショット、評価、競合比較を評価。 | `MIT` | 63,864 | [`PASS`](skills/aso/AUDIT.md) (2026-12-02) |
| [AI検索可視性分析（GEO/AEO）](skills/ai-visibility) | GA4のリファラーデータとGSCを用いて、ChatGPT・Perplexity・Claude・Geminiからの実流入と引用ページを分析するSEO/GEOスキル。 | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/ai-visibility/AUDIT.md) (2026-12-02) |
| [被リンクプロフィール診断](skills/backlink-check) | DataForSEO・Ahrefs・SemrushとGA4データを用い、ドメインの被リンク状況、アンカー分布、競合とのリンクギャップを分析するSEOスキル。 | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/backlink-check/AUDIT.md) (2026-12-02) |
| [競合キーワードギャップ分析](skills/competitor-gap) | DataForSEO等の競合順位データと自サイトのGSC実データを比較し、未獲得・劣位キーワードを優先順位付けするSEOスキル。 | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/competitor-gap/AUDIT.md) (2026-12-02) |
| [SERP準拠SEOコンテンツブリーフ作成](skills/content-brief) | 実際のGoogle上位記事・Google広告キーワード指標・GSC内部リンクデータを基に、構成案とメタ情報を生成するSEOブリーフスキル。 | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/content-brief/AUDIT.md) (2026-12-02) |
| [キーワードリサーチ](skills/keyword-research) | Google広告の検索ボリューム・CPC、Search Consoleの順位、DataForSEOの検索意図データを用いて、優先度付きのコンテンツクラスターを作成するキーワード調査スキル。 | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/keyword-research/AUDIT.md) (2026-12-02) |
| [検索順位トラッキング](skills/rank-tracking) | Google Search Consoleの実データを使い、2期間の間でクエリやページの順位変動（上昇・下落・新規・消失）を比較分析するランクトラッキングスキル。 | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/rank-tracking/AUDIT.md) (2026-12-02) |
| [SEOサイト監査](skills/seo-audit) | Google Search ConsoleとGA4の実データを分析し、インデックス状況、トラフィック減少ページ、CTR異常、カニバリゼーションを診断するSEO監査スキル。 | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/seo-audit/AUDIT.md) (2026-12-02) |
| [SEO対広告の重複分析](skills/seo-vs-ads) | Google広告の検索語句とSearch Consoleの自然検索順位を突き合わせ、重複課金しているブランドワードや無駄な広告費、コンテンツの空白領域を特定します。 | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/seo-vs-ads/AUDIT.md) (2026-12-02) |
| [SEO ドメイン移行・リダイレクト設計](skills/domain-migration) | 検索順位を損なわずドメイン変更やサブドメイン統合を行うための 1 対 1 リダイレクト設計、Canonical/Schema 切替、検証スクリプト実行をガイドします。 | `MIT` | 2,372 | [`PASS_WITH_NOTES`](skills/domain-migration/AUDIT.md) (2026-12-12) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-marketing-analytics"></a>
#### 📈 マーケティング・プロダクト分析 (2)

_イベント計測設計、GA4/GTM/PostHog 実装、UTM 管理、マーケティングアトリビューション分析。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [マーケティング・計測アナリティクス (Analytics)](skills/analytics) | GA4、GTM、Mixpanel、PostHog向けの計測計画設計・監査、UTM命名規則、コンバージョン検証ルールを体系的に支援。 | `MIT` | 63,864 | [`PASS`](skills/analytics/AUDIT.md) (2026-12-02) |
| [マーケティング帰属分析 (Attribution)](skills/attribution) | マルチタッチ帰属モデル、MMM、インクリメンタリティ検証、自己申告調査、ファーストパーティID統合による収益貢献分析を支援。 | `MIT` | 63,864 | [`PASS`](skills/attribution/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-marketing-growth"></a>
#### 🚀 マーケティング・グロース (9)

_ブランド設計、ポジショニング、B2Bアウトバウンド、コミュニティ主導の成長、競合分析、コピーライティング、顧客獲得ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [広告クリエイティブ制作（Ad Creative）](skills/ad-creative) | Google・Meta・LinkedIn・TikTok 向けの広告コピー、静止画・動画フォーマット、フック設計、自己完結型 HTML レビューページ生成を体系化したパフォーマンス広告スキル。 | `MIT` | 63,864 | [`PASS_WITH_NOTES`](skills/ad-creative/AUDIT.md) (2026-12-02) |
| [有料広告運用・最適化 (Paid Ads)](skills/ads) | Google、Meta、LinkedInの有料広告キャンペーンを企画・監査・最適化。回収期間計算やRSA仕様、厳格な判断ガードレールを網羅。 | `MIT` | 63,864 | [`PASS`](skills/ads/AUDIT.md) (2026-12-02) |
| [解約防止・リテンション (Churn Prevention)](skills/churn-prevention) | 解約フロー、離脱アンケート、動的リテンションオファー、ヘルススコア、決済失敗リカバリ（ダニング）でSaaS解約率を低減。 | `MIT` | 63,864 | [`PASS`](skills/churn-prevention/AUDIT.md) (2026-12-02) |
| [共同マーケティング提携 (Co-Marketing)](skills/co-marketing) | SaaSの共同マーケティングパートナー探索、適合性評価、共催ウェビナーや共同コンテンツ等のキャンペーン設計・合意形成を支援。 | `MIT` | 63,864 | [`PASS`](skills/co-marketing/AUDIT.md) (2026-12-02) |
| [コールドメール営業・アウトバウンド作成](skills/cold-email) | 到達率やDNSウォームアップ、法令順守に配慮しつつ、自然なB2Bコールドメールやフォローアップ、返信対応を作成するスキル。 | `MIT` | 63,864 | [`PASS`](skills/cold-email/AUDIT.md) (2026-12-02) |
| [コミュニティマーケティング戦略](skills/community-marketing) | Discord・Slack・フォーラム等でのオンラインコミュニティの立ち上げ、活性化、アンバサダー施策、健全性指標を設計するスキル。 | `MIT` | 63,864 | [`PASS`](skills/community-marketing/AUDIT.md) (2026-12-02) |
| [競合プロファイリング・市場調査](skills/competitor-profiling) | サイトスクレイピングとSEO・市場データを組み合わせ、観察事実と推論を明確に分けて日付付きの競合分析ドキュメントを作成するスキル。 | `MIT` | 63,864 | [`PASS`](skills/competitor-profiling/AUDIT.md) (2026-12-02) |
| [Founder Brand（ブランド設計）](skills/founder-brand) | 商標・ドメイン確認を含む事業ネーミング、ブランドボイス、タグライン、市場ポジショニングに沿ったビジュアル設計ブリーフを作成します。 | `MIT` | 5,664 | [`PASS`](skills/founder-brand/AUDIT.md) (2026-12-02) |
| [Founder Marketing（マーケティング計画）](skills/founder-marketing) | 消費者パネルと競合調査をもとにポジショニング、獲得チャネル、10個のフックを含む30日間ローンチ施策、CAC予算上限を策定します。 | `MIT` | 5,664 | [`PASS`](skills/founder-marketing/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-personal-productivity"></a>
#### ✅ 個人の生産性・集中支援 (1)

_認知アクセシビリティ、ADHD向け出力フォーマット、集中支援、個人のタスク実行ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [ADHD向けアクション優先出力モード](skills/i-have-adhd) | 最初の一手・番号付き手順・具体的な所要時間・進捗の再提示・5件上限リストで、ADHDの読み手が即行動しやすい形式で出力するスキル。 | `MIT` | 63,401 | [`PASS`](skills/i-have-adhd/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-backend-api-development"></a>
#### ⚙️ バックエンド・API開発 (4)

_バックエンドサービス構築、REST/GraphQL API 設計、ルーティング、バリデーション、サーバーサイドフレームワークのパターン。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [API 設計原則 (REST & GraphQL)](skills/api-design-principles) | リソース設計、ページネーション、DataLoader、バージョニング、エラー処理、FastAPI テンプレートを網羅した REST/GraphQL 設計ガイド。 | `MIT` | 43,128 | [`PASS`](skills/api-design-principles/AUDIT.md) (2026-12-02) |
| [FastAPI プロジェクトテンプレート](skills/fastapi-templates) | 非同期 SQLAlchemy、DI、JWT/Argon2 認証、pytest フィクスチャを備えた本番向け FastAPI テンプレート集。 | `MIT` | 43,128 | [`PASS`](skills/fastapi-templates/AUDIT.md) (2026-12-02) |
| [C# 開発者](skills/csharp-developer) | ASP.NET Core Minimal API、Entity Framework Core、Blazor、非同期キャンセル制御、Span<T> 最適化を用いた .NET 10+ 開発を支援します。 | `MIT` | 12,575 | [`PASS`](skills/csharp-developer/AUDIT.md) (2026-12-02) |
| [Replica バックエンド実装スキル](skills/replica-backend) | 認証、DB マイグレーション、行レベルアクセス制御、Stripe Webhook、トランザクションメール、ジョブ、セキュリティ点検を含むバックエンド構築ガイド。 | `MIT` | 11,165 | [`PASS`](skills/replica-backend/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-product-management"></a>
#### 🎯 プロダクトマネジメント・戦略 (7)

_プロダクト戦略、PRD 作成、OKR 策定、JTBD 分析、バックログ仕様化、プロダクト実行支援。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [チーム OKR ブレインストーミング](skills/brainstorm-okrs) | 企業戦略に沿った定性的な目標（Objective）と測定可能な成果指標（Key Result）を含む 3 案のチーム OKR を策定します。 | `MIT` | 28,445 | [`PASS`](skills/brainstorm-okrs/AUDIT.md) (2026-12-02) |
| [PRD 作成ガイド](skills/create-prd) | 市場セグメント、6 要素の JTBD バリュープロポジション、OKR、リリース範囲を備えた簡潔な 8 章構成の PRD を作成します。 | `MIT` | 28,445 | [`PASS`](skills/create-prd/AUDIT.md) (2026-12-02) |
| [ジョブストーリー作成](skills/job-stories) | 「When [状況], I want to [動機], so I can [成果]」形式の JTBD ジョブストーリーと測定可能な受け入れ基準を作成します。 | `MIT` | 28,445 | [`PASS`](skills/job-stories/AUDIT.md) (2026-12-02) |
| [PoL検証プローブアドバイザー](skills/pol-probe-advisor) | 仮説・リスク・リソースに応じて、実現性確認やタスクテスト、物語プロトタイプなど最適なPoL検証手法を選定する対話型スキル。 | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/pol-probe-advisor/AUDIT.md) (2026-12-02) |
| [ポジショニング・ステートメント作成](skills/positioning-statement) | ジェフリー・ムーアのフレームワークに基づき、対象顧客・未充足ニーズ・カテゴリ・提供価値・競合との差別化を明確化するスキル。 | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/positioning-statement/AUDIT.md) (2026-12-02) |
| [ポジショニング・ワークショップ](skills/positioning-workshop) | 対話型の5問形式で対象顧客・課題・カテゴリ・便益・競合差別化を掘り下げ、明確なポジショニング声明を策定するワークショップスキル。 | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/positioning-workshop/AUDIT.md) (2026-12-02) |
| [AI製品レコメンデーション・キャンバス](skills/recommendation-canvas) | AIプロダクト構想を成果指標・仮説・ポジショニング・PESTELリスク・価値根拠の観点から構造化し、投資判断資料を作成するスキル。 | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/recommendation-canvas/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-os-system-utilities"></a>
#### 🖥️ OS・システムユーティリティ (1)

_ローカルOS診断、ディスク容量分析、キャッシュ整理、デスクトップ保守ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [ストレージ分析・クリーンアップアシスタント](skills/storage-analyzer) | macOS/Windows/Linuxのディスク使用量を読み取り専用でスキャンし、3段階分類と保護付きHTMLレポートを生成します。 | `MIT` | 22,746 | [`PASS_WITH_NOTES`](skills/storage-analyzer/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-social-media-marketing"></a>
#### 📢 ソーシャルメディア・コンテンツ配信 (35)

_SNSアカウント管理、動画・記事投稿、予約配信、クリエイター向けコンテンツ配信ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Alipay Life 動画投稿](skills/alipay-upload) | sau CLI を用いて Alipay Life（支付宝生活号）へログイン・アカウント確認・動画投稿を行うスキル。カバー画像とコレクション指定に対応。 | `MIT` | 17,180 | [`PASS`](skills/alipay-upload/AUDIT.md) (2026-12-02) |
| [百家号（Baijiahao）動画投稿](skills/baijiahao-upload) | sau CLI で百度百家号のログイン確認と動画投稿を行うスキル。タイトル・概要・タグ・サムネイル・合集指定に対応。 | `MIT` | 17,180 | [`PASS`](skills/baijiahao-upload/AUDIT.md) (2026-12-02) |
| [Bilibili 動画投稿](skills/bilibili-upload) | sau bilibili CLI を通じてアカウント確認と動画投稿（カテゴリID・タグ・予約対応）を行うスキル。初回実行時は biliup を自動取得します。 | `MIT` | 17,180 | [`PASS_WITH_NOTES`](skills/bilibili-upload/AUDIT.md) (2026-12-02) |
| [大魚号（Dayuhao）動画・記事投稿](skills/dayu-upload) | sau dayu CLI を用いて大魚号への動画および HTML/Markdown/TXT 記事の即時・予約投稿、準備モード、結果検証を行うスキル。 | `MIT` | 17,180 | [`PASS`](skills/dayu-upload/AUDIT.md) (2026-12-02) |
| [Douyin（抖音）動画・画像ノート投稿](skills/douyin-upload) | sau douyin CLI を用いてログイン・Cookie確認・動画または複数画像ノートの投稿（ヘッドレス・予約対応）を行うスキル。 | `MIT` | 17,180 | [`PASS`](skills/douyin-upload/AUDIT.md) (2026-12-02) |
| [Facebook 個人プロフィール投稿](skills/facebook-upload) | sau CLI を用いて Facebook 個人アカウントのログイン確認、動画・画像投稿、検証および削除を行うスキル。 | `MIT` | 17,180 | [`PASS`](skills/facebook-upload/AUDIT.md) (2026-12-02) |
| [Hupu 動画投稿](skills/hupu-upload) | sau CLI を使って Hupu（虎扑）へのログイン状態確認とカバー画像付き動画投稿を行うスキル。 | `MIT` | 17,180 | [`PASS`](skills/hupu-upload/AUDIT.md) (2026-12-02) |
| [Instagram Reels・カルーセル投稿](skills/instagram-upload) | sau CLI を用いて Instagram ウェブ版から Reels や写真カルーセルを投稿・検証・削除するスキル。 | `MIT` | 17,180 | [`PASS`](skills/instagram-upload/AUDIT.md) (2026-12-02) |
| [Kuaishou（快手）動画・画像投稿](skills/kuaishou-upload) | sau CLI を使って快手のログイン、Cookie 検証、動画および複数画像の即時・予約投稿を行うスキル。 | `MIT` | 17,180 | [`PASS`](skills/kuaishou-upload/AUDIT.md) (2026-12-02) |
| [Facebook ページ投稿・予約管理](skills/meta-upload) | sau CLI を用いて Facebook ページのログイン、動画・記事の即時または予約投稿、検証、削除を行うスキル。 | `MIT` | 17,180 | [`PASS`](skills/meta-upload/AUDIT.md) (2026-12-02) |
| [Social Auto Upload マルチプラットフォーム入口](skills/social-auto-upload) | social-auto-upload の総括スキルとして、対象プラットフォームと投稿形式に応じた専用ワークフローを選択・案内する。 | `MIT` | 17,180 | [`PASS`](skills/social-auto-upload/AUDIT.md) (2026-12-02) |
| [WeChat チャンネル（微信视频号）動画投稿](skills/tencent-upload) | sau tencent CLI を使って微信视频号へのログイン、動画の即時・予約投稿および下書き保存を行うスキル。 | `MIT` | 17,180 | [`PASS`](skills/tencent-upload/AUDIT.md) (2026-12-02) |
| [広告ライブラリ分析](skills/ad-library-teardown) | Meta・Google・LinkedInの公開広告を分析し、競合の訴求軸、フック、オファー、CTA、動画文字起こし、テスト案を抽出します。 | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/ad-library-teardown/AUDIT.md) (2026-12-02) |
| [オーディエンス調査](skills/audience-research) | 公開プロフィール指標、TikTokの視聴者属性、地域・言語シグナル、コメントなどからクリエイターやブランドの視聴者適合性を評価します。 | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/audience-research/AUDIT.md) (2026-12-02) |
| [コメントマイニング](skills/comment-mining) | TikTok・YouTube・Instagram・Facebook・Reddit・Rumbleの公開コメントを分析し、顧客の課題、反論、購買意欲、顧客の声（VOC）を抽出します。 | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/comment-mining/AUDIT.md) (2026-12-02) |
| [競合SNSリサーチ](skills/competitor-social-research) | 主要プラットフォーム上の競合アカウントの投稿頻度、伸びている企画、フォーマットや空白領域を比較分析し、実践的なSNS戦略ブリーフを作成します。 | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/competitor-social-research/AUDIT.md) (2026-12-02) |
| [コンテンツリパーパス](skills/content-repurposing) | SNS動画・文字起こし・クリエイター調査から、LinkedIn投稿、Xスレッド、ショート動画台本、ニュースレターやコンテンツカレンダーを再構成します。 | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/content-repurposing/AUDIT.md) (2026-12-02) |
| [クリエイターアカウント分解分析](skills/creator-profile-teardown) | クリエイターやブランドSNSのポジショニング、コンテンツの柱、ヒット投稿、フック、フォーマットを分解し、再現可能なテスト施策を整理します。 | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/creator-profile-teardown/AUDIT.md) (2026-12-02) |
| [インフルエンサー発掘・リスト化](skills/influencer-prospecting) | TikTok・Instagram・YouTubeの公開データからニッチに合うクリエイターを発掘・スコアリングし、連絡導線付きのCSVリストを作成します。 | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/influencer-prospecting/AUDIT.md) (2026-12-02) |
| [アウトライヤー投稿ファインダー](skills/outlier-post-finder) | TikTokやInstagram、YouTube、X、LinkedInで基準値を大きく上回るSNS投稿を特定し、再現可能なフックや構成を抽出します。 | `MIT` | 8,549 | [`PASS`](skills/outlier-post-finder/AUDIT.md) (2026-12-02) |
| [製品需要・ペインポイント調査](skills/product-demand-research) | RedditやTikTok、YouTubeの投稿・コメント・文字起こしを分析し、製品アイデアの検証や課題、顧客の生の声を抽出します。 | `MIT` | 8,549 | [`PASS`](skills/product-demand-research/AUDIT.md) (2026-12-02) |
| [ソーシャルリスニング・ブリーフ](skills/social-listening-brief) | Reddit、TikTok、YouTube、LinkedInなど複数SNSの公開投稿からブランド言及、センチメントの注意点、主要テーマをまとめたレポートを作成します。 | `MIT` | 8,549 | [`PASS`](skills/social-listening-brief/AUDIT.md) (2026-12-02) |
| [動画文字起こしインテリジェンス](skills/transcript-intelligence) | TikTok、Instagram、YouTube、Facebook、X、LinkedIn、Redditの動画文字起こしからフック、主張、引用、CTA、再利用可能な企画を抽出します。 | `MIT` | 8,549 | [`PASS`](skills/transcript-intelligence/AUDIT.md) (2026-12-02) |
| [LinkedInコメント・リシェア下書きスキル](skills/linkedin-comment-drafter) | 投稿URLから7種のテンプレートとトーン補正を用いてLinkedInコメントやリシェア案を作成し、承認後に公開します。 | `MIT` | 6,346 | [`PASS`](skills/linkedin-comment-drafter/AUDIT.md) (2026-12-02) |
| [LinkedInコンテンツプランナー](skills/linkedin-content-planner) | テーマや対象読者に合わせて、柱配分・フック形式・目標バランス・投稿時刻・毎日の交流目標を含む7日間のLinkedIn投稿計画を作成します。 | `MIT` | 6,346 | [`PASS`](skills/linkedin-content-planner/AUDIT.md) (2026-12-02) |
| [LinkedIn社員アンバサダー推進スキル](skills/linkedin-employee-advocacy) | 14日間立ち上げ計画、投稿頻度指標、ブランドガバナンスSLA、ROI計測設計を含むチーム向けLinkedIn社員発信プログラムを構築します。 | `MIT` | 6,346 | [`PASS`](skills/linkedin-employee-advocacy/AUDIT.md) (2026-12-02) |
| [LinkedInエンゲージャー分析スキル](skills/linkedin-engager-analytics) | Apify経由で投稿へのいいね・コメント実行者を取得し、ICP適合度で分類して優先フォロー・アウトリーチリストを生成します。 | `MIT` | 6,346 | [`PASS`](skills/linkedin-engager-analytics/AUDIT.md) (2026-12-02) |
| [LinkedInフック抽出スキル](skills/linkedin-hook-extractor) | バズったLinkedIn投稿URLから20種の2026年標準フック公式、構成要素、再利用可能なテンプレートを逆算抽出します。 | `MIT` | 6,346 | [`PASS`](skills/linkedin-hook-extractor/AUDIT.md) (2026-12-02) |
| [LinkedIn ヒューマナイザー](skills/linkedin-humanizer) | LinkedIn の投稿やコメントから AI 特有の表現を除去し、密度やリズムを整え、ボイス基準の管理や複数検出器の結果比較を行うスキル。 | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-humanizer/AUDIT.md) (2026-12-02) |
| [LinkedIn インタビュアー](skills/linkedin-interviewer) | ユーザーへのインタビューを通じて具体的な数値・転機・主張をまとめたストーリーバンクを構築し、投稿骨子を作成するスキル。 | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-interviewer/AUDIT.md) (2026-12-02) |
| [LinkedIn 投稿ライター](skills/linkedin-post-writer) | 20種類のフック公式やファウンダー向け視点を用いて LinkedIn 投稿を作成し、根拠確認・審査・承認後公開まで支援するスキル。 | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-post-writer/AUDIT.md) (2026-12-02) |
| [LinkedIn プロフィール最適化](skills/linkedin-profile-optimizer) | LinkedIn プロフィールの見出し・自己紹介・注目欄・職歴・スキルなど9項目を診断し、コンバージョン向上向けに書き直すスキル。 | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-profile-optimizer/AUDIT.md) (2026-12-02) |
| [LinkedIn 返信ハンドラー](skills/linkedin-reply-handler) | LinkedIn の2階層スレッド構造に対応し、個別コメントへの返信や投稿全体のコメント一括返信案をフィルタリング付きで作成するスキル。 | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-reply-handler/AUDIT.md) (2026-12-02) |
| [LinkedIn リパーパサー](skills/linkedin-repurposer) | X の投稿やスレッド、YouTube 台本、ブログ記事などを LinkedIn 向けのフック・余白・文体に再構成して投稿案を作成するスキル。 | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-repurposer/AUDIT.md) (2026-12-02) |
| [LinkedInマーケティングスキルバンドル](skills/linkedin-skills) | 承認ゲート付きの投稿作成・人間味補正・企画・公開を行う12種のLinkedInマーケティングスキル集。 | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-skills/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-cli-terminal-tooling"></a>
#### ⌨️ CLI・ターミナル開発 (1)

_CLI フレームワーク、ターミナル UI、引数解析、シェル補完、コマンドラインアプリケーション開発。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [CLI デベロッパー](skills/cli-developer) | Node.js、Python、Go で引数解析、対話プロンプト、プログレスバー、シェル補完を備えたクロスプラットフォーム CLI ツールを構築します。 | `MIT` | 12,575 | [`PASS`](skills/cli-developer/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-systems-programming"></a>
#### ⚡ システムプログラミング (1)

_低レイヤーシステムプログラミング、モダン C/C++ やネイティブコード、メモリ管理、SIMD、並行処理、ビルドツールを扱います。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [C++ プロ](skills/cpp-pro) | Concepts、Ranges、コルーチン、RAII、SIMD、ロックフリー並行処理、CMake を用いたモダン C++20/23 開発を支援します。 | `MIT` | 12,575 | [`PASS`](skills/cpp-pro/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-penetration-testing"></a>
#### ⚔️ ペネトレーションテスト・レッドチーム (8)

_認可されたペネトレーションテスト、レッドチーム手法、攻撃セキュリティツールガイド、敵対者シミュレーションを扱います。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Active Directory ペネトレーションテスト手法](skills/offensive-active-directory) | BloodHound 偵察、Kerberoasting、委任悪用、ADCS ESC1-ESC15、横展開を網羅した認可済み AD レッドチーム評価手法です。 | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-active-directory/AUDIT.md) (2026-12-02) |
| [API 脆弱性悪用テスト手法](skills/offensive-api-abuse) | ビジネスロジック迂回、GraphQL バッチ処理、Webhook SSRF、競合状態、JWT 操作を扱う認可済み API ペネトレーションテスト手法です。 | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-api-abuse/AUDIT.md) (2026-12-02) |
| [CI/CD パイプライン攻撃的セキュリティ監査](skills/offensive-cicd-pipeline) | GitHub Actions、Jenkins、GitLab CI、Azure DevOps における CI/CD パイプラインの脅威評価、MITRE ATT&CK マッピング、検知対策をまとめたレッドチーム手法ガイド。 | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-cicd-pipeline/AUDIT.md) (2026-12-02) |
| [CI/CD シークレット露出監査（攻撃的手法）](skills/offensive-cicd-secrets) | 環境変数、Vault、クラウドシークレット管理、OIDC 連携、ビルドログ、キャッシュを対象とした CI/CD 機密情報監査のレッドチーム手法と防御策。 | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-cicd-secrets/AUDIT.md) (2026-12-02) |
| [クラウド環境（AWS/Azure/GCP）攻撃的評価手法](skills/offensive-cloud) | AWS、Azure、GCP における ID 探索、IAM 権限昇格、IMDS、データ露出、CSPM/態勢評価ツールを網羅したクラウド向けレッドチーム手法ガイド。 | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-cloud/AUDIT.md) (2026-12-02) |
| [コンテナ脱出・エスケープ評価手法](skills/offensive-container-escape) | Docker、containerd、Podman の分離検証を行うレッドチーム手法。特権マウント、ソケット露出、ケーパビリティ、cgroup、ランタイム CVE を網羅。 | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-container-escape/AUDIT.md) (2026-12-02) |
| [Kubernetes クラスタ攻撃的セキュリティ評価](skills/offensive-k8s-attacks) | Pod 調査、RBAC の不備、kubelet API、hostPath/hostPID 脱出、etcd シークレット、クラウド IMDS、防御策を網羅した Kubernetes ペネトレーションテストガイド。 | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-k8s-attacks/AUDIT.md) (2026-12-02) |
| [NetExec (nxc) テストリファレンス](skills/offensive-netexec) | SMB・LDAP・WinRM・MSSQL・SSH・RDP 等のプロトコルおよびモジュールを網羅した認可済み AD 評価向け NetExec (nxc) CLI リファレンスです。 | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-netexec/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-product-marketing-launch"></a>
#### 🏷️ 製品ポジショニング・ブランド・ローンチ (3)

_ユーザーレビュー調査、製品ポジショニング、ネーミングとリブランド、価格戦略、LP制作、アプリストア公開支援ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Replica Brand（ネーミング・リブランド監査）](skills/replica-brand) | 商標・ドメイン確認、WCAG対応配色、ブランドボイス作成、およびコードベース内の元アプリ痕跡スキャンでアプリをリブランドします。 | `MIT` | 11,165 | [`PASS`](skills/replica-brand/AUDIT.md) (2026-12-02) |
| [Replica Entrepreneur（ユーザーレビュー分析・差別化企画）](skills/replica-entrepreneur) | 公開レビューを根拠リンク付きで集計・重み付けし、ユーザーの不満や要望、差別化ポジションと改善ロードマップを導き出します。 | `MIT` | 11,165 | [`PASS`](skills/replica-entrepreneur/AUDIT.md) (2026-12-02) |
| [Replica Launch（LP制作・価格設計・ストア審査Lint）](skills/replica-launch) | 差別化LP設計、競合比較に基づく価格表作成、およびApp Store / Google Playの禁止表現や文字数制限をチェックするLinterを提供します。 | `MIT` | 11,165 | [`PASS`](skills/replica-launch/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-career-education-advising"></a>
#### 🎒 進路・キャリア助言 (1)

_大学受験・専攻選択、大学院進学、キャリア形成に関する実践的な意思決定・進路助言。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [張雪峰 認知フレームワーク（進学・キャリア助言）](skills/zhangxuefeng-skill) | 張雪峰の公開言論から抽出した5つの思考モデルと8つの意思決定ヒューリスティックで、大学専攻・大学院進学・キャリア選択を分析するスキル。 | `MIT` | 10,851 | [`PASS_WITH_NOTES`](skills/zhangxuefeng-skill/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-creative-writing-fiction"></a>
#### ✍️ 創作・小説執筆 (8)

_Web小説や創作フィクションの執筆、文章推敲、プロット・登場人物管理、物語構造分析を行うカテゴリ。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Story（Web小説執筆ツールキット・ルーター）](skills/story) | 長編・短編小説の執筆、プロット分析、AI臭除去、表紙作成などを各専用スキルへルーティングし、ローカル執筆ダッシュボードも起動できる中核スキル。 | `MIT` | 9,064 | [`PASS`](skills/story/AUDIT.md) (2026-12-02) |
| [Story Deslop（Web小説AI臭除去・推敲）](skills/story-deslop) | 表現・文筆・因果の3層から小説原稿のAI特有の定型表現や劣化を検出し、作品固有の文体を保ちながら自然に修正するスキル。 | `MIT` | 9,064 | [`PASS`](skills/story-deslop/AUDIT.md) (2026-12-02) |
| [Story Import（既存小説の逆解析インポート）](skills/story-import) | 執筆済み・連載中の小説テキストを逆解析し、設定・プロット・本文・伏線追跡を備えた続筆可能なプロジェクト構造へ変換するスキル。 | `MIT` | 9,064 | [`PASS`](skills/story-import/AUDIT.md) (2026-12-02) |
| [Story Long Analyze（長編Web小説構造分析）](skills/story-long-analyze) | 長編小説を機械的に章分割し、黄金の三章診断・各章要約・テンポ・感情設計・人物相関図を段階的に分析・出力するスキル。 | `MIT` | 9,064 | [`PASS`](skills/story-long-analyze/AUDIT.md) (2026-12-02) |
| [長編Web小説執筆 (story-long-write)](skills/story-long-write) | 長編Web小説の企画、プロット・細綱作成、日次連載執筆、伏線管理と文体チェックを支援する執筆ワークフロースキル。 | `MIT` | 9,064 | [`PASS_WITH_NOTES`](skills/story-long-write/AUDIT.md) (2026-12-02) |
| [小説公開資料作成 (story-publish)](skills/story-publish) | 作品の設定やあらすじからプラットフォーム投稿用の書誌情報・タグ・紹介文を整理し、フォーマットを検証するスキル。 | `MIT` | 9,064 | [`PASS`](skills/story-publish/AUDIT.md) (2026-12-02) |
| [小説多視点レビュー (story-review)](skills/story-review) | 長編・短編小説の原稿を多視点で批評し、AI文体・退化表現・句読点・プラットフォーム適合性を検査するスキル。 | `MIT` | 9,064 | [`PASS`](skills/story-review/AUDIT.md) (2026-12-02) |
| [短編Web小説分解分析 (story-short-analyze)](skills/story-short-analyze) | 商業短編小説のストーリー核・構成・有料転換フック・感情曲線・文体指標を段階的に分解分析するスキル。 | `MIT` | 9,064 | [`PASS`](skills/story-short-analyze/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-digital-marketing-ads"></a>
#### 📣 デジタルマーケティング・運用型広告 (12)

_Google・Meta などの運用型広告を対象としたアカウント構成診断、広告文バリエーション生成、アセット監査、A/Bテスト設計・統計分析。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [A/Bテスト統計アナライザー](skills/ab-test-analyzer) | サンプルサイズ算出、Zスコア・p値・信頼区間による統計的有意性検定、妥当性チェック、セグメント分析を行うA/Bテスト評価スキルです。 | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ab-test-analyzer/AUDIT.md) (2026-12-02) |
| [A/Bテスト設計・分析（Google + Meta）](skills/ab-test-setup-and-analysis) | Google・Meta広告やLPのスプリットテストを統計的に設計し、必要サンプル数算出から有意差判定までを支援します。 | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ab-test-setup-and-analysis/AUDIT.md) (2026-12-02) |
| [広告アカウント構成レビュー（Google + Meta）](skills/account-structure-review) | Google・Meta広告のキャンペーン構成を目標と予算に照らして診断し、細分化過多・予算分散・ターゲティング重複と統合案を提示します。 | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/account-structure-review/AUDIT.md) (2026-12-02) |
| [広告コピーバリエーション生成（Google + Meta）](skills/ad-copy-variant-generator) | 成果の高いGoogle・Meta広告のフックやCTAの勝ちパターンを分析し、検証可能なA/Bテスト用広告文バリエーションを生成します。 | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ad-copy-variant-generator/AUDIT.md) (2026-12-02) |
| [Google 広告表示オプション監査](skills/ad-extension-audit) | Google広告のサイトリンク・コールアウト・構造化スニペット等を全キャンペーンで監査し、不足や古い表現を検出して代替案を作成します。 | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ad-extension-audit/AUDIT.md) (2026-12-02) |
| [広告予算配分オプティマイザー](skills/ad-spend-allocator) | MER、限界ROAS、収穫逓減シグナル、70-20-10フレームワークを用いてGoogle・Meta・TikTok間の広告予算配分を最適化するスキル。 | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ad-spend-allocator/AUDIT.md) (2026-12-02) |
| [AI検索可視性監査](skills/ai-visibility-audit) | ChatGPT・Claude・Gemini・Perplexity等におけるブランド言及率を30〜50問のプロンプト群で評価し、引用元分析と改善計画を作成するスキル。 | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ai-visibility-audit/AUDIT.md) (2026-12-02) |
| [広告パフォーマンス異常検知](skills/anomaly-detection) | Google・Meta広告のCPC急騰、CVR低下、消化急増などの異常値を移動平均基準と比較検知し、原因候補と対処法を提示するスキル。 | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/anomaly-detection/AUDIT.md) (2026-12-02) |
| [アトリビューションモデル比較](skills/attribution-model-comparison) | Google・Meta広告のコンバージョンデータをラストクリックや線形・減衰など複数のアトリビューションモデルで横並び比較し予算配分を最適化するスキル。 | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/attribution-model-comparison/AUDIT.md) (2026-12-02) |
| [オーディエンス重複分析（Meta広告）](skills/audience-overlap-analysis) | Meta広告セット間のターゲット重複による自社オークション競合とCPM高騰を特定し、統合や除外設定を提案するスキル。 | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/audience-overlap-analysis/AUDIT.md) (2026-12-02) |
| [入札戦略レコメンデーション（Google広告）](skills/bid-strategy-recommendations) | Google広告のコンバージョン数やCPA推移を分析し、手動CPCや目標CPA/ROASなど最適な入札戦略と移行計画を提案するスキル。 | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/bid-strategy-recommendations/AUDIT.md) (2026-12-02) |
| [AIブランド回答モニタリング](skills/brand-answer-monitoring) | AIアシスタントの自社ブランド説明を定期比較し、古い情報や誤認を検出して出典特定と修正計画を作成するスキル。 | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/brand-answer-monitoring/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-product-management-discovery"></a>
#### 🧭 プロダクト管理・ディスカバリー (5)

_プロダクトディスカバリー、Lean UX、仮説検証、リスク評価、競合バトルカード、検証実験のワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [バトルカードビルダー](skills/battle-card-builder) | 公開情報から根拠URL・ラベル付きの競合バトルカードを作成し、トラップ質問やNG発言集を整理するスキル。 | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/battle-card-builder/AUDIT.md) (2026-12-02) |
| [リスク低減・測定アドバイザー](skills/derisk-measurement-advisor) | DUFV（内部4軸）とPESTEL（外部6軸）で製品・AI企画のリスクを棚卸しし、即時対応と経過観察に分類する対話スキル。 | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/derisk-measurement-advisor/AUDIT.md) (2026-12-02) |
| [エピック仮説フレームワーク](skills/epic-hypothesis) | エピックを検証可能なIf/Then仮説として定義し、軽量な探索実験と定量・定性の検証基準を設計するスキル。 | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/epic-hypothesis/AUDIT.md) (2026-12-02) |
| [Lean UX キャンバス](skills/lean-ux-canvas) | 8ボックス構成のLean UX Canvas v2を対話形式で進め、事業課題の整理、仮説化、最小実験の設計を行うスキル。 | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/lean-ux-canvas/AUDIT.md) (2026-12-02) |
| [Proof of Life (PoL) プローブ](skills/pol-probe) | MVP開発前に危険な仮説を低コストで検証・破棄するためのProof of Life (PoL) プローブ設計テンプレートと実践ガイド。 | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/pol-probe/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-startup-business-validation"></a>
#### 💡 スタートアップ戦略・事業検証 (5)

_事業アイデア検証、市場ギャップ分析、顧客需要検証、ポジショニング、価格戦略、GTMローンチ計画。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [創業アイデア取締役会評価](skills/founder-board) | オファー・独占・プロダクトの3つの公開フレームワークを3体のサブエージェントに適用させ、事業案のリスク分析と採否投票を行います。 | `MIT` | 5,664 | [`PASS`](skills/founder-board/AUDIT.md) (2026-12-02) |
| [Founder Competitors（競合・ギャップ分析）](skills/founder-competitors) | 公開情報のみから直接・間接競合と代替手段を調査し、リンク付きで顧客の不満を分析して市場のポジショニングギャップを特定します。 | `MIT` | 5,664 | [`PASS`](skills/founder-competitors/AUDIT.md) (2026-12-02) |
| [Founder Consumer（模擬消費者パネル検証）](skills/founder-consumer) | 顧客セグメントや購買行動別に20〜100体の買い手エージェントパネルを実行し、反論、購入率、許容価格帯を集計します。 | `MIT` | 5,664 | [`PASS`](skills/founder-consumer/AUDIT.md) (2026-12-02) |
| [Founder Launch（ローンチ実行計画）](skills/founder-launch) | 低コストの実証テストから始め、週次カウントダウン、開業当日タイムライン、30日間の検証指標まで日付入りの市場投入計画を作成します。 | `MIT` | 5,664 | [`PASS`](skills/founder-launch/AUDIT.md) (2026-12-02) |
| [Founder Offer（オファー設計と再検証）](skills/founder-offer) | 購買障壁をコスト検証済みの高価値オファー（特典・保証・価値方程式評価）へ変換し、消費者パネルで需要を再検証します。 | `MIT` | 5,664 | [`PASS`](skills/founder-offer/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-business-strategy-ops"></a>
#### 💼 事業戦略・オペレーション (3)

_事業計画の策定、初日オペレーション、SOP、仕入先選定、価格戦略、ユニットエコノミクス統合。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Founder Ops（開業オペレーション設計）](skills/founder-ops) | 日次業務フロー、仕入先比較、シフト表、SOP、最小ツール構成、許認可チェックリスト、リスク管理表を作成し初日運営を具体化します。 | `MIT` | 5,664 | [`PASS`](skills/founder-ops/AUDIT.md) (2026-12-02) |
| [Founder Plan（事業計画コンパイラ）](skills/founder-plan) | 各スキルの調査結果を統合し、compile.pyで収益性判定を自動算出した事業計画書、エグゼクティブサマリー、1ページ概要を生成します。 | `MIT` | 5,664 | [`PASS_WITH_NOTES`](skills/founder-plan/AUDIT.md) (2026-12-02) |
| [Founder Pricing（価格戦略分析）](skills/founder-pricing) | Van Westendorp価格感度分析、競合価格比較、限界利益検証を組み合わせ、適正価格帯・段階プラン・テスト用オファーを策定します。 | `MIT` | 5,664 | [`PASS`](skills/founder-pricing/AUDIT.md) (2026-12-02) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-agent-memory-context"></a>
#### 🧠 エージェント記憶・ナレッジグラフ (1)

_永続的な AI アシスタントメモリ、ナレッジグラフ、エンティティ関係ストア、セッション横断のコンテキスト保持ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [ファイルベース永続計画・作業メモリ](skills/planning-with-files) | task_plan.md・findings.md・progress.md をディスク上の永続作業メモリとして活用し、SHA-256 計画検証・ノンス区切りフック注入・任意セッション復元を提供するスキルです。 | `MIT` | 28,445 | [`PASS_WITH_NOTES`](skills/planning-with-files/AUDIT.md) (2026-12-09) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-reverse-engineering"></a>
#### 🔬 リバースエンジニアリング・バイナリ解析 (1)

_ネイティブ実行ファイルの逆アセンブル、デコンパイル、ファームウェア解析、デバッグ、リバースエンジニアリングワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [CTF リバースエンジニアリング・バイナリ解析](skills/ctf-reverse) | バイナリ・APK・WASM・ファームウェア・独自 VM 向けの逆解析プレイブック。Ghidra/IDA/radare2 の静的解析、Frida/GDB 動的解析、angr/Unicorn/Qiling によるエミュレーションを網羅します。 | `MIT` | 3,859 | [`PASS_WITH_NOTES`](skills/ctf-reverse/AUDIT.md) (2026-12-10) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-game-development"></a>
#### 🎮 ゲーム開発・3Dエンジン (1)

_ゲームエンジン連携、シーン・アセット自動化、シェーダー/マテリアル管理、インタラクティブ3D開発ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Godogen ゲームエンジン選定・制作ガイド](skills/godogen-engine-guide) | Godot 4（C#/GDScript）、Bevy、Babylon.js、three.js、HTML におけるエンジン選定、構成設計、ビルドゲート、落とし穴回避および決定的ヘッドレス動画キャプチャ手法を提供します。 | `MIT` | 7,613 | [`PASS`](skills/godogen-engine-guide/AUDIT.md) (2026-12-10) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-osint-global-intelligence"></a>
#### 🛰️ OSINT・グローバルインテリジェンス (1)

_オープンソースインテリジェンス（OSINT）、地政学リスク監視、防衛・航空・海事トラッキング、災害アラート、マルチドメイン状況認識。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [メールドメインセキュリティ・なりすまし監査](skills/email-domain-security) | 公開 DNS TXT レコードのみを用いた受動的なメールなりすまし判定と SPF サプライチェーン監査。DMARC アライメント、RFC 7208 参照上限、失効 include 検証に対応。 | `MIT` | 3,284 | [`PASS`](skills/email-domain-security/AUDIT.md) (2026-12-12) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-diagramming-technical-visuals"></a>
#### 📐 技術図解・アーキテクチャ可視化 (3)

_アーキテクチャ図、draw.io・SVG 技術図解、UML、ER図、フローチャート、シーケンス図および構成可視化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [エディトリアル技術図解デザイン](skills/diagram-design) | 54種類の技術図解（構成図、シーケンス図、ER図、ウォードリーマップ、ガント、サンキー等）を HTML/SVG で生成し、幾何検証および .drawio/Mermaid/Excalidraw/PlantUML 取込に対応します。 | `MIT` | 79,930 | [`PASS_WITH_NOTES`](skills/diagram-design/AUDIT.md) (2026-12-07) |
| [Draw.io アーキテクチャスタジオ](skills/drawio-skill) | 自然言語、コード、Terraform/K8s、SQL、OpenAPI、Protobuf から編集可能な .drawio 構成図・UML・ERD を生成・差分同期・検証・出力するスキル。 | `MIT` | 11,154 | [`PASS_WITH_NOTES`](skills/drawio-skill/AUDIT.md) (2026-12-07) |
| [技術スタック構成図ジェネレーター](skills/stack-diagram) | 公式ブランドロゴ（AWS、GCP、Azure、K8s、CNCF、svgl）を用いた技術スタック・サービス構成図を、自己完結型 HTML・PNG・TSX として生成します。 | `MIT` | 3,156 | [`PASS_WITH_NOTES`](skills/stack-diagram/AUDIT.md) (2026-12-08) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-book-document-translation"></a>
#### 📖 書籍・長文ドキュメント翻訳 (1)

_PDF/EPUB/DOCX/Markdown 書籍のチャンク分割並列翻訳、用語集による表記統一、対訳 HTML/電子書籍ビルドのワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [書籍並列翻訳パイプライン](skills/translate-book) | PDF/DOCX/EPUB/Markdown 書籍を並列サブエージェントで翻訳し、用語集の表記統一、差分再翻訳管理、対訳 HTML/EPUB/DOCX/PDF 出力までを一貫処理します。 | `MIT` | 2,537 | [`PASS_WITH_NOTES`](skills/translate-book/AUDIT.md) (2026-12-08) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-mental-models-perspectives"></a>
#### 🪞 メンタルモデル・思考フレームワーク (1)

_一次情報からメンタルモデル、意思決定ヒューリスティック、行動パターン、検証済み思考視点を抽出するスキル群。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Nuwa（メンタルモデル・思考フレームワーク抽出）](skills/nuwa-skill) | 一次資料の著作・対話・意思決定記録から人物や分野のメンタルモデル、行動パターン、ヒューリスティック、境界条件を抽出し、検証済みの思考視点スキルを生成します。 | `MIT` | 40,180 | [`PASS_WITH_NOTES`](skills/nuwa-skill/AUDIT.md) (2026-12-11) |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<details>
<summary>その他の登録済み細分類（未収録 32 件 — クリックで表示・推薦）</summary>

新規エントリーは監査完了後に該当サブカテゴリへ自動追加されます。該当分類がない場合は `catalog/categories.json` に新しい細分類を作成できます（[Issue で推薦](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)）。

- 🎙️ **音声・オーディオ・音楽** (`audio-speech-music`) — 音声文字起こし、音声合成（TTS）、ポッドキャスト編集、音響処理。
- 📁 **ローカルファイルシステム操作** (`local-filesystem-ops`) — サンドボックス化されたローカルファイルの読み書き、編集、ディレクトリ走査、パス制限付きファイル管理ツール。
- 🕒 **時刻・タイムゾーンツール** (`time-timezone-utilities`) — 現在時刻の取得、日付・時刻計算、IANAタイムゾーン変換ユーティリティ。
- 🎛️ **EDA・PCB 設計** (`eda-pcb-design`) — 電子設計自動化（EDA）、回路図作成、PCB レイアウト、配線、DRC/ERC 検証、ハードウェア CAD ワークフロー。
- ⚖️ **法令・判例リサーチ** (`legal-research-law`) — 法令検索、判例調査、規制コンプライアンス調査、法的引用検証のワークフロー。
- 🚄 **旅行・交通機関** (`travel-transportation`) — 鉄道・航空・公共交通の時刻表、空席・切符照会、乗り換え案内、旅行関連検索ワークフロー。
- 🧮 **科学技術・工学計算** (`scientific-engineering-computing`) — 科学技術計算、数値シミュレーション、MATLAB/Simulink自動化、工学計算ツール。
- 🏛️ **政府・公共オープンデータ** (`government-public-data`) — 政府オープンデータ、立法・司法情報、行政透明性、国勢調査、公共統計および公共機関API。
- 🎞️ **マルチモーダルメディア生成** (`multimodal-media-generation`) — 音声合成、音声クローン、画像生成、動画生成を統合したマルチモーダルメディア生成ツール。
- 🏠 **スマートホーム・IoT・ネットワーク機器** (`smart-home-iot`) — スマートホーム自動化、IoT デバイスハブ、物理セキュリティコントローラ、ローカルネットワーク機器管理。
- 🧱 **CMS・ウェブサイトビルダー** (`cms-website-management`) — WordPress、Elementor、ヘッドレスCMS、ページビルダー、およびサイトのコンテンツ・プラグイン・テーマ管理。
- 📏 **3Dモデリング・CAD** (`3d-modeling-cad`) — 2D/3D CAD設計、パラメトリックモデリング、AutoCAD/GstarCAD/ZWCAD 自動化、および製図ワークフロー。
- 🤝 **CRM・営業オペレーション** (`crm-sales-ops`) — 顧客関係管理（CRM）、営業パイプライン、リード、連絡先、アカウント、請求書発行、およびキャンペーン運用。
- ❤️ **健康・フィットネス・生体データ** (`health-fitness-tracking`) — 個人の健康指標、Apple Health・ウェアラブルデータ、睡眠・ワークアウト・栄養・生体データ分析ツール。
- 🚨 **SecOps・脅威インテリジェンス** (`secops-threat-intelligence`) — セキュリティ運用センター（SIEM/SOAR）、クラウドセキュリティ態勢管理、アラートトリアージ、サイバー脅威インテリジェンス連携。
- 🔗 **ワークフロー自動化・iPaaS** (`workflow-automation`) — ノーコード・ローコードのワークフロー自動化プラットフォーム、iPaaS コネクタ、トリガー、自動タスクパイプライン。
- 🔦 **コード検索・コードインテリジェンス** (`code-search-intelligence`) — セマンティックコード検索、AST 構造クエリ、シンボル依存グラフ、開発者・AI エージェント向けコードベース解析ツール。
- 🗺️ **地図・地理空間** (`maps-geospatial`) — ジオコーディング、場所検索、ルート案内、標高、タイムゾーン、大気質、地理空間ロケーションサービス。
- 🏭 **産業オートメーション・PLC** (`industrial-automation-plc`) — 産業オートメーション、PLC/SCADA プログラミング、HMI エンジニアリング、およびフィールドバス/OPC UA 制御ツール。
- 🧾 **会計・簿記** (`accounting-bookkeeping`) — 会計、簿記、請求書発行、経費管理、総勘定元帳、財務レポート連携のためのツール。
- 💰 **個人財務・家計管理** (`personal-finance-budgeting`) — 個人向け銀行口座・家計簿・支出管理・資産追跡およびパーソナルファイナンス関連ツール。
- 📲 **SMS・電話番号認証** (`sms-phone-verification`) — 仮想電話番号の取得、SMS 認証コード（OTP）受信、および二要素認証ユーティリティ。
- 🖱️ **デスクトップ・GUI 自動化** (`desktop-gui-automation`) — デスクトップアプリ全体を対象とした OS レベルの画面操作、スクリーンショット、アクセシビリティツリー解析、OCR、マウス・キーボード GUI 自動化。
- 💻 **IDE・コードエディタ連携** (`ide-code-editor`) — ワークスペースの診断、LSP シンボル、リファクタリング、エディタ自動化を公開する IDE 拡張およびコードエディタ連携。
- ⛓️ **ブロックチェーン・Web3** (`blockchain-web3`) — EVM およびマルチチェーンの RPC 照会、スマートコントラクト ABI 操作、トークン/NFT 転送、オンチェーンウォレット操作。
- 🧪 **API 統合・テスト** (`api-integration-testing`) — API コレクション管理、OpenAPI/REST/GraphQL リクエスト実行、コントラクト検証、および自動 API 結合テスト。
- 🔑 **シークレット・パスワード管理** (`secrets-password-management`) — パスワードマネージャー、暗号化ボルト、シークレット管理、TOTP/認証情報取得、および組織アクセス管理。
- 📖 **ライブラリ公式ドキュメント・文脈** (`library-docs-context`) — コーディングエージェント向けのバージョン別ライブラリ公式ドキュメント検索、APIリファレンス、アップグレードガイド、ソース文脈取得ツール。
- 📅 **プロジェクト工程管理・ガントチャート** (`project-scheduling-roadmaps`) — ガントチャート作成、クリティカルパス法（CPM）分析、工程健全性監査（DCMA-14）、依存関係カスケードおよびロードマップ管理。
- 👁️ **動画解析・マルチモーダル認識** (`video-analysis-perception`) — 動画フレーム抽出、シーン・無音解析、字幕取得および AI エージェント向けマルチモーダル動画認識ツール。
- 🧊 **3Dグラフィックス・DCC・レンダリング** (`3d-graphics-rendering`) — Blender などの DCC 3Dモデリング、PBRマテリアル、UV展開、アニメーション、フォトリアルレンダリング自動化ツール。
- 🦾 **空間3D再構成・ロボティクス** (`spatial-3d-robotics`) — 動画からの 3D SLAM・ガウシアン・スプラッティング空間再構成、空間計測、ナビゲーション計画、およびロボティクス学習・シミュレーション出力（LeRobot / Isaac Sim / MuJoCo）。

</details>
<!-- CATALOG:SKILLS:END -->

---

<a id="catalog-mcps"></a>
## 2. MCP Servers（分野別）

<!-- CATALOG:MCPS:START -->
**細分類ナビゲーション（クリックで移動）：**

[🔎 Web検索・スクレイピング (`21`)](#mcps-web-search-scraping) · [🗄️ データベース・ストレージ (`19`)](#mcps-database-storage) · [📚 ナレッジベース・チーム連携 (`17`)](#mcps-knowledge-base-notes) · [☁️ DevOps・クラウド基盤 (`15`)](#mcps-devops-cloud-infra) · [📈 金融リサーチ・市場分析 (`11`)](#mcps-finance-research-quant) · [🔬 リバースエンジニアリング・バイナリ解析 (`10`)](#mcps-reverse-engineering) · [🌐 ブラウザ自動化 (`9`)](#mcps-browser-automation) · [🌿 Git・プロジェクト管理 (`9`)](#mcps-git-project-management) · [🔁 エージェントワークフロー・オーケストレーション (`9`)](#mcps-agent-workflow-orchestration) · [🧠 エージェント記憶・ナレッジグラフ (`9`)](#mcps-agent-memory-context) · [🎨 フロントエンド・UI開発 (`8`)](#mcps-frontend-ui-design) · [🔌 MCP サーバー開発 (`7`)](#mcps-mcp-server-development) · [📱 モバイルアプリ開発 (`7`)](#mcps-mobile-app-development) · [🎮 ゲーム開発・3Dエンジン (`7`)](#mcps-game-development) · [🎬 動画制作・編集 (`6`)](#mcps-video-creation) · [🖼️ 画像生成・ビジュアル素材 (`6`)](#mcps-image-generation-design) · [📝 ドキュメント作成・オフィス業務 (`5`)](#mcps-document-writing-publishing) · [🖱️ デスクトップ・GUI 自動化 (`5`)](#mcps-desktop-gui-automation) · [📊 データ分析・可視化 (`4`)](#mcps-data-analysis-visualization) · [🛡️ セキュリティ・コンプライアンス監査 (`4`)](#mcps-security-compliance-audit) · [📑 学術研究・論文 (`4`)](#mcps-academic-research-papers) · [📢 ソーシャルメディア・コンテンツ配信 (`4`)](#mcps-social-media-marketing) · [📏 3Dモデリング・CAD (`4`)](#mcps-3d-modeling-cad) · [🏗️ アーキテクチャ設計・計画 (`3`)](#mcps-architecture-planning) · [⚔️ ペネトレーションテスト・レッドチーム (`3`)](#mcps-penetration-testing) · [📣 デジタルマーケティング・運用型広告 (`3`)](#mcps-digital-marketing-ads) · [📁 ローカルファイルシステム操作 (`3`)](#mcps-local-filesystem-ops) · [🚄 旅行・交通機関 (`3`)](#mcps-travel-transportation) · [🏠 スマートホーム・IoT・ネットワーク機器 (`3`)](#mcps-smart-home-iot) · [🐛 デバッグ・テスト検証 (`2`)](#mcps-debugging-testing) · [🎙️ 音声・オーディオ・音楽 (`2`)](#mcps-audio-speech-music) · [🎓 教育・学習ガイド (`2`)](#mcps-education-learning-guides) · [📡 監視・オブザーバビリティ (`2`)](#mcps-monitoring-observability) · [🧭 SEO・AI検索・ASO最適化 (`2`)](#mcps-seo-search-marketing) · [⚙️ バックエンド・API開発 (`2`)](#mcps-backend-api-development) · [🖥️ OS・システムユーティリティ (`2`)](#mcps-os-system-utilities) · [🎛️ EDA・PCB 設計 (`2`)](#mcps-eda-pcb-design) · [⚖️ 法令・判例リサーチ (`2`)](#mcps-legal-research-law) · [🏛️ 政府・公共オープンデータ (`2`)](#mcps-government-public-data) · [🎞️ マルチモーダルメディア生成 (`2`)](#mcps-multimodal-media-generation) · [🛰️ OSINT・グローバルインテリジェンス (`2`)](#mcps-osint-global-intelligence) · [🤝 CRM・営業オペレーション (`2`)](#mcps-crm-sales-ops) · [🔦 コード検索・コードインテリジェンス (`2`)](#mcps-code-search-intelligence) · [🧾 会計・簿記 (`2`)](#mcps-accounting-bookkeeping) · [💻 IDE・コードエディタ連携 (`2`)](#mcps-ide-code-editor) · [🔍 コードレビュー・リファクタリング (`1`)](#mcps-code-review-refactoring) · [🤖 AI/ML・モデル運用 (`1`)](#mcps-ai-ml-model-ops) · [🧐 批判的思考・事実確認 (`1`)](#mcps-critical-thinking-verification) · [💳 決済・EC・課金基盤 (`1`)](#mcps-payment-ecommerce) · [📈 マーケティング・プロダクト分析 (`1`)](#mcps-marketing-analytics) · [🚀 マーケティング・グロース (`1`)](#mcps-marketing-growth) · [✅ 個人の生産性・集中支援 (`1`)](#mcps-personal-productivity) · [⚡ システムプログラミング (`1`)](#mcps-systems-programming) · [💡 スタートアップ戦略・事業検証 (`1`)](#mcps-startup-business-validation) · [🕒 時刻・タイムゾーンツール (`1`)](#mcps-time-timezone-utilities) · [🧮 科学技術・工学計算 (`1`)](#mcps-scientific-engineering-computing) · [🧱 CMS・ウェブサイトビルダー (`1`)](#mcps-cms-website-management) · [❤️ 健康・フィットネス・生体データ (`1`)](#mcps-health-fitness-tracking) · [🚨 SecOps・脅威インテリジェンス (`1`)](#mcps-secops-threat-intelligence) · [🗺️ 地図・地理空間 (`1`)](#mcps-maps-geospatial) · [🏭 産業オートメーション・PLC (`1`)](#mcps-industrial-automation-plc) · [💰 個人財務・家計管理 (`1`)](#mcps-personal-finance-budgeting) · [📲 SMS・電話番号認証 (`1`)](#mcps-sms-phone-verification) · [⛓️ ブロックチェーン・Web3 (`1`)](#mcps-blockchain-web3) · [🧪 API 統合・テスト (`1`)](#mcps-api-integration-testing) · [📖 ライブラリ公式ドキュメント・文脈 (`1`)](#mcps-library-docs-context) · [📐 技術図解・アーキテクチャ可視化 (`1`)](#mcps-diagramming-technical-visuals) · [📅 プロジェクト工程管理・ガントチャート (`1`)](#mcps-project-scheduling-roadmaps) · [👁️ 動画解析・マルチモーダル認識 (`1`)](#mcps-video-analysis-perception) · [🧊 3Dグラフィックス・DCC・レンダリング (`1`)](#mcps-3d-graphics-rendering) · [🦾 空間3D再構成・ロボティクス (`1`)](#mcps-spatial-3d-robotics)

<a id="mcps-architecture-planning"></a>
#### 🏗️ アーキテクチャ設計・計画 (3)

_要件整理、ブレインストーミング、システム設計、実装計画の作成。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Sequential Thinking MCP サーバー](mcps/sequentialthinking-mcp) | 思考の修正・分岐・仮説検証に対応した構造化ステップ思考ツール（sequentialthinking）を提供する公式 MCP サーバー。 | `MIT` | 92,428 | [`PASS`](mcps/sequentialthinking-mcp/AUDIT.md) (2026-12-02) |
| [AOCI-CODE MCP サーバー](mcps/aoci-code-mcp) | コードベースとDBスキーマの永続的なGit管理インデックスを維持・提供するローカル優先Go製MCPサーバー。 | `NOASSERTION` | 3,170 | [`PASS_WITH_NOTES`](mcps/aoci-code-mcp/AUDIT.md) (2026-12-02) |
| [Spec-Driven Development MCP サーバー](mcps/mcp-server-spec-driven-development) | EARS形式の要件定義、設計書生成、コード生成の仕様駆動開発プロンプトを提供するMCPサーバー。 | `MIT` | 440 | [`PASS`](mcps/mcp-server-spec-driven-development/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-debugging-testing"></a>
#### 🐛 デバッグ・テスト検証 (2)

_根本原因の調査、テスト駆動開発、不安定テストの切り分け、品質検証。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [WinDbg MCP サーバー](mcps/mcp-windbg) | Windows の cdb.exe / kd.exe を駆動してクラッシュダンプ解析、リモートデバッグ、カーネルデバッグを行う Python製 MCP サーバー。 | `MIT` | 1,685 | [`PASS_WITH_NOTES`](mcps/mcp-windbg/AUDIT.md) (2026-12-02) |
| [MCP Server Tauri](mcps/mcp-server-tauri) | Tauri v2 アプリの UI 自動化、スクリーンショット、IPC 監視、モバイルエミュレータやコンソールログ取得を行う MCP サーバーです。 | `MIT` | 339 | [`PASS`](mcps/mcp-server-tauri/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-code-review-refactoring"></a>
#### 🔍 コードレビュー・リファクタリング (1)

_PRレビュー、安全なリファクタリング、性能改善、保守性向上。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Context+ セマンティックコード MCP サーバー](mcps/contextplus-mcp) | Tree-sitter AST、Ollama/OpenAI埋め込み、影響範囲追跡、静的解析、メモリグラフを組み合わせた大規模コードベース向けMCPサーバー。 | `MIT` | 1,988 | [`PASS_WITH_NOTES`](mcps/contextplus-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-frontend-ui-design"></a>
#### 🎨 フロントエンド・UI開発 (8)

_Web/モバイルUI構築、デザインシステム、アクセシビリティ、プロトタイプ制作。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Talk to Figma MCP](mcps/cursor-talk-to-figma-mcp) | AIエージェントがFigmaのデザインをプログラムで読み取り・編集できるようにするMCPサーバー、WebSocketリレー、Figmaプラグイン。 | `MIT` | 7,144 | [`PASS_WITH_NOTES`](mcps/cursor-talk-to-figma-mcp/AUDIT.md) (2026-12-02) |
| [Magic MCP (21st.dev)](mcps/magic-mcp) | 21st.dev向けのstdio-to-HTTP互換MCPプロキシおよびプラグイン。React/Tailwind UIコンポーネントの検索、コード取得、AI生成に対応。 | `ISC` | 6,714 | [`PASS_WITH_NOTES`](mcps/magic-mcp/AUDIT.md) (2026-12-02) |
| [Design Extract (designlang) MCP](mcps/design-extract-mcp) | PlaywrightでWebサイトのデザインシステムを抽出し、DTCGトークン、Tailwind、Figma変数、ブランドドリフト検証を提供するMCPサーバー。 | `MIT` | 5,250 | [`PASS_WITH_NOTES`](mcps/design-extract-mcp/AUDIT.md) (2026-12-02) |
| [shadcn/ui v4 MCP サーバー](mcps/shadcn-ui-mcp-server) | React・Svelte・Vue・React Native 向けの shadcn/ui v4 コンポーネントソース、デモ、ブロック、メタデータを取得できる MCP サーバー。 | `MIT` | 3,114 | [`PASS`](mcps/shadcn-ui-mcp-server/AUDIT.md) (2026-12-02) |
| [Figma MCP Server (公式ガイド・リモートMCP)](mcps/mcp-server-guide) | Figma のデザインコンテキスト、変数、コンポーネント情報を AI エージェントへ提供する公式リモート Streamable HTTP MCP サーバー。 | `NOASSERTION` | 2,252 | [`PASS_WITH_NOTES`](mcps/mcp-server-guide/AUDIT.md) (2026-12-02) |
| [Figwright MCP](mcps/figwright-mcp) | ローカルの Figma プラグインと連携し、デザインからコード生成およびキャンバス編集を双方向に行う無料 MCP サーバー。 | `MIT` | 1,615 | [`PASS_WITH_NOTES`](mcps/figwright-mcp/AUDIT.md) (2026-12-02) |
| [Figma MCP Bridge](mcps/figma-mcp-bridge) | ローカルWebSocket経由でFigmaおよびFigJamのライブデータをAIツールに連携し、REST APIのレート制限を回避するプラグイン兼MCPサーバー。 | `MIT` | 981 | [`PASS_WITH_NOTES`](mcps/figma-mcp-bridge/AUDIT.md) (2026-12-02) |
| [Next.js DevTools MCP](mcps/next-devtools-mcp) | 実行中のNext.js 16+開発サーバーに接続し、リアルタイムエラーやルート・ログ、バージョン対応ドキュメントを参照できる公式MCPサーバー。 | `MIT` | 836 | [`PASS_WITH_NOTES`](mcps/next-devtools-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-browser-automation"></a>
#### 🌐 ブラウザ自動化 (9)

_ブラウザ操作、アクセシビリティツリー解析、フォーム操作、E2E自動化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Chrome DevTools MCP](mcps/chrome-devtools-mcp) | ライブのChromeブラウザ制御、ネットワーク/DOM検査、パフォーマンス計測を提供するGoogle公式MCPサーバー。 | `Apache-2.0` | 60,128 | [`PASS_WITH_NOTES`](mcps/chrome-devtools-mcp/AUDIT.md) (2026-12-02) |
| [Playwright MCP（Microsoft公式）](mcps/playwright-mcp) | 構造化アクセシビリティスナップショットでWeb操作・自動化を行うMicrosoft公式Playwright MCPサーバー。 | `Apache-2.0` | 40,401 | [`PASS_WITH_NOTES`](mcps/playwright-mcp/AUDIT.md) (2026-12-02) |
| [Browser MCP](mcps/mcp) | ペアリング済みの MV3 拡張機能と Playwright を通じて、ユーザーの Chrome ブラウザ上のタブを AI エージェントから直接操作するローカル MCP サーバー。 | `Apache-2.0` | 7,436 | [`PASS_WITH_NOTES`](mcps/mcp/AUDIT.md) (2026-12-02) |
| [BrowserTools MCP](mcps/browser-tools-mcp) | ログイン中のChromeセッションからコンソールログ、ネットワーク通信、スクリーンショット、Lighthouse監査を取得するMCPサーバーおよび拡張機能。 | `MIT` | 7,347 | [`PASS_WITH_NOTES`](mcps/browser-tools-mcp/AUDIT.md) (2026-12-02) |
| [Stealth Browser MCP](mcps/stealth-browser-mcp) | nodriver と CDP を用いたステルス Chrome ブラウザ自動化 MCP サーバー。DOM クローンやネットワークフックに対応。 | `MIT` | 3,403 | [`PASS_WITH_NOTES`](mcps/stealth-browser-mcp/AUDIT.md) (2026-12-02) |
| [Ui.Vision RPA MCP サーバー](mcps/rpa-mcp) | OCR・画像認識・JSマクロ・マウス/キーボード操作でブラウザとデスクトップを自動化するUi.Vision MCPブリッジサーバー。 | `AGPL-family` | 2,114 | [`PASS_WITH_NOTES`](mcps/rpa-mcp/AUDIT.md) (2026-12-02) |
| [Browser Use MCP サーバー](mcps/browser-use-mcp-server) | browser-use・Playwright・OpenAI モデルを用いて AI エージェントが Web ブラウザを自動操作できる MCP サーバー（SSE・stdio 対応）。 | `MIT` | 849 | [`PASS_WITH_NOTES`](mcps/browser-use-mcp-server/AUDIT.md) (2026-12-02) |
| [axuse MCP](mcps/axuse-mcp) | CDPとアクセシビリティツリーを用いて高速・低トークンでブラウザやデスクトップを自動操作する依存関係ゼロのNode.js MCPサーバー。 | `NOASSERTION` | 815 | [`PASS_WITH_NOTES`](mcps/axuse-mcp/AUDIT.md) (2026-12-02) |
| [Puppeteer MCP サーバー](mcps/puppeteer-mcp-server) | Puppeteerを用いて新規ブラウザや既存のChromeタブを操作し、遷移・クリック・入力・スクリーンショット・JS実行を行うMCPサーバー。 | `MIT` | 492 | [`PASS_WITH_NOTES`](mcps/puppeteer-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-web-search-scraping"></a>
#### 🔎 Web検索・スクレイピング (21)

_Web検索、Markdown抽出、サイトクロール、構造化データ収集。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Scrapling MCP サーバー](mcps/scrapling-mcp) | TLS フィンガープリント偽装・永続ブラウザセッション・ARIA スナップショット操作・インジェクション対策済み Markdown 抽出を備えた 17 ツール MCP サーバー。 | `BSD-3-Clause` | 108,030 | [`PASS_WITH_NOTES`](mcps/scrapling-mcp/AUDIT.md) (2026-12-05) |
| [Fetch MCP サーバー](mcps/fetch-mcp) | URL から Web コンテンツを取得し Markdown に変換する公式 MCP サーバー。robots.txt 遵守やプライベート IP 遮断による SSRF 対策を備えています。 | `MIT` | 92,428 | [`PASS_WITH_NOTES`](mcps/fetch-mcp/AUDIT.md) (2026-12-02) |
| [Douyin & TikTok Download API MCP](mcps/douyin-tiktok-download-api-mcp) | Douyin・TikTok・Bilibiliのデータ取得、透かしなし動画保存、オフライン音声文字起こしを行うセルフホスト型MCPサーバー。 | `Apache-2.0` | 21,690 | [`PASS_WITH_NOTES`](mcps/douyin-tiktok-download-api-mcp/AUDIT.md) (2026-12-02) |
| [Apify MCP サーバー](mcps/apify-mcp-server) | 数千の Apify Store スクレイパー、クローラー、Web 検索・取得ツールおよびクラウドデータセットを AI エージェントに提供する公式 MCP サーバー。 | `MIT` | 18,857 | [`PASS_WITH_NOTES`](mcps/apify-mcp-server/AUDIT.md) (2026-12-02) |
| [Firecrawl MCP サーバー](mcps/firecrawl-mcp) | Web検索・Markdown抽出・サイトクロール・ドキュメント解析を提供するFirecrawl公式MCPサーバー。 | `MIT` | 7,972 | [`PASS_WITH_NOTES`](mcps/firecrawl-mcp/AUDIT.md) (2026-12-02) |
| [Exa MCP サーバー](mcps/exa-mcp-server) | AIエージェントをExaのWeb検索、ページ取得、コードコンテキスト、ディープリサーチ機能に接続する公式MCPサーバー。 | `MIT` | 5,289 | [`PASS_WITH_NOTES`](mcps/exa-mcp-server/AUDIT.md) (2026-12-02) |
| [Deep Research MCP サーバー](mcps/deep-research-mcp) | マルチLLMによるWeb検索と調査レポート生成のためのStreamable HTTP・SSE MCPエンドポイントを提供するNext.jsアプリ。 | `MIT` | 4,690 | [`PASS_WITH_NOTES`](mcps/deep-research-mcp/AUDIT.md) (2026-12-02) |
| [Tavily MCP サーバー](mcps/tavily-mcp) | リアルタイム AI Web 検索、URL コンテンツ抽出、サイトクロール、サイトマップ生成、深層リサーチを提供する Tavily 公式 MCP サーバー。 | `MIT` | 2,511 | [`PASS_WITH_NOTES`](mcps/tavily-mcp/AUDIT.md) (2026-12-05) |
| [Webclaw MCP](mcps/webclaw-mcp) | Rust製の高速・ローカルファーストなWebスクレイピング、クロール、サイトマップ取得、LLM向けMarkdown抽出MCPサーバー。オプションでクラウド連携に対応。 | `GPL-family` | 2,465 | [`PASS_WITH_NOTES`](mcps/webclaw-mcp/AUDIT.md) (2026-12-02) |
| [Grounded Docs MCP サーバー](mcps/docs-mcp-server) | Webサイト・GitHub・npm/PyPI・ローカル文書をクロールしてSQLite FTSやベクトル検索で提供するドキュメントMCPサーバー。 | `MIT` | 1,931 | [`PASS_WITH_NOTES`](mcps/docs-mcp-server/AUDIT.md) (2026-12-02) |
| [Brave Search MCP Server](mcps/brave-search-mcp-server) | Brave Search API 経由で Web・ローカル・ニュース・画像・動画検索や LLM コンテキスト、Answers を提供する公式 MCP サーバー。 | `MIT` | 1,604 | [`PASS`](mcps/brave-search-mcp-server/AUDIT.md) (2026-12-02) |
| [DuckDuckGo MCP Server](mcps/duckduckgo-mcp-server) | レート制限と SSRF 保護を備え、DuckDuckGo 検索および Web ページの本文・Markdown 抽出を行う MCP サーバー。 | `MIT` | 1,598 | [`PASS`](mcps/duckduckgo-mcp-server/AUDIT.md) (2026-12-02) |
| [SearXNG MCP サーバー](mcps/mcp-searxng) | SSRF 保護を備え、SearXNG による Web 検索・ページネーション・URL/PDF コンテンツ抽出を行うプライバシー重視の MCP サーバー。 | `MIT` | 1,400 | [`PASS`](mcps/mcp-searxng/AUDIT.md) (2026-12-02) |
| [search2ai MCP](mcps/search2ai-mcp) | 複数の検索・ニュース・ページ抽出プロバイダーをフォールバック付きで統合するセルフホスト型検索ゲートウェイMCPサーバー。 | `MIT` | 1,289 | [`PASS`](mcps/search2ai-mcp/AUDIT.md) (2026-12-02) |
| [Ref Tools MCP](mcps/ref-tools-mcp) | 公開・非公開ライブラリや API の技術ドキュメントを高効率に検索し Markdown で取得する MCP サーバー。 | `MIT` | 1,188 | [`PASS`](mcps/ref-tools-mcp/AUDIT.md) (2026-12-02) |
| [RedNote（小紅書）MCP サーバー](mcps/rednote-mcp) | Playwright を利用して小紅書（RedNote）のノート検索・本文取得・コメント取得を行う MCP サーバー。 | `MIT` | 1,136 | [`PASS_WITH_NOTES`](mcps/rednote-mcp/AUDIT.md) (2026-12-02) |
| [EveryInfra リモート MCP ＆ プラグイン](mcps/everyinfra-agent-plugins-mcp) | TikTok、Instagram、Amazon、小紅書など 100 以上のプラットフォームから構造化データを取得し、Web 検索・CAPTCHA 解決を提供するリモート MCP サーバー。 | `Apache-2.0` | 1,116 | [`PASS_WITH_NOTES`](mcps/everyinfra-agent-plugins-mcp/AUDIT.md) (2026-12-02) |
| [x-reader MCP サーバー](mcps/x-reader-mcp) | X・YouTube・Bilibili・Telegram・RSS・Web記事などを構造化データとして取得し、証拠ステータス付きで返す汎用MCPサーバー。 | `MIT` | 996 | [`PASS_WITH_NOTES`](mcps/x-reader-mcp/AUDIT.md) (2026-12-02) |
| [ask-search MCP サーバー](mcps/ask-search-mcp) | SearxNG をラップしオプションで Tavily にも対応するセルフホスト型 Web・ニュース検索 MCP サーバー／CLI。標準では有料 API キー不要です。 | `MIT` | 539 | [`PASS`](mcps/ask-search-mcp/AUDIT.md) (2026-12-02) |
| [MCP Reddit サーバー](mcps/mcp-reddit) | redditwarp を利用して Reddit の人気スレッド、投稿詳細、コメントツリーを取得する MCP サーバー。 | `MIT` | 439 | [`PASS`](mcps/mcp-reddit/AUDIT.md) (2026-12-02) |
| [MCP Omnisearch](mcps/mcp-omnisearch) | Tavily・Brave・Kagi・Exa・GitHub・Linkup・Firecrawl の検索・抽出 API を隔離された QuickJS サンドボックス経由で提供する統合 MCP サーバー。 | `MIT` | 359 | [`PASS`](mcps/mcp-omnisearch/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-video-creation"></a>
#### 🎬 動画制作・編集 (6)

_AI動画生成、絵コンテ作成、FFmpeg編集、字幕処理、ショート動画制作。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [FFmpeg Skill MCP サーバー](mcps/ffmpeg-skill) | 機械可読コントラクトに基づく 41 種の FFmpeg 動画・音声編集、字幕、ラウドネス、検証ツールを提供するローカル stdio MCP サーバー（クラウド送信なし）。 | `MIT` | 14,523 | [`PASS_WITH_NOTES`](mcps/ffmpeg-skill/AUDIT.md) (2026-12-06) |
| [Adobe Premiere Pro MCP](mcps/adobe-premiere-pro-mcp) | ローカルの MCP サーバーと CEP ブリッジにより、Adobe Premiere Pro のプロジェクト検査、タイムライン編集、音声処理、書き出しを 283 ツールで自動化します。 | `MIT` | 974 | [`PASS_WITH_NOTES`](mcps/adobe-premiere-pro-mcp/AUDIT.md) (2026-12-02) |
| [After Effects MCP Server](mcps/after-effects-mcp) | ExtendScriptブリッジパネルを介してAdobe After Effectsのコンポジション、レイヤー、キーフレーム、エフェクトを操作するMCPサーバー。 | `MIT` | 971 | [`PASS_WITH_NOTES`](mcps/after-effects-mcp/AUDIT.md) (2026-12-02) |
| [Flow MCP (Google Flow 自動化)](mcps/flow-mcp) | Chrome CDP で Google Flow を操作し、AI 動画・画像生成、ローカル音声合成、FFmpeg 編集を行うローカル MCP サーバー。 | `NOASSERTION` | 912 | [`PASS_WITH_NOTES`](mcps/flow-mcp/AUDIT.md) (2026-12-02) |
| [Manim MCP Server](mcps/manim-mcp-server) | Manim のアニメーション用 Python スクリプトを実行し、数式・解説動画をローカル生成するシンプルな stdio MCP サーバー。 | `MIT` | 664 | [`PASS_WITH_NOTES`](mcps/manim-mcp-server/AUDIT.md) (2026-12-02) |
| [YouTube Transcript MCP Server](mcps/mcp-server-youtube-transcript) | YouTube 動画の字幕・トランスクリプト抽出と TwelveLabs による動画解析に対応する MCP サーバー。 | `MIT` | 610 | [`PASS`](mcps/mcp-server-youtube-transcript/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-image-generation-design"></a>
#### 🖼️ 画像生成・ビジュアル素材 (6)

_AI画像生成、図解・SVG生成、画像加工、ブランドビジュアル制作。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Next AI Draw.io MCP](mcps/next-ai-draw-io-mcp) | ライブブラウザプレビュー、履歴管理、各種クラウドアイコンを備え、draw.io図を作成・編集するMCPサーバー。 | `Apache-2.0` | 37,294 | [`PASS_WITH_NOTES`](mcps/next-ai-draw-io-mcp/AUDIT.md) (2026-12-02) |
| [MeiGen AI Design MCP](mcps/meigen-ai-design-mcp) | プロンプト着想の検索や最新AIモデルによる画像・動画生成をMeiGen経由で行うリモートMCPブリッジ。 | `MIT` | 1,814 | [`PASS_WITH_NOTES`](mcps/meigen-ai-design-mcp/AUDIT.md) (2026-12-02) |
| [Draw.io MCP サーバー](mcps/drawio-mcp-server) | Draw.io (diagrams.net) のフローチャート、アーキテクチャ図、Mermaid図の作成・検査・エクスポートを行う内蔵エディター付きMCPサーバー。 | `MIT` | 1,505 | [`PASS`](mcps/drawio-mcp-server/AUDIT.md) (2026-12-02) |
| [Aseprite MCP サーバー](mcps/aseprite-mcp) | 123のツールと視覚フィードバックを備え、Asepriteでドット絵やスプライトアニメーションを作成するPython製MCPサーバー。 | `MIT` | 1,092 | [`PASS_WITH_NOTES`](mcps/aseprite-mcp/AUDIT.md) (2026-12-02) |
| [Nano Banana MCP Server](mcps/nanobanana-mcp-server) | Google Gemini を利用した AI 画像生成・編集 MCP サーバー。スマートモデル選択、4K 出力、Google 検索グラウンディング、Files API に対応。 | `MIT` | 408 | [`PASS_WITH_NOTES`](mcps/nanobanana-mcp-server/AUDIT.md) (2026-12-02) |
| [Photoshop Python API MCP サーバー](mcps/photoshop-python-api-mcp-server) | WindowsのCOMインターフェース経由でAdobe Photoshopを操作し、ドキュメント・レイヤー編集やJSXスクリプト実行を行うMCPサーバー。 | `MIT` | 363 | [`PASS_WITH_NOTES`](mcps/photoshop-python-api-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-audio-speech-music"></a>
#### 🎙️ 音声・オーディオ・音楽 (2)

_音声文字起こし、音声合成（TTS）、ポッドキャスト編集、音響処理。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Ableton Live MCP サーバー](mcps/ableton-mcp) | Ableton Live を自然言語で操作し、トラック・MIDI クリップ作成や楽曲構成・再生制御を行う MCP サーバー。 | `MIT` | 3,485 | [`PASS_WITH_NOTES`](mcps/ableton-mcp/AUDIT.md) (2026-12-02) |
| [Spotify MCP サーバー](mcps/spotify-mcp-server) | Spotifyの再生制御、楽曲検索、ライブラリ管理、プレイリスト編集をstdioおよびHTTPで行う軽量MCPサーバー。 | `MIT` | 527 | [`PASS`](mcps/spotify-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-document-writing-publishing"></a>
#### 📝 ドキュメント作成・オフィス業務 (5)

_PDF/Word/PPT/Excel処理、技術文書作成、翻訳・ローカライズ、公開作業。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Excel MCP サーバー](mcps/excel-mcp-server) | Microsoft Excel 不要で数式・グラフ・ピボットテーブル付きワークブックを作成・編集できる Python 製 MCP サーバー。 | `MIT` | 4,394 | [`PASS`](mcps/excel-mcp-server/AUDIT.md) (2026-12-02) |
| [kordoc MCP](mcps/kordoc-mcp) | HWP・HWPX・PDF・Office・スキャン画像を Markdown へ変換し、HWPX 生成・フォーム入力・差分比較・レンダリングを行う MCP サーバー。 | `MIT` | 3,203 | [`PASS_WITH_NOTES`](mcps/kordoc-mcp/AUDIT.md) (2026-12-02) |
| [Markdownify MCP サーバー](mcps/markdownify-mcp) | PDF・画像・音声・Office文書・Webページ・YouTube字幕・GitリポジトリをMarkdownへ変換するMCPサーバー。 | `MIT` | 3,008 | [`PASS_WITH_NOTES`](mcps/markdownify-mcp/AUDIT.md) (2026-12-02) |
| [anymd MCP サーバー](mcps/anymd-mcp) | PDF・Office・EPUB・HTML・画像OCR・音声動画をローカルでMarkdownへ変換する高速なRust製MCPサーバー。 | `MIT` | 1,084 | [`PASS`](mcps/anymd-mcp/AUDIT.md) (2026-12-02) |
| [Excel MCP サーバー](mcps/negokaz-excel-mcp-server) | Microsoft Excelファイルの数式・値・書式・テーブルを読み書きし、Windowsでは画面キャプチャも行えるGo製MCPサーバー。 | `MIT` | 1,047 | [`PASS`](mcps/negokaz-excel-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-knowledge-base-notes"></a>
#### 📚 ナレッジベース・チーム連携 (17)

_Wiki、ノート管理、カレンダー・メール、チャット連携などの協業ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Google Workspace MCP サーバー](mcps/google-workspace-mcp) | Gmail、Drive、Calendar、Docs、Sheets、Slides、Chat 等の操作を OAuth 認証で提供する包括的 Google Workspace MCP サーバー。 | `MIT` | 3,612 | [`PASS_WITH_NOTES`](mcps/google-workspace-mcp/AUDIT.md) (2026-12-02) |
| [Slack MCP サーバー](mcps/slack-mcp-server) | stdio/SSE/HTTP、OAuthまたはブラウザセッション認証、スマート履歴取得、DM・検索・制御付き投稿に対応するGo製Slack MCPサーバー。 | `MIT` | 1,909 | [`PASS_WITH_NOTES`](mcps/slack-mcp-server/AUDIT.md) (2026-12-02) |
| [Arkon MCP サーバー](mcps/arkon-mcp) | 社内文書をRBAC・OAuth 2.1・pgvector意味検索付きの権限スコープ別Wikiにコンパイルして提供するセルフホスト型エンタープライズ知識ハブ兼FastMCPサーバー。 | `NOASSERTION` | 1,533 | [`PASS_WITH_NOTES`](mcps/arkon-mcp/AUDIT.md) (2026-12-02) |
| [Microsoft 365 MCP サーバー](mcps/ms-365-mcp-server) | Microsoft Graph API 経由で Outlook、カレンダー、OneDrive、Teams、SharePoint などと連携する Microsoft 365 用 MCP サーバー。 | `MIT` | 1,184 | [`PASS`](mcps/ms-365-mcp-server/AUDIT.md) (2026-12-02) |
| [ChatSum MCP サーバー](mcps/mcp-server-chatsum) | ローカルのSQLiteチャット履歴データベースを検索・要約するTypeScript製MCPサーバー。 | `NOASSERTION` | 1,028 | [`PASS_WITH_NOTES`](mcps/mcp-server-chatsum/AUDIT.md) (2026-12-02) |
| [Notion MCP サーバー](mcps/mcp-notion-server) | ページ閲覧・編集、スキーマ対応データソース検索、インタラクティブ MCP Apps を備えた Notion API 連携サーバー。 | `MIT` | 926 | [`PASS`](mcps/mcp-notion-server/AUDIT.md) (2026-12-02) |
| [LINE Bot MCP サーバー](mcps/line-bot-mcp-server) | AI エージェントと LINE 公式アカウントを連携する公式 LINE Messaging API MCP サーバー。テキスト/Flex メッセージ送信、リッチメニュー管理、プロフィールやフォロワー取得に対応。 | `Apache-2.0` | 809 | [`PASS_WITH_NOTES`](mcps/line-bot-mcp-server/AUDIT.md) (2026-12-02) |
| [Obsidian MCP Server](mcps/obsidian-mcp-server) | Local REST APIプラグイン経由でObsidianノートの読み書き・検索・フロントマターやタグ編集を行うMCPサーバー。フォルダ単位の権限制御に対応。 | `Apache-2.0` | 722 | [`PASS_WITH_NOTES`](mcps/obsidian-mcp-server/AUDIT.md) (2026-12-02) |
| [WeRead MCP Server](mcps/mcp-server-weread) | 微信読書（WeRead）の本棚、読書進捗、ハイライト、メモ、人気レビューを検索・取得する MCP サーバー。 | `MIT` | 588 | [`PASS_WITH_NOTES`](mcps/mcp-server-weread/AUDIT.md) (2026-12-02) |
| [Obsidian Semantic Vault MCP プラグイン](mcps/obsidian-mcp-plugin) | Obsidian 内で動作する Streamable HTTP MCP サーバーを内蔵し、ボールトの読み書き・検索・リンクグラフ探索を権限制御付きで提供するプラグイン。 | `MIT` | 472 | [`PASS`](mcps/obsidian-mcp-plugin/AUDIT.md) (2026-12-02) |
| [Outlook / M365 MCP サーバー](mcps/outlook-mcp) | Microsoft Graph API経由でOutlookのメール・予定表・フォルダ・ルール、OneDrive、Power Automateを操作するMCPサーバー。 | `NOASSERTION` | 461 | [`PASS_WITH_NOTES`](mcps/outlook-mcp/AUDIT.md) (2026-12-02) |
| [Nextcloud MCP サーバー](mcps/nextcloud-mcp-server) | Nextcloud のノート、カレンダー、連絡先、ファイル、Deck、メール等 110 以上のツールを AI に公開する MCP サーバー。 | `GPL-family` | 427 | [`PASS`](mcps/nextcloud-mcp-server/AUDIT.md) (2026-12-02) |
| [Email (IMAP/SMTP) MCP サーバー](mcps/mcp-email-server) | IMAP/SMTP 経由で複数メールアカウントの閲覧・検索・整理・送信を行うクロスプラットフォーム MCP サーバー。 | `BSD-3-Clause` | 416 | [`PASS`](mcps/mcp-email-server/AUDIT.md) (2026-12-02) |
| [WhatsApp MCP サーバー](mcps/whatsapp-mcp) | 連絡先検索、チャット履歴閲覧、音声文字起こし、メッセージ・メディア送信をローカル Go ブリッジ経由で行う WhatsApp 向け MCP サーバー。 | `MIT` | 354 | [`PASS`](mcps/whatsapp-mcp/AUDIT.md) (2026-12-02) |
| [MCP ドキュメントサーバー](mcps/mcp-documentation-server) | Orama ベクトル検索、ローカル埋め込み、PDF/MD/TXT 取り込み、Web UI、任意の Gemini AI 検索を備えたローカルファーストの MCP ナレッジベースサーバーです。 | `MIT` | 347 | [`PASS_WITH_NOTES`](mcps/mcp-documentation-server/AUDIT.md) (2026-12-02) |
| [AFFiNE MCP サーバー](mcps/affine-mcp-server) | AFFiNE Cloud やセルフホスト環境に対応し、ワークスペース・ドキュメント・データベース・コラボ API を stdio / HTTP で操作できる公式準拠 MCP サーバーです。 | `MIT` | 339 | [`PASS`](mcps/affine-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP iCal サーバー](mcps/mcp-ical) | PyObjC EventKit を使用して macOS カレンダーの一覧取得、予定検索、イベントの作成・更新を行う MCP サーバー。 | `MIT` | 335 | [`PASS_WITH_NOTES`](mcps/mcp-ical/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-data-analysis-visualization"></a>
#### 📊 データ分析・可視化 (4)

_データ探索、BIレポート、統計分析、インタラクティブグラフ生成。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [AntV チャート MCP サーバー](mcps/mcp-server-chart) | 26種類以上のチャート・図表・ピボットテーブル・地図を生成する AntV 製 MCP サーバー（stdio/SSE/Streamable HTTP 対応）。 | `MIT` | 4,423 | [`PASS_WITH_NOTES`](mcps/mcp-server-chart/AUDIT.md) (2026-12-02) |
| [data.gouv.fr MCP サーバー](mcps/datagouv-mcp) | フランス国立オープンデータ基盤 data.gouv.fr のデータセット検索・表データ照会・API 仕様取得を行う公式 MCP サーバーです。 | `MIT` | 1,644 | [`PASS`](mcps/datagouv-mcp/AUDIT.md) (2026-12-02) |
| [Jupyter MCP Server](mcps/jupyter-mcp-server) | AI エージェントが Jupyter Notebook とリアルタイムに連携し、セル操作やコード実行、サンドボックス拡張を行える MCP サーバー。 | `BSD-3-Clause` | 1,336 | [`PASS`](mcps/jupyter-mcp-server/AUDIT.md) (2026-12-02) |
| [dbt MCP Server](mcps/dbt-mcp) | dbt Core・Fusion・Platform と連携し、SQL 実行、Semantic Layer 照会、リネージ確認を行う公式 MCP サーバー。 | `Apache-2.0` | 626 | [`PASS`](mcps/dbt-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-database-storage"></a>
#### 🗄️ データベース・ストレージ (19)

_SQL/NoSQLデータベース、ベクトルDB、オブジェクトストレージ、クラウドドライブ。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [pRESTd 読み取り専用 SQL MCP サーバー](mcps/prest-mcp) | PostgreSQL および MySQL 8 向けに即時 REST と読み取り専用 MCP エンドポイント（/_mcp）を提供する Go サーバー。JWT 認証、テーブル ACL 制御、100 行上限制限を備えています。 | `MIT` | 4,641 | [`PASS_WITH_NOTES`](mcps/prest-mcp/AUDIT.md) (2026-12-10) |
| [DBHub データベース MCP サーバー](mcps/dbhub-mcp) | PostgreSQL・MySQL・SQLite 等に対応したトークン効率の高いデータベース MCP サーバー。読み取り専用や SSH トンネルに対応。 | `MIT` | 4,036 | [`PASS_WITH_NOTES`](mcps/dbhub-mcp/AUDIT.md) (2026-12-02) |
| [Supabase 公式 MCP サーバー](mcps/supabase-mcp) | Postgres データベースのクエリ実行、マイグレーション管理、ログ・アドバイザー確認、プロジェクト操作を行う Supabase 公式 MCP サーバー。 | `Apache-2.0` | 3,032 | [`PASS_WITH_NOTES`](mcps/supabase-mcp/AUDIT.md) (2026-12-03) |
| [MySQL MCP Server (@benborla29/mcp-server-mysql)](mcps/mcp-server-mysql) | デフォルト読み取り専用、スキーマ別権限、PII マスキング、SSH トンネル対応を備えた MySQL 用 MCP サーバー。 | `MIT` | 2,232 | [`PASS_WITH_NOTES`](mcps/mcp-server-mysql/AUDIT.md) (2026-12-02) |
| [pg-aiguide MCP Server](mcps/pg-aiguide-mcp) | PostgreSQL・TimescaleDB・PostGIS公式ドキュメントの意味検索と厳選Postgresベストプラクティスを提供するTigerData製MCPサーバー。 | `Apache-2.0` | 1,890 | [`PASS`](mcps/pg-aiguide-mcp/AUDIT.md) (2026-12-02) |
| [MySQL MCP サーバー](mcps/mysql-mcp-server) | STDIO や SSE 経由で安全な MySQL データベース探索、スキーマ取得、データサンプリング、SQL 実行を行う MCP サーバー。 | `MIT` | 1,423 | [`PASS`](mcps/mysql-mcp-server/AUDIT.md) (2026-12-02) |
| [MongoDB MCP サーバー](mcps/mongodb-mcp-server) | MongoDB データベースおよび MongoDB Atlas クラスターに接続し、クエリや管理を行う公式 MCP サーバー。 | `Apache-2.0` | 1,168 | [`PASS`](mcps/mongodb-mcp-server/AUDIT.md) (2026-12-02) |
| [Neo4j Cypher MCP サーバー](mcps/mcp-neo4j-cypher) | APOC スキーマ取得と EXPLAIN 検証付き Cypher クエリ実行を提供する Neo4j Labs 公式 MCP サーバー。タイムアウトやトークン上限切り詰めに対応。 | `MIT` | 997 | [`PASS_WITH_NOTES`](mcps/mcp-neo4j-cypher/AUDIT.md) (2026-12-12) |
| [Neon MCP Server](mcps/mcp-server-neon) | Neon Postgres データベースやプロジェクト、ブランチ、SQL 実行、マイグレーションを自然言語で管理できる Neon 公式 Streamable HTTP MCP サーバー。 | `MIT` | 667 | [`PASS_WITH_NOTES`](mcps/mcp-server-neon/AUDIT.md) (2026-12-02) |
| [Auto Ontology MCP](mcps/auto-ontology-mcp) | SQL データベースの意味層構築・SQL 検証と、Obsidian 連携可能な個人ナレッジベースを提供する MCP サーバー。 | `Apache-2.0` | 572 | [`PASS`](mcps/auto-ontology-mcp/AUDIT.md) (2026-12-02) |
| [MotherDuck / DuckDB MCP サーバー](mcps/mcp-server-motherduck) | DuckDB と MotherDuck 向けの公式ローカル MCP サーバー。SQL クエリ実行、カタログ参照、S3 接続、DB 切り替えに対応します。 | `MIT` | 546 | [`PASS`](mcps/mcp-server-motherduck/AUDIT.md) (2026-12-02) |
| [PostgreSQL MCP サーバー (pg-mcp)](mcps/pg-mcp-server) | マルチ DB 接続 ID、スキーマ・データリソース、実行計画分析、PostGIS/pgvector コンテキストを備えた読み取り専用 PostgreSQL SSE MCP サーバー。 | `MIT` | 542 | [`PASS_WITH_NOTES`](mcps/pg-mcp-server/AUDIT.md) (2026-12-02) |
| [DB MCP サーバー](mcps/db-mcp-server) | MySQL、PostgreSQL、SQLite、Oracle、TimescaleDB へ構造化 SQL・スキーマ・性能ツールで接続するマルチ DB MCP サーバー。 | `MIT` | 487 | [`PASS_WITH_NOTES`](mcps/db-mcp-server/AUDIT.md) (2026-12-02) |
| [Airtable MCP サーバー](mcps/airtable-mcp-server) | Airtableのベース、テーブル、フィールド、レコード、コメントの参照・作成・更新・削除を行うMCPサーバー。 | `MIT` | 455 | [`PASS`](mcps/airtable-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP Local RAG サーバー](mcps/mcp-local-rag) | PDF、DOCX、Markdown、テキストをLanceDBとローカル埋め込みでハイブリッド検索できるローカルRAG MCPサーバー。 | `MIT` | 440 | [`PASS`](mcps/mcp-local-rag/AUDIT.md) (2026-12-02) |
| [MCP Database Server](mcps/mcp-database-server) | SQLite、SQL Server、PostgreSQL、MySQL に対応し、クエリ実行・スキーマ操作・CSV/JSON エクスポートを提供するマルチデータベース MCP サーバー。 | `MIT` | 409 | [`PASS_WITH_NOTES`](mcps/mcp-database-server/AUDIT.md) (2026-12-02) |
| [Microsoft SQL Server MCP Server](mcps/mssql-mcp-server) | デフォルトで T-SQL AST による読み取り専用検証を行い、オプションの書き込みモードやテーブルリソース参照を備えた MSSQL 用 MCP サーバー。 | `MIT` | 406 | [`PASS`](mcps/mssql-mcp-server/AUDIT.md) (2026-12-02) |
| [Apache Doris MCP サーバー](mcps/doris-mcp-server) | Apache Doris公式の読み取り専用MCPサーバー。カタログ探索、クエリ診断、クラスタ監視、ガバナンス等のツールを提供します。 | `Apache-2.0` | 361 | [`PASS`](mcps/doris-mcp-server/AUDIT.md) (2026-12-02) |
| [Elasticsearch / OpenSearch MCP Server](mcps/elasticsearch-mcp-server) | Elasticsearch（7.x–9.x）および OpenSearch のインデックス・ドキュメント検索・クラスター管理を行う Python MCP サーバー。 | `Apache-2.0` | 324 | [`PASS`](mcps/elasticsearch-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-devops-cloud-infra"></a>
#### ☁️ DevOps・クラウド基盤 (15)

_コンテナ、Kubernetes、クラウド/エッジ基盤、監視、デプロイ自動化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Cloudflare MCP サーバー](mcps/mcp-server-cloudflare) | Docs、Browser Run、Containers、DEX、CASB、Blog 向けの Cloudflare 公式リモート Streamable HTTP MCP サーバー群。 | `Apache-2.0` | 4,508 | [`PASS_WITH_NOTES`](mcps/mcp-server-cloudflare/AUDIT.md) (2026-12-02) |
| [Kubernetes MCP Server](mcps/kubernetes-mcp-server) | KubernetesおよびOpenShiftクラスター、Pod、Helmチャート、Tektonパイプライン、OpenTelemetry可観測性を管理できるGo製ネイティブMCPサーバー。 | `Apache-2.0` | 2,298 | [`PASS_WITH_NOTES`](mcps/kubernetes-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP Server Kubernetes](mcps/mcp-server-kubernetes) | kubectl と Helm によるクラスタ操作、ポッド診断、ポートフォワード、読み取り専用・非破壊モードを備えた TypeScript 製 Kubernetes 管理 MCP サーバーです。 | `MIT` | 1,617 | [`PASS_WITH_NOTES`](mcps/mcp-server-kubernetes/AUDIT.md) (2026-12-02) |
| [Terraform MCP サーバー](mcps/terraform-mcp-server) | Terraform Registry検索、IaCモジュール・プロバイダードキュメント参照、HCP Terraform/Enterpriseワークスペース自動化を提供するHashiCorp公式MCPサーバー。 | `MPL-2.0` | 1,564 | [`PASS`](mcps/terraform-mcp-server/AUDIT.md) (2026-12-02) |
| [Cloudflare MCP Server](mcps/cloudflare-mcp) | Code Modeで2,500以上のCloudflare APIエンドポイントを検索・サンドボックス実行できるCloudflare公式MCPサーバー。 | `Apache-2.0` | 1,223 | [`PASS`](mcps/cloudflare-mcp/AUDIT.md) (2026-12-02) |
| [StackQL MCP サーバー](mcps/stackql-mcp) | SQL を用いて 40 以上のクラウドおよび SaaS リソースを照会・プロビジョニングできる公式 StackQL MCP サーバー。 | `MIT` | 1,145 | [`PASS_WITH_NOTES`](mcps/stackql-mcp/AUDIT.md) (2026-12-02) |
| [SSH MCP サーバー](mcps/ssh-mcp-server) | コマンドホワイトリスト・SFTP 転送・バックグラウンドジョブ管理を備えた SSH リモート操作用 MCP サーバー。 | `ISC` | 1,104 | [`PASS_WITH_NOTES`](mcps/ssh-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP-NixOS](mcps/mcp-nixos) | NixOS パッケージ、オプション、Home Manager、nix-darwin、FlakeHub、NixHub バージョン履歴を照会する FastMCP サーバー。 | `MIT` | 893 | [`PASS_WITH_NOTES`](mcps/mcp-nixos/AUDIT.md) (2026-12-02) |
| [Docker MCP サーバー](mcps/mcp-server-docker) | Docker SDK を用いてコンテナ・イメージ・ネットワーク・ボリュームを管理する Python 製 MCP サーバー。ログや統計リソースおよび Compose 支援プロンプトを備えます。 | `GPL-family` | 762 | [`PASS_WITH_NOTES`](mcps/mcp-server-docker/AUDIT.md) (2026-12-02) |
| [ProxmoxMCP-Plus](mcps/proxmoxmcp-plus) | Proxmox VE の VM・LXC・スナップショット・バックアップ・ストレージ操作やガード付きコンテナコマンド実行を行う MCP / OpenAPI サーバー。 | `MIT` | 682 | [`PASS_WITH_NOTES`](mcps/proxmoxmcp-plus/AUDIT.md) (2026-12-02) |
| [Secure MCP Tunnel Client & Tunnel MCP](mcps/tunnel-client-mcp) | ローカルや非公開ネットワーク上の MCP サーバーを OpenAI Secure MCP Tunnel 経由で接続・管理するための公式クライアントおよび Tunnel MCP サーバー。 | `Apache-2.0` | 670 | [`PASS_WITH_NOTES`](mcps/tunnel-client-mcp/AUDIT.md) (2026-12-02) |
| [Coolify MCP Server](mcps/coolify-mcp) | セルフホスト PaaS の Coolify を AI から操作・診断・デプロイできる 46 ツール搭載の MCP サーバー。 | `MIT` | 632 | [`PASS`](mcps/coolify-mcp/AUDIT.md) (2026-12-02) |
| [Argo CD MCP Server](mcps/mcp-for-argocd) | Argo CD のアプリケーション・クラスター・リソース同期とログ取得を AI から行う公式 MCP サーバー。 | `Apache-2.0` | 612 | [`PASS`](mcps/mcp-for-argocd/AUDIT.md) (2026-12-02) |
| [MCP Server Gateway](mcps/mcp-server-gateway) | OAuth 認証、Redis セッション、PII ガード、Artifactory/GitHub/Drive バックエンドを備えた Docker 対応 MCP ゲートウェイ。 | `Apache-2.0` | 584 | [`PASS`](mcps/mcp-server-gateway/AUDIT.md) (2026-12-02) |
| [MCP SSH マネージャー](mcps/mcp-ssh-manager) | 承認ゲート・暗号化ボルト・監査ログ付きでSSH経由のコマンド実行やファイル転送を行えるMCPサーバー。 | `MIT` | 559 | [`PASS_WITH_NOTES`](mcps/mcp-ssh-manager/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-git-project-management"></a>
#### 🌿 Git・プロジェクト管理 (9)

_GitHub/GitLab操作、Issue・タスク管理、リリース進行管理。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Git MCP サーバー](mcps/git-mcp) | Git リポジトリのステータス、差分、履歴、ブランチ、リモートの参照およびステージング、コミット、チェックアウト、マージを行う公式 MCP サーバー。 | `MIT` | 92,428 | [`PASS`](mcps/git-mcp/AUDIT.md) (2026-12-02) |
| [GitHub MCP Server](mcps/github-mcp-server) | リポジトリ閲覧、コード検索、Issue・PR 自動化、GitHub Actions ワークフロー分析、セキュリティアラート確認を提供する GitHub 公式 MCP サーバー。 | `MIT` | 34,944 | [`PASS`](mcps/github-mcp-server/AUDIT.md) (2026-12-04) |
| [MCP Atlassian（Jira・Confluence）](mcps/mcp-atlassian) | Atlassian Cloud および Server/Data Center に対応したセルフホスト Python MCP サーバー。JQL/CQL 検索、課題更新、Confluence ページ管理など 98 個のツールを提供します。 | `MIT` | 6,200 | [`PASS_WITH_NOTES`](mcps/mcp-atlassian/AUDIT.md) (2026-12-11) |
| [GitLab MCP Server (@zereight/mcp-gitlab)](mcps/gitlab-mcp) | プロジェクト、MR、Issue、パイプライン、Wiki 等に対応する 291 ツール搭載の GitLab REST/GraphQL MCP サーバー。 | `MIT` | 2,133 | [`PASS_WITH_NOTES`](mcps/gitlab-mcp/AUDIT.md) (2026-12-02) |
| [Atlassian MCP Server](mcps/atlassian-mcp-server) | Jira、Confluence、JSM、Bitbucket、Compass、Loom に OAuth 2.1 または API トークンで接続する公式リモート MCP サーバー。 | `Apache-2.0` | 1,204 | [`PASS_WITH_NOTES`](mcps/atlassian-mcp-server/AUDIT.md) (2026-12-02) |
| [Trello MCP サーバー](mcps/mcp-server-trello) | レート制限・ワークスペース制限・チェックリストやカスタムフィールド管理を備えたTrello操作用MCPサーバー。 | `MIT` | 447 | [`PASS_WITH_NOTES`](mcps/mcp-server-trello/AUDIT.md) (2026-12-02) |
| [Azure DevOps MCP Server](mcps/mcp-server-azure-devops) | 作業項目、リポジトリ、PR、パイプライン、Wiki、テスト計画など 77 のツールと Spotlighting 防御機能を備えた Azure DevOps 用 MCP サーバー。 | `MIT` | 406 | [`PASS_WITH_NOTES`](mcps/mcp-server-azure-devops/AUDIT.md) (2026-12-02) |
| [Plane MCP Server](mcps/plane-mcp-server) | Plane のプロジェクト、作業項目、サイクル、モジュール、リリース等を管理する公式 MCP サーバー。 | `MIT` | 379 | [`PASS`](mcps/plane-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP Git Ingest](mcps/mcp-git-ingest) | Git リポジトリをクローンしてディレクトリ構造や主要ファイルを取得する MCP サーバー（シンボリックリンク脱出対策およびホスト許可リスト対応）。 | `MIT` | 315 | [`PASS_WITH_NOTES`](mcps/mcp-git-ingest/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-ai-ml-model-ops"></a>
#### 🤖 AI/ML・モデル運用 (1)

_モデルハブ、データセット管理、ファインチューニング、評価・推論API。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Hugging Face MCP Server](mcps/hf-mcp-server) | Hugging Face Hub のモデル・データセット・Spaces・論文・Jobs に接続する公式 MCP サーバー。 | `MIT` | 326 | [`PASS`](mcps/hf-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-security-compliance-audit"></a>
#### 🛡️ セキュリティ・コンプライアンス監査 (4)

_静的解析、サプライチェーン監査、シークレット検出、脆弱性トリアージ。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [BLA (Blind LLM Agents) MCP](mcps/bla-mcp) | AI によるリバースエンジニアリング対策として JS・WASM・Python・SQLite・ASAR・ネイティブビルドの監査と難読化保護を行う CLI／MCP サーバー。 | `MIT` | 7,460 | [`PASS_WITH_NOTES`](mcps/bla-mcp/AUDIT.md) (2026-12-02) |
| [jshookmcp (JS リバースエンジニアリング MCP)](mcps/jshookmcp) | ブラウザフック、CDP デバッグ、AST 難読化解除、WASM 解析などを統合した検索優先型の JS リバースエンジニアリング MCP サーバー。 | `GPL-family` | 2,140 | [`PASS_WITH_NOTES`](mcps/jshookmcp/AUDIT.md) (2026-12-02) |
| [CVE MCP Server](mcps/cve-mcp-server) | NVD・EPSS・CISA KEV・ATT&CK・Shodan・VirusTotalなど24のAPIを統合し、CVEトリアージやリスク評価を行うMCPサーバー。 | `Apache-2.0` | 1,798 | [`PASS`](mcps/cve-mcp-server/AUDIT.md) (2026-12-02) |
| [SonarQube MCP Server](mcps/sonarqube-mcp-server) | SonarQube Server / Cloud と連携し、AI エージェントから静的コード解析、セキュリティ脆弱性検出、コードスニペット検査を実行できる公式 MCP サーバー。 | `PROPRIETARY` | 697 | [`PASS_WITH_NOTES`](mcps/sonarqube-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-finance-research-quant"></a>
#### 📈 金融リサーチ・市場分析 (11)

_財務諸表分析、バリュエーション、市場データ取得、投資リサーチ。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [TradingMCP 市場分析サーバー](mcps/tradingmcp) | 13種類の市場データ、オプション、スマートマネー分析、ウォークフォワードバックテスト、Marketauxニュースセンチメントを提供するPython MCPサーバー。 | `MIT` | 5,361 | [`PASS_WITH_NOTES`](mcps/tradingmcp/AUDIT.md) (2026-12-02) |
| [Financial Datasets MCP Server](mcps/mcp-server) | Financial Datasets APIを通じて企業の財務諸表、株価・暗号資産価格、SEC提出書類、市場ニュースを取得できるMCPサーバー。 | `MIT` | 2,332 | [`PASS`](mcps/mcp-server/AUDIT.md) (2026-12-02) |
| [AKTools MCP](mcps/aktools-mcp) | AI アシスタントから AKShare の金融データ API を検索・仕様確認・取得・CSV 保存できる MCP サーバー。 | `MIT` | 1,588 | [`PASS`](mcps/aktools-mcp/AUDIT.md) (2026-12-02) |
| [AI-Trader MCP サーバー](mcps/ai-trader-mcp) | Backtrader ベースのアルゴリズム取引バックテストおよび市場データ取得用 MCP サーバー（20以上の戦略を内蔵）。 | `GPL-family` | 1,146 | [`PASS_WITH_NOTES`](mcps/ai-trader-mcp/AUDIT.md) (2026-12-02) |
| [Alpaca 公式 MCP サーバー](mcps/alpaca-mcp-server) | FastMCP と OpenAPI で構築された Alpaca 公式の株式・ETF・暗号資産・オプション取引および市場データ MCP サーバー。 | `MIT` | 1,140 | [`PASS`](mcps/alpaca-mcp-server/AUDIT.md) (2026-12-02) |
| [FinanceMCP](mcps/financemcp) | Tushare・Binance・Twingly・Qveris を統合し、株式、ファンド、マクロ経済指標、金融ニュースを提供するマルチマーケット金融データ MCP サーバー。 | `MIT` | 876 | [`PASS_WITH_NOTES`](mcps/financemcp/AUDIT.md) (2026-12-02) |
| [MetaTrader 5 MCP サーバー](mcps/metatrader-mcp-server) | AI アシスタントが MetaTrader 5 で市場データの取得、口座残高の確認、注文の発注・決済・管理を行える MCP サーバー。 | `MIT` | 862 | [`PASS_WITH_NOTES`](mcps/metatrader-mcp-server/AUDIT.md) (2026-12-02) |
| [MaverickMCP](mcps/maverick-mcp) | Yahoo Financeの株価データ取得、テクニカル分析、ポートフォリオ管理、バックテスト機能を提供するローカルMCPサーバー。 | `MIT` | 737 | [`PASS_WITH_NOTES`](mcps/maverick-mcp/AUDIT.md) (2026-12-02) |
| [SEC EDGAR MCP](mcps/sec-edgar-mcp) | SEC EDGAR の企業開示書類、XBRL 財務諸表、インサイダー取引を取得・解析する MCP サーバー。 | `GPL-family` | 390 | [`PASS`](mcps/sec-edgar-mcp/AUDIT.md) (2026-12-02) |
| [Kite MCP サーバー](mcps/kite-mcp-server) | インド市場の相場データ、保有資産・証拠金照会、注文および GTT 取引管理を行う Zerodha Kite Connect 公式 MCP サーバー。 | `MIT` | 338 | [`PASS_WITH_NOTES`](mcps/kite-mcp-server/AUDIT.md) (2026-12-02) |
| [Qanat MCP](mcps/qanat-mcp) | SEC EDGAR の企業開示書類から時点ベース（Point-in-Time）の財務指標を算出し、DuckDB/Parquet で銘柄スクリーニングを行う MCP サーバー。 | `MIT` | 336 | [`PASS_WITH_NOTES`](mcps/qanat-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-agent-workflow-orchestration"></a>
#### 🔁 エージェントワークフロー・オーケストレーション (9)

_スキルルーティング規約、マルチハーネスツールマッピング、エージェント実行オーケストレーション。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [PAL MCP サーバー](mcps/pal-mcp-server) | コーディングエージェントを Gemini、OpenAI、Grok、OpenRouter、Ollama や外部 AI CLI と連携させるマルチモデルオーケストレーション MCP サーバー。 | `Apache-2.0` | 11,869 | [`PASS_WITH_NOTES`](mcps/pal-mcp-server/AUDIT.md) (2026-12-02) |
| [MCPHub](mcps/mcphub) | 意味ベース Smart Routing、ユーザー別暗号化資格情報、OAuth 2.0、ログ管理、Web ダッシュボードを備えたセルフホスト型 MCP ゲートウェイ。 | `Apache-2.0` | 2,790 | [`PASS_WITH_NOTES`](mcps/mcphub/AUDIT.md) (2026-12-02) |
| [Gemini MCP Tool](mcps/gemini-mcp-tool) | AIアシスタントからGoogle Gemini CLIやAntigravity CLIへ大規模コードベース解析、ファイル調査、ブレインストーミングを委譲できるMCPサーバー。 | `MIT` | 2,316 | [`PASS_WITH_NOTES`](mcps/gemini-mcp-tool/AUDIT.md) (2026-12-02) |
| [n8n MCP サーバー](mcps/n8n-mcp-server) | n8n API を通じてワークフローの検索・作成・更新・有効化・実行管理・Webhook 実行を行える TypeScript 製 stdio MCP サーバーです。 | `MIT` | 1,629 | [`PASS`](mcps/n8n-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP プロキシサーバー（tbxark/mcp-proxy）](mcps/tbxark-mcp-proxy) | 複数の stdio・SSE・Streamable HTTP MCP サーバーを単一の HTTP エンドポイントに統合する Go 製 MCP プロキシ。Bearer 認証、OAuth 2.1 永続化、ツールフィルタに対応。 | `MIT` | 749 | [`PASS`](mcps/tbxark-mcp-proxy/AUDIT.md) (2026-12-02) |
| [Codex MCP Server](mcps/codex-mcp-server) | Claude などの MCP クライアントから OpenAI Codex CLI のコーディング支援・レビュー・検索を呼び出す stdio MCP サーバー。 | `NOASSERTION` | 650 | [`PASS_WITH_NOTES`](mcps/codex-mcp-server/AUDIT.md) (2026-12-02) |
| [Claw Orchestrator MCP Server](mcps/claw-orchestrator-mcp) | Claude Code・Codex・OpenCode・ACP エージェントを統合実行・検証するマルチエンジン MCP サーバー。 | `MIT` | 631 | [`PASS_WITH_NOTES`](mcps/claw-orchestrator-mcp/AUDIT.md) (2026-12-02) |
| [MCP Sequential Thinking Tools](mcps/mcp-sequentialthinking-tools) | セッション別の思考履歴、分岐・修正追跡、ツール計画の検証を提供する軽量な逐次思考 MCP サーバー。 | `MIT` | 587 | [`PASS`](mcps/mcp-sequentialthinking-tools/AUDIT.md) (2026-12-02) |
| [MCP Hub サーバー](mcps/mcp-hub) | 複数の stdio・リモート MCP サーバーを一元管理し、統合 `/mcp` エンドポイントでツール・リソース・プロンプトをルーティングする MCP ハブ。 | `MIT` | 528 | [`PASS_WITH_NOTES`](mcps/mcp-hub/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-education-learning-guides"></a>
#### 🎓 教育・学習ガイド (2)

_製品オンボーディング、チュートリアル案内、コース推薦および学習リソース探索。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Anki MCP Server](mcps/anki-mcp-server) | AnkiConnect 経由で Anki のデッキ、カード復習、ノート作成、メディア管理を行う 53 種類のツールを備えた MCP サーバー。 | `MIT` | 587 | [`PASS`](mcps/anki-mcp-server/AUDIT.md) (2026-12-02) |
| [Erick Wendel Contributions MCP Server](mcps/erickwendel-contributions-mcp) | Erick Wendel 氏の公開 GraphQL API を照会し、技術講演・ブログ記事・動画・活動サマリーを取得する MCP サーバー。 | `MIT` | 404 | [`PASS_WITH_NOTES`](mcps/erickwendel-contributions-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-critical-thinking-verification"></a>
#### 🧐 批判的思考・事実確認 (1)

_事実確認プロンプト、前提条件の検証、推論チェックおよびAI出力の吟味。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Vibe Check MCP サーバー](mcps/vibe-check-mcp-server) | AIエージェントの過剰設計や推論の固定化を防ぐ、メタ認知的フィードバックと自己省察を提供するMCPサーバー。 | `MIT` | 507 | [`PASS_WITH_NOTES`](mcps/vibe-check-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-mcp-server-development"></a>
#### 🔌 MCP サーバー開発 (7)

_Model Context Protocol (MCP) サーバーの設計、SDK 実装、スキーマ検証、評価ハーネス構築に関するスキル。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Everything MCP サーバー](mcps/everything-mcp) | ツール、リソース、プロンプト、サンプリング、タスク等を網羅的にテストする公式 MCP リファレンスサーバー（stdio / Streamable HTTP 対応）。 | `MIT` | 92,428 | [`PASS_WITH_NOTES`](mcps/everything-mcp/AUDIT.md) (2026-12-02) |
| [mcp-proxy](mcps/mcp-proxy) | stdio と SSE / Streamable HTTP トランスポート間を相互変換し、Bearer 認証や OAuth2 に対応する Python 製 MCP ブリッジ。 | `MIT` | 2,850 | [`PASS`](mcps/mcp-proxy/AUDIT.md) (2026-12-02) |
| [Unla MCP Gateway](mcps/unla-mcp) | 設定ファイルだけで既存のREST APIやMCPサーバーをSSEおよびStreamable HTTP対応のMCPエンドポイントへ変換する軽量Go製MCPゲートウェイ。 | `MIT` | 2,270 | [`PASS_WITH_NOTES`](mcps/unla-mcp/AUDIT.md) (2026-12-02) |
| [MCP Tools (mcptools)](mcps/mcptools) | MCP サーバーの調査・テスト・スキャフォールドに加え、stdio 型の mock・proxy・guard サーバーとしても動作する Go 製 CLI ツールキットです。 | `MIT` | 1,634 | [`PASS_WITH_NOTES`](mcps/mcptools/AUDIT.md) (2026-12-02) |
| [MCP Server Bash SDK](mcps/mcp-server-bash-sdk) | Node.jsやPythonランタイム不要で、Bashとjqのみで構築されたMCP（2026-07-28仕様）サーバーSDKおよび実行可能サーバー。 | `MIT` | 517 | [`PASS_WITH_NOTES`](mcps/mcp-server-bash-sdk/AUDIT.md) (2026-12-02) |
| [Django MCP Server](mcps/django-mcp-server) | Django モデルや DRF API を WSGI/ASGI および stdio 経由の MCP ツールとして公開する拡張機能。 | `MIT` | 392 | [`PASS_WITH_NOTES`](mcps/django-mcp-server/AUDIT.md) (2026-12-02) |
| [Paws-on-MCP](mcps/paws-on-mcp) | MCP 2025-03-26 仕様（ツール・リソース・プロンプト・Roots・Sampling）と HackerNews/GitHub 連携を実装した参照用 MCP サーバー。 | `NOASSERTION` | 327 | [`PASS_WITH_NOTES`](mcps/paws-on-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-mobile-app-development"></a>
#### 📱 モバイルアプリ開発 (7)

_iOS、Android、React Native、Expo などのモバイルアプリ開発とパフォーマンス最適化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Mobile MCP](mcps/mobile-mcp) | アクセシビリティツリーやスクリーンショットを通じてiOS・Android実機やシミュレータ／エミュレータを自動操作するクロスプラットフォームMCPサーバー。 | `Apache-2.0` | 11,053 | [`PASS_WITH_NOTES`](mcps/mobile-mcp/AUDIT.md) (2026-12-02) |
| [MobileBuildMCP](mcps/mobilebuildmcp) | iOSおよびmacOSのXcodeプロジェクトビルド、シミュレータ操作、アプリユーティリティを提供するSentry公式のMCPサーバー＆CLI。 | `MIT` | 6,619 | [`PASS_WITH_NOTES`](mcps/mobilebuildmcp/AUDIT.md) (2026-12-02) |
| [Apple Docs MCP](mcps/apple-docs-mcp) | Apple Developer公式ドキュメント、Swift/Objective-C API、WWDCビデオを検索・取得できるMCPサーバー。 | `MIT` | 1,391 | [`PASS`](mcps/apple-docs-mcp/AUDIT.md) (2026-12-02) |
| [Android MCP](mcps/android-mcp) | ADB経由でUIツリーの取得、スクリーンショット撮影、Android端末・エミュレータの操作自動化を行うFastMCPサーバー。 | `MIT` | 941 | [`PASS`](mcps/android-mcp/AUDIT.md) (2026-12-02) |
| [Phone Harness MCP](mcps/phone-harness-mcp) | クラウド上の実機 iPhone や Android エミュレータをスクリーンショット・タップ・入力・アプリ起動で操作できる MCP サーバー。 | `MIT` | 854 | [`PASS`](mcps/phone-harness-mcp/AUDIT.md) (2026-12-02) |
| [Android Pilot MCP](mcps/android-mcp-server) | adb経由でAndroid端末のUIツリー解析・タップ・スワイプ・入力・スクリーンショット・シェル操作を行うMCPサーバー。 | `Apache-2.0` | 817 | [`PASS_WITH_NOTES`](mcps/android-mcp-server/AUDIT.md) (2026-12-02) |
| [Xcode MCP Server](mcps/xcode-mcp-server) | macOS 上で Xcode プロジェクト管理、ビルド、テスト、iOS シミュレータ、SPM/CocoaPods 操作を行う MCP サーバー。 | `MIT` | 385 | [`PASS_WITH_NOTES`](mcps/xcode-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-academic-research-papers"></a>
#### 📑 学術研究・論文 (4)

_学術論文の検索、arXiv・PDF・Markdown 閲覧、書誌メタデータ取得、研究文献ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [arXiv MCP Server](mcps/arxiv-mcp-server) | arXiv 論文検索、本文ダウンロード、LaTeX セクション単位の閲覧、BibTeX エクスポートを行うローカル MCP サーバー。 | `Apache-2.0` | 3,317 | [`PASS`](mcps/arxiv-mcp-server/AUDIT.md) (2026-12-02) |
| [Zotero MCP](mcps/zotero-mcp) | Streamable HTTP MCP サーバーを内蔵した Zotero 7+ プラグイン。文献検索、PDF 全文抽出、注釈分析、引用生成を提供。 | `MIT` | 1,302 | [`PASS_WITH_NOTES`](mcps/zotero-mcp/AUDIT.md) (2026-12-02) |
| [Anna's Archive MCP サーバー](mcps/annas-mcp) | Anna's Archive から書籍や学術論文をキーワード・DOI で検索し、文書を取得する Go 製 MCP サーバーおよび CLI ツール。 | `NOASSERTION` | 1,153 | [`PASS_WITH_NOTES`](mcps/annas-mcp/AUDIT.md) (2026-12-02) |
| [Google Scholar MCP サーバー](mcps/google-scholar-mcp-server) | Google Scholar の論文検索、詳細フィルタ検索、著者プロフィール取得を行う MCP サーバー。 | `NOASSERTION` | 436 | [`PASS_WITH_NOTES`](mcps/google-scholar-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-monitoring-observability"></a>
#### 📡 監視・オブザーバビリティ (2)

_アプリケーション性能監視（APM）、テレメトリ計測、メトリクス照会、エラー追跡、分散トレーシング。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Nightingale (n9e) MCP サーバー](mcps/nightingale) | Nightingale（n9e）組み込みの Streamable HTTP MCP サーバー。呼び出し元の RBAC 権限に基づきアラートルール、発報履歴、サイレンス、メトリクス・ログ照会、ダッシュボード操作を提供。 | `Apache-2.0` | 13,546 | [`PASS_WITH_NOTES`](mcps/nightingale/AUDIT.md) (2026-12-06) |
| [Grafana 公式 MCP サーバー](mcps/grafana-mcp) | Prometheus・Loki・Tempo・Pyroscope のクエリ実行、ダッシュボード検索・編集、アラートおよびインシデント管理を行う Grafana 公式 MCP サーバー。 | `Apache-2.0` | 3,727 | [`PASS_WITH_NOTES`](mcps/grafana-mcp/AUDIT.md) (2026-12-03) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-payment-ecommerce"></a>
#### 💳 決済・EC・課金基盤 (1)

_決済処理、請求・課金、チェックアウト、マーケットプレイス送金、KYC 本人確認、EC 収益ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [NorthCinder MCP ショッピングエージェント](mcps/northcinder-mcp) | 複数ストアの製品根拠を比較し、中立的なランキングと購入前の署名付き承認確認を強制するローカル優先 MCP サーバー。 | `MIT` | 1,149 | [`PASS`](mcps/northcinder-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-seo-search-marketing"></a>
#### 🧭 SEO・AI検索・ASO最適化 (2)

_テクニカルSEO監査、キーワード調査、順位トラッキング、Search Console分析、AI検索対策（AEO/GEO）、ASO最適化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Google Search Console MCP Server](mcps/mcp-gsc) | Google Search ConsoleとAIアシスタントを連携し、検索アナリティクス分析、URL検査、サイトマップ管理を行うMCPサーバー。 | `MIT` | 2,320 | [`PASS`](mcps/mcp-gsc/AUDIT.md) (2026-12-02) |
| [SEOMonster MCP サーバー](mcps/seo-monster-mcp) | Google Search Console、GA4、PageSpeed、Cloudflare、IndexNow などを統合し、70 種類のツールを提供するローカル SEO 分析 MCP サーバー。 | `MIT` | 480 | [`PASS`](mcps/seo-monster-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-marketing-analytics"></a>
#### 📈 マーケティング・プロダクト分析 (1)

_イベント計測設計、GA4/GTM/PostHog 実装、UTM 管理、マーケティングアトリビューション分析。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Google Analytics 公式 MCP サーバー](mcps/google-analytics-mcp) | Google Analytics 4 のアカウント概要、プロパティ設定、標準・リアルタイム・ファネル・コンバージョンレポートの取得およびオプトイン書き込み管理を行う公式 MCP サーバーです。 | `Apache-2.0` | 3,950 | [`PASS`](mcps/google-analytics-mcp/AUDIT.md) (2026-12-10) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-marketing-growth"></a>
#### 🚀 マーケティング・グロース (1)

_ブランド設計、ポジショニング、B2Bアウトバウンド、コミュニティ主導の成長、競合分析、コピーライティング、顧客獲得ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Reverse Engineer Marketing MCP](mcps/reverse-engineer-marketing-mcp) | 1つのリンクから競合の広告ライブラリ、SNS、SEO、ファネルの公開証拠を収集し、根拠付きの成長プレイブックを作成する MCP サーバー。 | `MIT` | 1,316 | [`PASS_WITH_NOTES`](mcps/reverse-engineer-marketing-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-personal-productivity"></a>
#### ✅ 個人の生産性・集中支援 (1)

_認知アクセシビリティ、ADHD向け出力フォーマット、集中支援、個人のタスク実行ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Todoist MCP サーバー](mcps/todoist-mcp-server) | Todoist REST API を通じて自然言語でタスクの作成・検索・更新・完了・削除を行える MCP サーバーです。 | `MIT` | 392 | [`PASS`](mcps/todoist-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-backend-api-development"></a>
#### ⚙️ バックエンド・API開発 (2)

_バックエンドサービス構築、REST/GraphQL API 設計、ルーティング、バリデーション、サーバーサイドフレームワークのパターン。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [OpenAPI MCP サーバー](mcps/openapi-mcp-server) | Cloudflare Workers 上で動作する Streamable HTTP 対応 MCP サーバー。openapisearch.com 経由で OpenAPI 仕様を検索・要約します。 | `MIT` | 906 | [`PASS_WITH_NOTES`](mcps/openapi-mcp-server/AUDIT.md) (2026-12-02) |
| [Rails MCP Server](mcps/rails-mcp-server) | Ruby on Rails プロジェクトのルート、モデル、DB スキーマ、コントローラー、公式ガイドを解析する Ruby gem 製 MCP サーバー。 | `MIT` | 574 | [`PASS`](mcps/rails-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-os-system-utilities"></a>
#### 🖥️ OS・システムユーティリティ (2)

_ローカルOS診断、ディスク容量分析、キャッシュ整理、デスクトップ保守ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [CrossPaste MCP Server](mcps/crosspaste-desktop-mcp) | CrossPaste デスクトップクリップボード管理アプリ内蔵のローカル MCP サーバー。HTTP/SSE 経由で履歴検索、タグ一覧、統計取得、項目追加を提供。 | `GPL-family` | 2,757 | [`PASS_WITH_NOTES`](mcps/crosspaste-desktop-mcp/AUDIT.md) (2026-12-02) |
| [Linux MCP Server](mcps/linux-mcp-server) | RHEL Lightspeed による読み取り専用の Linux システム管理・SSH 診断・トラブルシューティング用 MCP サーバー。 | `Apache-2.0` | 330 | [`PASS_WITH_NOTES`](mcps/linux-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-social-media-marketing"></a>
#### 📢 ソーシャルメディア・コンテンツ配信 (4)

_SNSアカウント管理、動画・記事投稿、予約配信、クリエイター向けコンテンツ配信ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Wenyan（文顔）MCP サーバー](mcps/wenyan-mcp) | Markdown 記事を組み込み・カスタムテーマで整形し、WeChat 公式アカウントの下書きに自動公開する MCP サーバー。 | `Apache-2.0` | 1,366 | [`PASS`](mcps/wenyan-mcp/AUDIT.md) (2026-12-02) |
| [Reddit MCP Buddy](mcps/reddit-mcp-buddy) | 承認済みの Reddit API 認証情報を用いて、サブレディット閲覧、投稿検索、ユーザー分析、オプトイン投稿を行えるクリーンな Reddit MCP サーバー。 | `MIT` | 920 | [`PASS_WITH_NOTES`](mcps/reddit-mcp-buddy/AUDIT.md) (2026-12-02) |
| [YouTube MCP Server](mcps/youtube-mcp-server) | YouTube Data API v3 を使って動画検索、字幕取得、チャンネル・クリエイター分析を行う MCP サーバー。 | `MIT` | 615 | [`PASS`](mcps/youtube-mcp-server/AUDIT.md) (2026-12-02) |
| [Reddit MCP サーバー](mcps/reddit-mcp-server) | RSS・Arctic Shift によるキーレス閲覧と、OAuth 認証による投稿・検索・レート制限付き書き込み・ボット明示機能を備えた Reddit MCP サーバー。 | `MIT` | 352 | [`PASS_WITH_NOTES`](mcps/reddit-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-systems-programming"></a>
#### ⚡ システムプログラミング (1)

_低レイヤーシステムプログラミング、モダン C/C++ やネイティブコード、メモリ管理、SIMD、並行処理、ビルドツールを扱います。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [CPU パフォーマンスエンジニアリング MCP](mcps/cpu-performance-engineering-mcp) | CPU パフォーマンス工学の一次資料、ベンチマーク、perf・コンパイラ解析結果を参照・検索できるローカル MCP サーバー。 | `MIT` | 1,168 | [`PASS`](mcps/cpu-performance-engineering-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-penetration-testing"></a>
#### ⚔️ ペネトレーションテスト・レッドチーム (3)

_認可されたペネトレーションテスト、レッドチーム手法、攻撃セキュリティツールガイド、敵対者シミュレーションを扱います。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [HexStrike AI MCP](mcps/hexstrike-ai-mcp) | 150以上のローカルペネトレーションテスト、偵察、Web、クラウド、CTF セキュリティツールに AI エージェントを接続する FastMCP サーバー。 | `MIT` | 14,084 | [`PASS_WITH_NOTES`](mcps/hexstrike-ai-mcp/AUDIT.md) (2026-12-02) |
| [MCP Kali Server](mcps/mcp-kali-server) | 認可されたペネトレーションテストや CTF のため、AI エージェントを Kali Linux の Flask API サーバーへ接続する FastMCP ブリッジ。 | `MIT` | 889 | [`PASS_WITH_NOTES`](mcps/mcp-kali-server/AUDIT.md) (2026-12-02) |
| [BurpMCP-Ultra](mcps/burpmcp-ultra) | プロキシ・スキャナー・ファザー・JWT/IDOR・Collaborator 等149ツールを備える Burp Suite Pro 向け Kotlin 製 MCP 拡張機能。 | `MIT` | 322 | [`PASS_WITH_NOTES`](mcps/burpmcp-ultra/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-digital-marketing-ads"></a>
#### 📣 デジタルマーケティング・運用型広告 (3)

_Google・Meta などの運用型広告を対象としたアカウント構成診断、広告文バリエーション生成、アセット監査、A/Bテスト設計・統計分析。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Meta Ads MCP サーバー](mcps/meta-ads-mcp) | Meta Ads（Facebook・Instagram）のキャンペーン管理、クリエイティブ検証、ターゲティング、インサイト分析を行う MCP サーバー。 | `Apache-2.0` | 1,395 | [`PASS_WITH_NOTES`](mcps/meta-ads-mcp/AUDIT.md) (2026-12-02) |
| [Google Ads MCP Server](mcps/mcp-google-ads) | Google Ads APIと連携し、キャンペーン実績・キーワード・広告クリエイティブ分析やGAQLクエリ実行を行えるMCPサーバー。 | `MIT` | 727 | [`PASS_WITH_NOTES`](mcps/mcp-google-ads/AUDIT.md) (2026-12-02) |
| [Facebook Ad Library MCP](mcps/facebook-ads-library-mcp) | APIトークン不要でCrawl4AIとヘッドレスChromiumを使い、公開Facebook広告ライブラリをスクレイピングして広告クリエイティブや配信データを取得するMCPサーバー。 | `MIT` | 311 | [`PASS_WITH_NOTES`](mcps/facebook-ads-library-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-startup-business-validation"></a>
#### 💡 スタートアップ戦略・事業検証 (1)

_事業アイデア検証、市場ギャップ分析、顧客需要検証、ポジショニング、価格戦略、GTMローンチ計画。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Idea Reality MCP](mcps/idea-reality-mcp) | GitHub・HN・npm・PyPI・Stack Overflowを横断検索し、実装前に既存競合や市場動向を0〜100スコアで検証するMCPサーバー。 | `MIT` | 834 | [`PASS_WITH_NOTES`](mcps/idea-reality-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-local-filesystem-ops"></a>
#### 📁 ローカルファイルシステム操作 (3)

_サンドボックス化されたローカルファイルの読み書き、編集、ディレクトリ走査、パス制限付きファイル管理ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Filesystem MCP サーバー](mcps/filesystem-mcp) | 許可されたディレクトリや読み取り専用ディレクトリに制限して、ローカルファイルとディレクトリの読み取り・書き込み・編集・検索を行う公式 MCP サーバー。 | `MIT` | 92,428 | [`PASS_WITH_NOTES`](mcps/filesystem-mcp/AUDIT.md) (2026-12-02) |
| [Coding Tools MCP](mcps/coding-tools-mcp) | 単一ワークスペースに制限されたファイル操作、アトミックパッチ、Git参照、権限モード付きコマンド実行を提供するMCPサーバー。 | `Apache-2.0` | 1,230 | [`PASS_WITH_NOTES`](mcps/coding-tools-mcp/AUDIT.md) (2026-12-02) |
| [MCP Filesystem Server (Go)](mcps/mcp-filesystem-server) | 指定ディレクトリ配下のみに厳格制限されたファイル読み書き・検索・ディレクトリ操作を提供するGo製MCPサーバー。 | `MIT` | 699 | [`PASS`](mcps/mcp-filesystem-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-agent-memory-context"></a>
#### 🧠 エージェント記憶・ナレッジグラフ (9)

_永続的な AI アシスタントメモリ、ナレッジグラフ、エンティティ関係ストア、セッション横断のコンテキスト保持ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Memory MCP サーバー](mcps/memory-mcp) | エンティティ、リレーション、オブザベーションからなるローカル JSONL ナレッジグラフで永続的なアシスタント記憶を提供する公式 MCP サーバー。 | `MIT` | 92,428 | [`PASS_WITH_NOTES`](mcps/memory-mcp/AUDIT.md) (2026-12-02) |
| [Engram MCP Server](mcps/engram-mcp) | SQLite + FTS5 全文検索を備えた単一 Go バイナリの永続メモリ MCP サーバー。セッション要約やトピックキー管理、任意の Git 同期を提供します。 | `MIT` | 8,512 | [`PASS_WITH_NOTES`](mcps/engram-mcp/AUDIT.md) (2026-12-11) |
| [MCP Sequential Thinking](mcps/mcp-sequential-thinking) | SQLiteストレージを用いて永続的なセッション、意思決定、根拠、再開可能なタスクを記録するローカルMCP作業メモサーバー。 | `MIT` | 961 | [`PASS`](mcps/mcp-sequential-thinking/AUDIT.md) (2026-12-02) |
| [Memory Bank MCP サーバー](mcps/memory-bank-mcp) | パストラバーサル防止と構造化ファイル操作を備えた、リモート・マルチプロジェクト対応の Memory Bank MCP サーバー。 | `MIT` | 926 | [`PASS`](mcps/memory-bank-mcp/AUDIT.md) (2026-12-02) |
| [projectmem MCP](mcps/projectmem-mcp) | コーディングエージェント向けに課題・修正試行・決定事項をローカル記録し、過去の失敗の繰り返しを事前に警告する MCP サーバー。 | `MIT` | 886 | [`PASS`](mcps/projectmem-mcp/AUDIT.md) (2026-12-02) |
| [OKF Agent Memory MCP](mcps/okf-agent-memory-mcp) | Open Knowledge Format (OKF) 永続メモリとサブミリ秒の BM25 検索を実装した Git ネイティブな Go 製 MCP サーバー。 | `MIT` | 880 | [`PASS`](mcps/okf-agent-memory-mcp/AUDIT.md) (2026-12-02) |
| [MegaMemory MCP](mcps/megamemory-mcp) | ローカル SQLite と埋め込み検索を用いて、コーディングエージェントに永続的なプロジェクト知識グラフを提供する MCP サーバー。 | `MIT` | 853 | [`PASS`](mcps/megamemory-mcp/AUDIT.md) (2026-12-02) |
| [ATLAS MCP サーバー](mcps/atlas-mcp-server) | Neo4j グラフ DB を基盤とし、プロジェクト・タスク・知識の 3 層構造で LLM エージェントのワークフローを管理する MCP サーバー。 | `Apache-2.0` | 481 | [`PASS`](mcps/atlas-mcp-server/AUDIT.md) (2026-12-02) |
| [Graphlit MCP サーバー](mcps/graphlit-mcp-server) | Slack、Discord、Notion、Google Drive、Web、リポジトリ等をRAG対応ナレッジベースへ取り込み検索する公式Graphlit MCPサーバー。 | `MIT` | 377 | [`PASS`](mcps/graphlit-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-time-timezone-utilities"></a>
#### 🕒 時刻・タイムゾーンツール (1)

_現在時刻の取得、日付・時刻計算、IANAタイムゾーン変換ユーティリティ。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Time MCP](mcps/time-mcp) | 現在時刻の取得、経過時間の計算、IANAタイムゾーン間の変換を行う公式MCPリファレンスサーバー。 | `MIT` | 92,428 | [`PASS`](mcps/time-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-reverse-engineering"></a>
#### 🔬 リバースエンジニアリング・バイナリ解析 (10)

_ネイティブ実行ファイルの逆アセンブル、デコンパイル、ファームウェア解析、デバッグ、リバースエンジニアリングワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [IDA Pro MCP](mcps/ida-pro-mcp) | IDA Pro およびヘッドレス idalib ワーカーを AI エージェントに接続し、逆アセンブル、Hex-Rays デコンパイル、型復元、デバッグを行う MCP サーバー。 | `MIT` | 13,664 | [`PASS_WITH_NOTES`](mcps/ida-pro-mcp/AUDIT.md) (2026-12-02) |
| [Ghidra MCP Server](mcps/ghidra-mcp) | 逆コンパイル、P-code解析、逆アセンブル、デバッガ連携など200以上のリバースエンジニアリングツールを提供するGhidra MCPサーバー＆ブリッジ。 | `Apache-2.0` | 6,412 | [`PASS_WITH_NOTES`](mcps/ghidra-mcp/AUDIT.md) (2026-12-02) |
| [JS Reverse MCP サーバー](mcps/js-reverse-mcp) | Chrome DevTools、ブレークポイント、ネットワーク/WebSocket解析、Patchright ステルス機能を備えた JavaScript リバースエンジニアリング用 MCP サーバー。 | `Apache-2.0` | 3,112 | [`PASS_WITH_NOTES`](mcps/js-reverse-mcp/AUDIT.md) (2026-12-02) |
| [x64dbg-MCP Server](mcps/x64dbg-mcp-server) | Streamable HTTP/SSE と Bearer 認証を備え、80以上のデバッグ・リバースエンジニアリングツールを提供する Zig 製 x64dbg ネイティブ MCP プラグイン。 | `MIT` | 2,937 | [`PASS_WITH_NOTES`](mcps/x64dbg-mcp-server/AUDIT.md) (2026-12-02) |
| [Cheat Engine MCP Bridge](mcps/cheatengine-mcp-bridge) | Cheat Engineと連携し、Windowsプロセスのメモリ解析・ポインタ探索・逆アセンブル・デバッグを行うMCPブリッジ。 | `MIT` | 1,883 | [`PASS_WITH_NOTES`](mcps/cheatengine-mcp-bridge/AUDIT.md) (2026-12-02) |
| [Reverify MCP サーバー](mcps/reverify-mcp) | PE/ELF/Mach-O バイナリの逆アセンブルや構造的仮説を実バイト列に対して決定論的に検証し、台帳へ永続化するリバースエンジニアリング用 MCP サーバー。 | `MIT` | 1,358 | [`PASS_WITH_NOTES`](mcps/reverify-mcp/AUDIT.md) (2026-12-02) |
| [ReVa (Ghidra リバースエンジニアリング MCP)](mcps/reverse-engineering-assistant-mcp) | Ghidra 向けの MCP サーバーおよび stdio ブリッジ（ReVa）。AI 支援によるバイナリ逆コンパイル、相互参照、差分解析、PyGhidra スクリプト実行を提供します。 | `Apache-2.0` | 990 | [`PASS_WITH_NOTES`](mcps/reverse-engineering-assistant-mcp/AUDIT.md) (2026-12-02) |
| [IDA Pro MCP サーバー (ida-mcp-rs)](mcps/ida-mcp-rs) | Hex-Rays デコンパイル、Apple DSC 対応、ワーカープール、IDAPython スクリプトを備えた Rust 製ヘッドレス IDA Pro MCP サーバー。 | `MIT` | 917 | [`PASS`](mcps/ida-mcp-rs/AUDIT.md) (2026-12-02) |
| [JADX MCP サーバー](mcps/jadx-mcp-server) | JADX-AI-MCP GUI プラグインと連携し、Android APK のリアルタイム逆コンパイル、マニフェスト解析、リファクタリング、デバッグを行う Python MCP サーバー。 | `Apache-2.0` | 864 | [`PASS_WITH_NOTES`](mcps/jadx-mcp-server/AUDIT.md) (2026-12-02) |
| [GhidrAssistMCP](mcps/ghidrassistmcp) | Ghidra 12+向けのネイティブMCPサーバー拡張機能。103個の逆アセンブル・デコンパイル・解析ツールをHTTP/SSE経由で提供。 | `MIT` | 823 | [`PASS_WITH_NOTES`](mcps/ghidrassistmcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-eda-pcb-design"></a>
#### 🎛️ EDA・PCB 設計 (2)

_電子設計自動化（EDA）、回路図作成、PCB レイアウト、配線、DRC/ERC 検証、ハードウェア CAD ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [KiCAD MCP サーバー](mcps/kicad-mcp-server) | KiCad 9/10 向けの回路図・PCB 設計、配線、DRC/ERC、JLCPCB 部品検索および製造データ出力を行う MCP サーバー。 | `MIT` | 3,670 | [`PASS_WITH_NOTES`](mcps/kicad-mcp-server/AUDIT.md) (2026-12-02) |
| [EDA Agent MCP サーバー](mcps/eda-agent-mcp) | Altium Designer、KiCad、EasyEDA Pro のライブセッションを操作し、回路図・PCB・ライブラリ設計を行う MCP サーバー。 | `Apache-2.0` | 427 | [`PASS`](mcps/eda-agent-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-legal-research-law"></a>
#### ⚖️ 法令・判例リサーチ (2)

_法令検索、判例調査、規制コンプライアンス調査、法的引用検証のワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [韓国法令 MCP サーバー](mcps/korean-law-mcp) | 韓国法制処の公式 Open API を通じて法令・判例・条例・条約を検索し、AI 回答の法令引用を原文照合できる MCP サーバー。 | `MIT` | 2,955 | [`PASS`](mcps/korean-law-mcp/AUDIT.md) (2026-12-02) |
| [Taiwan Legal RAG MCP サーバー](mcps/tw-legal-rag-mcp) | 2,285万件以上の台湾裁判例・現行法条・行政解釈をセマンティック検索し、引用検証を提供するホスト型台灣法律MCPサーバー＆CLI。 | `NOASSERTION` | 360 | [`PASS_WITH_NOTES`](mcps/tw-legal-rag-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-travel-transportation"></a>
#### 🚄 旅行・交通機関 (3)

_鉄道・航空・公共交通の時刻表、空席・切符照会、乗り換え案内、旅行関連検索ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [12306-mcp](mcps/12306-mcp) | 中国鉄路 12306 の駅コード・直通/乗換切符・停車駅時刻表を stdio または HTTP/SSE で照会できる MCP サーバー。 | `MIT` | 2,485 | [`PASS`](mcps/12306-mcp/AUDIT.md) (2026-12-02) |
| [Airbnb 検索・物件詳細 MCP サーバー](mcps/mcp-server-airbnb) | Airbnbの宿泊施設検索や詳細・設備・料金情報を取得できる、robots.txt準拠のMCPサーバー。 | `MIT` | 569 | [`PASS`](mcps/mcp-server-airbnb/AUDIT.md) (2026-12-02) |
| [12306 鉄道チケット MCP サーバー](mcps/mcp-server-12306) | 中国鉄路 12306 の残席・運賃・駅検索・停車駅・乗換案内を取得できる MCP サーバー。 | `MIT` | 428 | [`PASS_WITH_NOTES`](mcps/mcp-server-12306/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-game-development"></a>
#### 🎮 ゲーム開発・3Dエンジン (7)

_ゲームエンジン連携、シーン・アセット自動化、シェーダー/マテリアル管理、インタラクティブ3D開発ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [MCP Unity エディターサーバー](mcps/mcp-unity) | UnityエディターとAI IDEを接続し、シーン・GameObject・マテリアル・アセット・テスト操作を自動化するMCPプラグイン＆Node.jsブリッジ。 | `MIT` | 2,021 | [`PASS_WITH_NOTES`](mcps/mcp-unity/AUDIT.md) (2026-12-02) |
| [Cocos Creator MCP サーバー](mcps/cocos-mcp-server) | Cocos Creator 3.8.6+ 向けエディター拡張。シーン、ノード、コンポーネント、プレハブ、アセット、ビルド操作を50個の統合HTTP MCPツールとして公開します。 | `NOASSERTION` | 1,512 | [`PASS_WITH_NOTES`](mcps/cocos-mcp-server/AUDIT.md) (2026-12-02) |
| [Minecraft MCP サーバー](mcps/minecraft-mcp-server) | Mineflayer API により AI アシスタントが Minecraft Java Edition のボットをリアルタイム制御（移動・建築・採掘・チャット等）できる MCP サーバー。 | `Apache-2.0` | 843 | [`PASS_WITH_NOTES`](mcps/minecraft-mcp-server/AUDIT.md) (2026-12-02) |
| [Godot MCP サーバー](mcps/godot-mcp) | シーン編集、GDScript/C# 検証、ヘッドレスエクスポート、ランタイムデバッグ用の159ツールを備えた Godot 4.x 対応 MCP サーバー。 | `MIT` | 549 | [`PASS`](mcps/godot-mcp/AUDIT.md) (2026-12-02) |
| [AnkleBreaker Unity MCP サーバー](mcps/unity-mcp-server) | Unity Editor や Unity Hub と連携し、シーン編集・ビルド・プロファイリング・マルチプレイ検証用ツールを提供するマルチエージェント対応 MCP サーバー。 | `MIT` | 549 | [`PASS`](mcps/unity-mcp-server/AUDIT.md) (2026-12-02) |
| [Godot MCP](mcps/ivanmurzak-godot-mcp) | Godot 4.3+ .NET エディタ向け MCP アドオンおよび CLI。RQL によるシーン・ノード操作、GDScript/C# 編集とビルド、ビューポート撮影、ランタイムログ検証が可能です。 | `Apache-2.0` | 395 | [`PASS_WITH_NOTES`](mcps/ivanmurzak-godot-mcp/AUDIT.md) (2026-12-02) |
| [Funplay Unity MCP](mcps/funplay-unity-mcp) | シーン編集、UI 監査、Play Mode 入力シミュレーション、録画、C# 実行を含む 185 ツールを備えた Unity Editor 組み込みの HTTP MCP サーバー（v0.7.9）です。 | `MIT` | 339 | [`PASS_WITH_NOTES`](mcps/funplay-unity-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-scientific-engineering-computing"></a>
#### 🧮 科学技術・工学計算 (1)

_科学技術計算、数値シミュレーション、MATLAB/Simulink自動化、工学計算ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [MATLAB MCP Server](mcps/matlab-mcp-server) | MATLABの起動、コード実行・テスト、静的コード解析をAIエージェントから行うMathWorks公式MCPサーバー。 | `BSD-2-Clause` | 1,901 | [`PASS_WITH_NOTES`](mcps/matlab-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-government-public-data"></a>
#### 🏛️ 政府・公共オープンデータ (2)

_政府オープンデータ、立法・司法情報、行政透明性、国勢調査、公共統計および公共機関API。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [mcp-brasil](mcps/mcp-brasil) | 経済・立法・司法・選挙・環境・保健など70のブラジル公共API（533ツール）とローカルDuckDBデータセットを提供するMCPサーバー。 | `MIT` | 1,881 | [`PASS`](mcps/mcp-brasil/AUDIT.md) (2026-12-02) |
| [Korea Data.go.kr MCP Servers](mcps/data-go-mcp-servers) | 韓国公共データポータル（data.go.kr）の事業者登録・公共調達・企業財務・大統領演説・MSDS 化学物質情報を提供する MCP サーバー群。 | `Apache-2.0` | 402 | [`PASS_WITH_NOTES`](mcps/data-go-mcp-servers/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-multimodal-media-generation"></a>
#### 🎞️ マルチモーダルメディア生成 (2)

_音声合成、音声クローン、画像生成、動画生成を統合したマルチモーダルメディア生成ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [ComfyUI MCP サーバー](mcps/comfyui-mcp-server) | ローカル ComfyUI に接続し、会話形式で AI 画像・音声・動画を生成および反復調整できる MCP サーバー。 | `Apache-2.0` | 412 | [`PASS_WITH_NOTES`](mcps/comfyui-mcp-server/AUDIT.md) (2026-12-02) |
| [Comfy MCP](mcps/comfy-mcp) | ローカルまたはリモートの ComfyUI を操作し、画像・動画・音声ワークフローを実行する公式 MCP サーバー。 | `AGPL-family` | 385 | [`PASS_WITH_NOTES`](mcps/comfy-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-smart-home-iot"></a>
#### 🏠 スマートホーム・IoT・ネットワーク機器 (3)

_スマートホーム自動化、IoT デバイスハブ、物理セキュリティコントローラ、ローカルネットワーク機器管理。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [UniFi MCP サーバー](mcps/unifi-mcp-server) | UniFi Network、Protect、Cloud API に対応し、ロール制御やドライラン安全機構を備えた MCP サーバーです。 | `Apache-2.0` | 401 | [`PASS`](mcps/unifi-mcp-server/AUDIT.md) (2026-12-02) |
| [MikroTik MCP サーバー](mcps/mikrotik-mcp) | SSH経由でMikroTik RouterOSのファイアウォール、VLAN、DNS、DHCP、WireGuard等を管理するMCPサーバー。 | `MIT` | 366 | [`PASS_WITH_NOTES`](mcps/mikrotik-mcp/AUDIT.md) (2026-12-02) |
| [Hass-MCP (Home Assistant MCP)](mcps/hass-mcp) | デバイス状態の照会、スマートホーム機器の制御、自動化の診断、統計確認、Lovelace ダッシュボード編集が行える Home Assistant 用 MCP サーバー。 | `MIT` | 353 | [`PASS`](mcps/hass-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-osint-global-intelligence"></a>
#### 🛰️ OSINT・グローバルインテリジェンス (2)

_オープンソースインテリジェンス（OSINT）、地政学リスク監視、防衛・航空・海事トラッキング、災害アラート、マルチドメイン状況認識。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [World Intelligence MCP サーバー](mcps/world-intel-mcp) | 市場、地政学、軍事航空、自然災害、サイバー脅威など 30 以上の領域を網羅する 160 ツールのリアルタイム OSINT MCP サーバー。 | `MIT` | 1,094 | [`PASS_WITH_NOTES`](mcps/world-intel-mcp/AUDIT.md) (2026-12-02) |
| [Darknet 脅威インテリジェンス MCP サーバー](mcps/darknet-mcp-server) | 漏洩データ、ランサムウェア追跡、マルウェア解析、ブロックチェーン調査、Tor .onion 情報収集を統合する66ツールのMCPサーバー。 | `MIT` | 552 | [`PASS_WITH_NOTES`](mcps/darknet-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-cms-website-management"></a>
#### 🧱 CMS・ウェブサイトビルダー (1)

_WordPress、Elementor、ヘッドレスCMS、ページビルダー、およびサイトのコンテンツ・プラグイン・テーマ管理。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [EMCP Tools（Elementor & WordPress MCP）](mcps/elementor-mcp) | Elementor やページビルダー、WooCommerce、コンテンツ、サイト管理向けの 249 以上（Pro は 606）の MCP ツールを公開する WordPress プラグインおよび stdio-HTTP プロキシ。 | `GPL-family` | 774 | [`PASS_WITH_NOTES`](mcps/elementor-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-3d-modeling-cad"></a>
#### 📏 3Dモデリング・CAD (4)

_2D/3D CAD設計、パラメトリックモデリング、AutoCAD/GstarCAD/ZWCAD 自動化、および製図ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [CAD-MCP サーバー](mcps/cad-mcp) | Windows COM 経由で AutoCAD・GstarCAD・ZWCAD を制御する FastMCP サーバー（v2.0.0）。作図・レイヤー・ブロック・図面照会・スクリーンショット・コマンド実行の 35 ツールを提供。 | `MIT` | 753 | [`PASS_WITH_NOTES`](mcps/cad-mcp/AUDIT.md) (2026-12-02) |
| [SolidPilot SolidWorks MCP サーバー](mcps/mcp-server-solidworks) | Feature Graph IRを介してAIエージェントとSolidWorks COM APIを連携し、CADモデリングや図面作成を自動化するMCPサーバー。 | `GPL-family` | 550 | [`PASS_WITH_NOTES`](mcps/mcp-server-solidworks/AUDIT.md) (2026-12-02) |
| [Autodesk Revit 用 MCP サーバー](mcps/mcp-servers-for-revit) | WebSocket 経由で C# Revit アドインと連携し、Autodesk Revit プロジェクトの要素の読み取り・作成・編集・削除を行う MCP サーバー。 | `MIT` | 480 | [`PASS`](mcps/mcp-servers-for-revit/AUDIT.md) (2026-12-02) |
| [AutoCAD MCP Pro](mcps/autocad-mcp) | Windows COM 連携とヘッドレス ezdxf の両エンジンに対応した AutoCAD 向け MCP サーバー。 | `MIT` | 435 | [`PASS_WITH_NOTES`](mcps/autocad-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-crm-sales-ops"></a>
#### 🤝 CRM・営業オペレーション (2)

_顧客関係管理（CRM）、営業パイプライン、リード、連絡先、アカウント、請求書発行、およびキャンペーン運用。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [NextCRM MCP サーバー](mcps/nextcrm-app-mcp) | セルフホスト可能な Next.js + PostgreSQL 製 CRM（v0.49.1）。ロール・トークン権限制御付きの CRM・プロジェクト・キャンペーン・レポート用 MCP サーバーを内蔵。 | `MIT` | 749 | [`PASS_WITH_NOTES`](mcps/nextcrm-app-mcp/AUDIT.md) (2026-12-02) |
| [Odoo ERP MCP サーバー](mcps/mcp-server-odoo) | Odoo ERP と連携し、レコード検索・作成・更新・集計や業務ワークフローを実行する MCP サーバー。 | `MPL-2.0` | 423 | [`PASS`](mcps/mcp-server-odoo/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-health-fitness-tracking"></a>
#### ❤️ 健康・フィットネス・生体データ (1)

_個人の健康指標、Apple Health・ウェアラブルデータ、睡眠・ワークアウト・栄養・生体データ分析ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Apple Health MCP Server](mcps/apple-health-mcp) | ローカルの Apple Health CSV エクスポートを DuckDB と SQL で安全に分析し、睡眠・ワークアウト・心拍データを照会できる MCP サーバー。 | `MIT` | 580 | [`PASS`](mcps/apple-health-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-secops-threat-intelligence"></a>
#### 🚨 SecOps・脅威インテリジェンス (1)

_セキュリティ運用センター（SIEM/SOAR）、クラウドセキュリティ態勢管理、アラートトリアージ、サイバー脅威インテリジェンス連携。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Google セキュリティ MCP サーバー群](mcps/mcp-security) | Google SecOps (Chronicle)、SOAR、Google Threat Intelligence、Security Command Center 連携用の公式 MCP サーバー群。 | `Apache-2.0` | 551 | [`PASS_WITH_NOTES`](mcps/mcp-security/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-code-search-intelligence"></a>
#### 🔦 コード検索・コードインテリジェンス (2)

_セマンティックコード検索、AST 構造クエリ、シンボル依存グラフ、開発者・AI エージェント向けコードベース解析ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Semble コード検索 MCP サーバー](mcps/semble) | tree-sitter とローカル CPU 上の Model2Vec 埋め込みを用いた高速ハイブリッドコード検索 MCP サーバー。 | `MIT` | 6,530 | [`PASS_WITH_NOTES`](mcps/semble/AUDIT.md) (2026-12-07) |
| [Ace-Mcp-Node コードベース検索 MCP](mcps/ace-mcp-node) | 増分インデックスとクロスプラットフォーム／WSL パス正規化に対応したセマンティックコードベース検索 MCP サーバー。オプションで管理用 Web UI も利用可能。 | `NOASSERTION` | 360 | [`PASS_WITH_NOTES`](mcps/ace-mcp-node/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-maps-geospatial"></a>
#### 🗺️ 地図・地理空間 (1)

_ジオコーディング、場所検索、ルート案内、標高、タイムゾーン、大気質、地理空間ロケーションサービス。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Google Maps MCP サーバー](mcps/mcp-google-map) | ジオコーディング、場所検索、ルート案内、天気・大気質、ローカルSEO順位追跡など18種類のGoogle Mapsツールを提供するMCPサーバー。 | `MIT` | 506 | [`PASS`](mcps/mcp-google-map/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-industrial-automation-plc"></a>
#### 🏭 産業オートメーション・PLC (1)

_産業オートメーション、PLC/SCADA プログラミング、HMI エンジニアリング、およびフィールドバス/OPC UA 制御ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [TIA Portal Openness MCP サーバー](mcps/tia-portal-openness-mcp) | Siemens TIA Portal V20/V21 (STEP 7・WinCC Unified) を操作し、PLC/HMI プロジェクト生成・コンパイル・診断を行う Windows 向け MCP サーバー。 | `MIT` | 465 | [`PASS_WITH_NOTES`](mcps/tia-portal-openness-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-accounting-bookkeeping"></a>
#### 🧾 会計・簿記 (2)

_会計、簿記、請求書発行、経費管理、総勘定元帳、財務レポート連携のためのツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [QuickBooks Online MCP サーバー](mcps/quickbooks-online-mcp-server) | QuickBooks Onlineの29エンティティに対するCRUD、11種類の財務レポート、OAuth 2.0対応の145ツールを提供するMCPサーバー。 | `Apache-2.0` | 463 | [`PASS_WITH_NOTES`](mcps/quickbooks-online-mcp-server/AUDIT.md) (2026-12-02) |
| [Xero MCP サーバー](mcps/xero-mcp-server) | OAuth2 経由で会計連絡先、勘定科目表、請求書、支払い、銀行取引、給与計算を管理する公式 Xero MCP サーバーです。 | `MIT` | 398 | [`PASS`](mcps/xero-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-personal-finance-budgeting"></a>
#### 💰 個人財務・家計管理 (1)

_個人向け銀行口座・家計簿・支出管理・資産追跡およびパーソナルファイナンス関連ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Monarch Money MCP サーバー](mcps/monarch-mcp-server) | Monarch Money の口座・取引・予算・純資産を管理できる個人財務向け MCP サーバー。 | `MIT` | 438 | [`PASS_WITH_NOTES`](mcps/monarch-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-sms-phone-verification"></a>
#### 📲 SMS・電話番号認証 (1)

_仮想電話番号の取得、SMS 認証コード（OTP）受信、および二要素認証ユーティリティ。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [SV Number MCP サーバー](mcps/sv-number-mcp-server) | 200 以上の国で仮想 SMS 認証番号を取得し、認証コード受信やローカル TOTP 計算を行う MCP サーバー。 | `MIT` | 428 | [`PASS_WITH_NOTES`](mcps/sv-number-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-desktop-gui-automation"></a>
#### 🖱️ デスクトップ・GUI 自動化 (5)

_デスクトップアプリ全体を対象とした OS レベルの画面操作、スクリーンショット、アクセシビリティツリー解析、OCR、マウス・キーボード GUI 自動化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Computer Use MCP サーバー](mcps/computer-use-mcp) | スクリーンショット・マウス・キーボード操作により AI にローカル PC の GUI 制御を提供する MCP サーバー。 | `MIT` | 411 | [`PASS_WITH_NOTES`](mcps/computer-use-mcp/AUDIT.md) (2026-12-02) |
| [Clawd Cursor MCP サーバー](mcps/clawdcursor-mcp) | アクセシビリティツリー・OCR・ブラウザ・スクリーンショットを活用し、Windows/macOS/Linux のデスクトップを操作する MCP サーバー。 | `MIT` | 409 | [`PASS_WITH_NOTES`](mcps/clawdcursor-mcp/AUDIT.md) (2026-12-02) |
| [macOS Use MCP サーバー](mcps/mcp-server-macos-use) | Apple Accessibility APIを用いてmacOSアプリ起動、クリック、入力、スクロール、画面要素取得を行うSwift製MCPサーバー。 | `NOASSERTION` | 361 | [`PASS_WITH_NOTES`](mcps/mcp-server-macos-use/AUDIT.md) (2026-12-02) |
| [Apple Shortcuts MCP サーバー](mcps/mcp-server-apple-shortcuts) | ローカルの shortcuts CLI を使い、名前指定と任意の入力パラメーターで Apple Shortcuts の一覧取得と実行を行える macOS 向け MCP サーバー。 | `Apache-2.0` | 358 | [`PASS_WITH_NOTES`](mcps/mcp-server-apple-shortcuts/AUDIT.md) (2026-12-02) |
| [Nuphus MCP](mcps/nuphus-mcp) | 画面・ウィンドウ・マウス/キーボード操作（UIA/AX・ローカル OCR 対応）と Chrome CDP 自動化（45 ツール）を提供する Rust 製 stdio デスクトップ自動化 MCP サーバーです。 | `MIT` | 338 | [`PASS_WITH_NOTES`](mcps/nuphus-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-ide-code-editor"></a>
#### 💻 IDE・コードエディタ連携 (2)

_ワークスペースの診断、LSP シンボル、リファクタリング、エディタ自動化を公開する IDE 拡張およびコードエディタ連携。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [VS Code MCP サーバー](mcps/vscode-mcp-server) | Streamable HTTP MCP 経由でワークスペースのファイル操作、コード編集、診断情報、シンボル検索、統合ターミナル実行を提供する VS Code 拡張機能です。 | `MIT` | 396 | [`PASS_WITH_NOTES`](mcps/vscode-mcp-server/AUDIT.md) (2026-12-02) |
| [Neovim MCP Server](mcps/mcp-neovim-server) | ソケット経由で Neovim セッションに接続し、バッファ編集・検索置換・Vim コマンド実行を行う MCP サーバー。 | `MIT` | 324 | [`PASS_WITH_NOTES`](mcps/mcp-neovim-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-blockchain-web3"></a>
#### ⛓️ ブロックチェーン・Web3 (1)

_EVM およびマルチチェーンの RPC 照会、スマートコントラクト ABI 操作、トークン/NFT 転送、オンチェーンウォレット操作。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [EVM MCP Server](mcps/evm-mcp-server) | 60 以上の EVM ネットワークで残高照会、ENS 解決、ABI 取得、コントラクト実行、署名を行える MCP サーバー。 | `MIT` | 381 | [`PASS_WITH_NOTES`](mcps/evm-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-api-integration-testing"></a>
#### 🧪 API 統合・テスト (1)

_API コレクション管理、OpenAPI/REST/GraphQL リクエスト実行、コントラクト検証、および自動 API 結合テスト。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Postman MCP サーバー](mcps/postman-mcp-server) | AI エージェントを Postman のワークスペース、コレクション、環境、OpenAPI 仕様、API テスト実行に接続する公式 MCP サーバー。 | `Apache-2.0` | 336 | [`PASS_WITH_NOTES`](mcps/postman-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-library-docs-context"></a>
#### 📖 ライブラリ公式ドキュメント・文脈 (1)

_コーディングエージェント向けのバージョン別ライブラリ公式ドキュメント検索、APIリファレンス、アップグレードガイド、ソース文脈取得ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Context7 MCP](mcps/context7-mcp) | コーディングエージェントに最新のバージョン別ライブラリ公式ドキュメント・コード例・任意のソース検索文脈を提供する Upstash 公式 MCP サーバー。 | `MIT` | 65,847 | [`PASS`](mcps/context7-mcp/AUDIT.md) (2026-12-04) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-diagramming-technical-visuals"></a>
#### 📐 技術図解・アーキテクチャ可視化 (1)

_アーキテクチャ図、draw.io・SVG 技術図解、UML、ER図、フローチャート、シーケンス図および構成可視化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [MCP Mermaid ダイアグラム生成サーバー](mcps/mcp-mermaid) | mermaid-isomorphic と Playwright により Mermaid 図をローカル検証・描画する MCP サーバー。Base64 PNG・SVG・手書き風スタイル・ファイル保存・mermaid.ink URL 出力に対応します。 | `MIT` | 655 | [`PASS_WITH_NOTES`](mcps/mcp-mermaid/AUDIT.md) (2026-12-09) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-project-scheduling-roadmaps"></a>
#### 📅 プロジェクト工程管理・ガントチャート (1)

_ガントチャート作成、クリティカルパス法（CPM）分析、工程健全性監査（DCMA-14）、依存関係カスケードおよびロードマップ管理。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Jantt ガント工程管理 MCP](mcps/jantt-mcp) | Jantt 公式の決定的ガント工程管理 MCP サーバー。クリティカルパス計算、依存関係カスケード、DCMA-14 工程健全性監査、計画差分比較、CSV 出力に対応します。 | `MIT` | 6,236 | [`PASS`](mcps/jantt-mcp/AUDIT.md) (2026-12-08) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-video-analysis-perception"></a>
#### 👁️ 動画解析・マルチモーダル認識 (1)

_動画フレーム抽出、シーン・無音解析、字幕取得および AI エージェント向けマルチモーダル動画認識ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Claude Video Vision 動画認識](mcps/claude-video-vision) | ffmpeg によるフレーム抽出、シーン・無音解析、Whisper/Gemini 音声文字起こしを通じて、ローカル動画や YouTube URL を AI エージェントが理解できる MCP サーバーです。 | `MIT` | 1,568 | [`PASS_WITH_NOTES`](mcps/claude-video-vision/AUDIT.md) (2026-12-08) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-3d-graphics-rendering"></a>
#### 🧊 3Dグラフィックス・DCC・レンダリング (1)

_Blender などの DCC 3Dモデリング、PBRマテリアル、UV展開、アニメーション、フォトリアルレンダリング自動化ツール。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Rust Blender 3D モデリング・レンダリング MCP](mcps/rust-blender-mcp) | Rust ネイティブブリッジによる高速な Blender 4.2+ 向け MCP サーバー。21 種の型付き 3D ツール、トランザクション・ロールバック、保護付き Python 実行を備えます。 | `Apache-2.0` | 1,018 | [`PASS_WITH_NOTES`](mcps/rust-blender-mcp/AUDIT.md) (2026-12-09) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-spatial-3d-robotics"></a>
#### 🦾 空間3D再構成・ロボティクス (1)

_動画からの 3D SLAM・ガウシアン・スプラッティング空間再構成、空間計測、ナビゲーション計画、およびロボティクス学習・シミュレーション出力（LeRobot / Isaac Sim / MuJoCo）。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 |
| --- | --- | --- | ---: | --- |
| [Open Reality 3D空間再構成・ロボティクス MCP サーバー](mcps/openreality-mcp) | スマホ動画から AI が照会可能な 3D シーンを再構成し、空間計測・経路計画・シーンエージェント・LeRobot/Isaac/MuJoCo ロボット学習データ出力を提供します。 | `BSD-2-Clause` | 702 | [`PASS_WITH_NOTES`](mcps/openreality-mcp/AUDIT.md) (2026-12-12) |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<details>
<summary>その他の登録済み細分類（未収録 13 件 — クリックで表示・推薦）</summary>

新規エントリーは監査完了後に該当サブカテゴリへ自動追加されます。該当分類がない場合は `catalog/categories.json` に新しい細分類を作成できます（[Issue で推薦](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)）。

- 🧩 **Agent スキル作成・テスト** (`agent-skill-authoring`) — AI エージェント用スキルの設計・構造化・発見性最適化およびテスト手法。
- ✨ **プロンプト設計・評価** (`prompt-engineering-evals`) — AI エージェントおよびスキルの設計・ベンチマーク評価・プロンプト/トリガー最適化のためのツール群。
- 🎯 **プロダクトマネジメント・戦略** (`product-management`) — プロダクト戦略、PRD 作成、OKR 策定、JTBD 分析、バックログ仕様化、プロダクト実行支援。
- ⌨️ **CLI・ターミナル開発** (`cli-terminal-tooling`) — CLI フレームワーク、ターミナル UI、引数解析、シェル補完、コマンドラインアプリケーション開発。
- 🏷️ **製品ポジショニング・ブランド・ローンチ** (`product-marketing-launch`) — ユーザーレビュー調査、製品ポジショニング、ネーミングとリブランド、価格戦略、LP制作、アプリストア公開支援ワークフロー。
- 🎒 **進路・キャリア助言** (`career-education-advising`) — 大学受験・専攻選択、大学院進学、キャリア形成に関する実践的な意思決定・進路助言。
- ✍️ **創作・小説執筆** (`creative-writing-fiction`) — Web小説や創作フィクションの執筆、文章推敲、プロット・登場人物管理、物語構造分析を行うカテゴリ。
- 🧭 **プロダクト管理・ディスカバリー** (`product-management-discovery`) — プロダクトディスカバリー、Lean UX、仮説検証、リスク評価、競合バトルカード、検証実験のワークフロー。
- 💼 **事業戦略・オペレーション** (`business-strategy-ops`) — 事業計画の策定、初日オペレーション、SOP、仕入先選定、価格戦略、ユニットエコノミクス統合。
- 🔗 **ワークフロー自動化・iPaaS** (`workflow-automation`) — ノーコード・ローコードのワークフロー自動化プラットフォーム、iPaaS コネクタ、トリガー、自動タスクパイプライン。
- 🔑 **シークレット・パスワード管理** (`secrets-password-management`) — パスワードマネージャー、暗号化ボルト、シークレット管理、TOTP/認証情報取得、および組織アクセス管理。
- 📖 **書籍・長文ドキュメント翻訳** (`book-document-translation`) — PDF/EPUB/DOCX/Markdown 書籍のチャンク分割並列翻訳、用語集による表記統一、対訳 HTML/電子書籍ビルドのワークフロー。
- 🪞 **メンタルモデル・思考フレームワーク** (`mental-models-perspectives`) — 一次情報からメンタルモデル、意思決定ヒューリスティック、行動パターン、検証済み思考視点を抽出するスキル群。

</details>
<!-- CATALOG:MCPS:END -->

---

<a id="taxonomy"></a>
## 2階層カテゴリ体系と4言語自動同期

- 細分類は [`catalog/categories.json`](catalog/categories.json) で4言語管理され、`other` / `misc` のような曖昧な分類はバリデータで禁止されています。
- `python -X utf8 scripts/validate_repo.py --sync-index` を実行すると、リアルタイム件数バッジ・[`catalog/index.json`](catalog/index.json)・4言語 README が一括同期されます。

---

<a id="how-to-use"></a>
## 使い方

- **Agent Skill**：`skills/<slug>/` フォルダを `~/.agents/skills/<slug>/` や `.claude/skills/<slug>/` にコピーして利用します。利用前に `AUDIT.md` をご確認ください。
- **MCP Server**：`mcps/<slug>/README.md` と `mcps/<slug>/mcp.json` を確認し、バージョン固定済みの設定をクライアント（Antigravity / Claude Desktop / Cursor / VS Code 等）へ追加してください。

---

<a id="contribute"></a>
## コミュニティ・ガバナンス

- **推薦**：[Recommendation Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)
- **セキュリティ報告**：[Security Report Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=security-report.yml)（基準は [SECURITY.md](SECURITY.md) を参照）
- **Pull Request**：[CONTRIBUTING.md](CONTRIBUTING.md) を参照（自動監査ののち `@K-3-LT` / `@aikevan` がレビュー・マージ）。
