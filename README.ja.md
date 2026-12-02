# IteraCompute Agent Skills & MCP ハブ

🌐 [English](README.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md)

[IteraCompute](https://github.com/IteraCompute) が毎日キュレーション・セキュリティ監査を行う、高評価 **AI Agent Skills** および **Model Context Protocol (MCP) サーバー** の公開カタログです。誰でも自由にクローン・ダウンロード・Issue 作成・PR 投稿が可能です。

<!-- CATALOG:STATS:START -->
**収録状況**：監査済み Skills `2` 件 · 監査済み MCP Servers `2` 件 · 掲載中サブカテゴリ `4` 件（登録済み細分類 `18` 件・自動拡張対応）
<!-- CATALOG:STATS:END -->

> **セキュリティ最優先**：すべての Skill および MCP サーバーは、**上流の固定コミット／バージョン**に対して静的セキュリティ検査（`scripts/security_preflight.py`）と AI によるソースコード逐行監査の両方を通過し、メンテナーのレビュー後にのみ `main` へマージされます。

**クイックナビゲーション**：[Agent Skills](#catalog-skills) · [MCP Servers](#catalog-mcps) · [細分類と自動同期](#taxonomy) · [使い方](#how-to-use) · [コントリビュート](#contribute)

---

<a id="catalog-skills"></a>
## 1. Agent Skills（分野別）

寛容なオープンソースライセンス（`MIT`、`Apache-2.0`、`BSD`、`ISC` 等）の高品質 Skill をファイル単位で監査し、`skills/<slug>/` にそのまま収録しています（上流 `LICENSE`、SHA-256 ハッシュ、`AUDIT.md` 同梱）。

<!-- CATALOG:SKILLS:START -->
**細分類ナビゲーション（クリックで移動）：**

- [🏗️ アーキテクチャ設計・計画 (`1`)](#skills-architecture-planning) — 要件整理、ブレインストーミング、システム設計、実装計画の作成。
- [🐛 デバッグ・テスト検証 (`1`)](#skills-debugging-testing) — 根本原因の調査、テスト駆動開発、不安定テストの切り分け、品質検証。

<a id="skills-architecture-planning"></a>
#### 🏗️ アーキテクチャ設計・計画 (1)

_要件整理、ブレインストーミング、システム設計、実装計画の作成。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers ブレインストーミング設計](skills/brainstorming) | 実装前の要件整理・複数案比較・設計合意を構造化するワークフロー（ローカル視覚コンパニオン対応）。 | `MIT` | 330,752 | `PASS_WITH_NOTES` (2026-12-02) | `skills/brainstorming` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-debugging-testing"></a>
#### 🐛 デバッグ・テスト検証 (1)

_根本原因の調査、テスト駆動開発、不安定テストの切り分け、品質検証。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 体系的デバッグ・根本原因調査](skills/systematic-debugging) | 4段階の根本原因調査メソッド（呼び出し追跡・多層防御・条件待機・テスト汚染二分探索）。 | `MIT` | 330,752 | `PASS` (2026-12-02) | `skills/systematic-debugging` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<details>
<summary>その他の登録済み細分類（未収録 16 件 — クリックで表示・推薦）</summary>

新規エントリーは監査完了後に該当サブカテゴリへ自動追加されます。該当分類がない場合は `catalog/categories.json` に新しい細分類を作成できます（[Issue で推薦](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)）。

- 🔍 **コードレビュー・リファクタリング** (`code-review-refactoring`) — PRレビュー、安全なリファクタリング、性能改善、保守性向上。
- 🎨 **フロントエンド・UI開発** (`frontend-ui-design`) — Web/モバイルUI構築、デザインシステム、アクセシビリティ、プロトタイプ制作。
- 🌐 **ブラウザ自動化** (`browser-automation`) — ブラウザ操作、アクセシビリティツリー解析、フォーム操作、E2E自動化。
- 🔎 **Web検索・スクレイピング** (`web-search-scraping`) — Web検索、Markdown抽出、サイトクロール、構造化データ収集。
- 🎬 **動画制作・編集** (`video-creation`) — AI動画生成、絵コンテ作成、FFmpeg編集、字幕処理、ショート動画制作。
- 🖼️ **画像生成・ビジュアル素材** (`image-generation-design`) — AI画像生成、図解・SVG生成、画像加工、ブランドビジュアル制作。
- 🎙️ **音声・オーディオ・音楽** (`audio-speech-music`) — 音声文字起こし、音声合成（TTS）、ポッドキャスト編集、音響処理。
- 📝 **ドキュメント作成・オフィス業務** (`document-writing-publishing`) — PDF/Word/PPT/Excel処理、技術文書作成、翻訳・ローカライズ、公開作業。
- 📚 **ナレッジベース・チーム連携** (`knowledge-base-notes`) — Wiki、ノート管理、カレンダー・メール、チャット連携などの協業ツール。
- 📊 **データ分析・可視化** (`data-analysis-visualization`) — データ探索、BIレポート、統計分析、インタラクティブグラフ生成。
- 🗄️ **データベース・ストレージ** (`database-storage`) — SQL/NoSQLデータベース、ベクトルDB、オブジェクトストレージ、クラウドドライブ。
- ☁️ **DevOps・クラウド基盤** (`devops-cloud-infra`) — コンテナ、Kubernetes、クラウド/エッジ基盤、監視、デプロイ自動化。
- 🌿 **Git・プロジェクト管理** (`git-project-management`) — GitHub/GitLab操作、Issue・タスク管理、リリース進行管理。
- 🤖 **AI/ML・モデル運用** (`ai-ml-model-ops`) — モデルハブ、データセット管理、ファインチューニング、評価・推論API。
- 🛡️ **セキュリティ・コンプライアンス監査** (`security-compliance-audit`) — 静的解析、サプライチェーン監査、シークレット検出、脆弱性トリアージ。
- 📈 **金融リサーチ・市場分析** (`finance-research-quant`) — 財務諸表分析、バリュエーション、市場データ取得、投資リサーチ。

</details>
<!-- CATALOG:SKILLS:END -->

---

<a id="catalog-mcps"></a>
## 2. MCP Servers（分野別）

高評価かつ活発にメンテナンスされている MCP サーバーを固定バージョンでソース監査し、`mcps/<slug>/` に**バージョン固定済みの設定パッケージ**（`mcp.json`、`README.md`、`SOURCE.json`、`AUDIT.md`）として公開しています。

<!-- CATALOG:MCPS:START -->
**細分類ナビゲーション（クリックで移動）：**

- [🌐 ブラウザ自動化 (`1`)](#mcps-browser-automation) — ブラウザ操作、アクセシビリティツリー解析、フォーム操作、E2E自動化。
- [🔎 Web検索・スクレイピング (`1`)](#mcps-web-search-scraping) — Web検索、Markdown抽出、サイトクロール、構造化データ収集。

<a id="mcps-browser-automation"></a>
#### 🌐 ブラウザ自動化 (1)

_ブラウザ操作、アクセシビリティツリー解析、フォーム操作、E2E自動化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Playwright MCP（Microsoft公式）](mcps/playwright-mcp) | 構造化アクセシビリティスナップショットでWeb操作・自動化を行うMicrosoft公式Playwright MCPサーバー。 | `Apache-2.0` | 40,401 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/playwright-mcp` |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<a id="mcps-web-search-scraping"></a>
#### 🔎 Web検索・スクレイピング (1)

_Web検索、Markdown抽出、サイトクロール、構造化データ収集。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Firecrawl MCP サーバー](mcps/firecrawl-mcp) | Web検索・Markdown抽出・サイトクロール・ドキュメント解析を提供するFirecrawl公式MCPサーバー。 | `MIT` | 7,972 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/firecrawl-mcp` |

[↑ MCP Servers カテゴリ一覧へ戻る](#catalog-mcps)

<details>
<summary>その他の登録済み細分類（未収録 16 件 — クリックで表示・推薦）</summary>

新規エントリーは監査完了後に該当サブカテゴリへ自動追加されます。該当分類がない場合は `catalog/categories.json` に新しい細分類を作成できます（[Issue で推薦](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)）。

- 🏗️ **アーキテクチャ設計・計画** (`architecture-planning`) — 要件整理、ブレインストーミング、システム設計、実装計画の作成。
- 🐛 **デバッグ・テスト検証** (`debugging-testing`) — 根本原因の調査、テスト駆動開発、不安定テストの切り分け、品質検証。
- 🔍 **コードレビュー・リファクタリング** (`code-review-refactoring`) — PRレビュー、安全なリファクタリング、性能改善、保守性向上。
- 🎨 **フロントエンド・UI開発** (`frontend-ui-design`) — Web/モバイルUI構築、デザインシステム、アクセシビリティ、プロトタイプ制作。
- 🎬 **動画制作・編集** (`video-creation`) — AI動画生成、絵コンテ作成、FFmpeg編集、字幕処理、ショート動画制作。
- 🖼️ **画像生成・ビジュアル素材** (`image-generation-design`) — AI画像生成、図解・SVG生成、画像加工、ブランドビジュアル制作。
- 🎙️ **音声・オーディオ・音楽** (`audio-speech-music`) — 音声文字起こし、音声合成（TTS）、ポッドキャスト編集、音響処理。
- 📝 **ドキュメント作成・オフィス業務** (`document-writing-publishing`) — PDF/Word/PPT/Excel処理、技術文書作成、翻訳・ローカライズ、公開作業。
- 📚 **ナレッジベース・チーム連携** (`knowledge-base-notes`) — Wiki、ノート管理、カレンダー・メール、チャット連携などの協業ツール。
- 📊 **データ分析・可視化** (`data-analysis-visualization`) — データ探索、BIレポート、統計分析、インタラクティブグラフ生成。
- 🗄️ **データベース・ストレージ** (`database-storage`) — SQL/NoSQLデータベース、ベクトルDB、オブジェクトストレージ、クラウドドライブ。
- ☁️ **DevOps・クラウド基盤** (`devops-cloud-infra`) — コンテナ、Kubernetes、クラウド/エッジ基盤、監視、デプロイ自動化。
- 🌿 **Git・プロジェクト管理** (`git-project-management`) — GitHub/GitLab操作、Issue・タスク管理、リリース進行管理。
- 🤖 **AI/ML・モデル運用** (`ai-ml-model-ops`) — モデルハブ、データセット管理、ファインチューニング、評価・推論API。
- 🛡️ **セキュリティ・コンプライアンス監査** (`security-compliance-audit`) — 静的解析、サプライチェーン監査、シークレット検出、脆弱性トリアージ。
- 📈 **金融リサーチ・市場分析** (`finance-research-quant`) — 財務諸表分析、バリュエーション、市場データ取得、投資リサーチ。

</details>
<!-- CATALOG:MCPS:END -->

---

<a id="taxonomy"></a>
## 2階層カテゴリ体系と多言語自動同期

本リポジトリは「大分類（**Agent Skills** / **MCP Servers**）→ 細分類（専門ドメイン）」の2階層で整理されています：
- すべての細分類は [`catalog/categories.json`](catalog/categories.json) で4言語（`en`, `zh-CN`, `ja`, `ko`）管理され、`other` / `misc` のような曖昧な分類はバリデータで禁止されています。
- 新規エントリーが既存カテゴリに当てはまらない場合、新しい細分類を作成し `python -X utf8 scripts/validate_repo.py --sync-index` を実行することで、`catalog/index.json` と4言語の README が自動同期されます。

---

<a id="how-to-use"></a>
## 使い方

### Agent Skill を使う

`skills/<slug>/` フォルダをエージェントのスキルディレクトリ（例：`~/.agents/skills/<slug>/` または `.claude/skills/<slug>/`）にコピーしてください。利用前に `AUDIT.md` の注意事項を確認することを推奨します。

### MCP Server を接続する

`mcps/<slug>/README.md` を確認し、`mcps/<slug>/mcp.json` のバージョン固定済み設定をクライアント（Antigravity、Claude Desktop、Cursor、VS Code 等）に貼り付けて環境変数を設定してください。

---

<a id="contribute"></a>
## コミュニティ・ガバナンス

- **おすすめを推薦**：[Recommendation Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml) から推薦できます。
- **セキュリティ報告**：[Security Report Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=security-report.yml)（基準は [SECURITY.md](SECURITY.md) を参照）。
- **Pull Request**：[CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。すべての PR は自動セキュリティ監査ののち、`@K-3-LT` / `@aikevan` によるレビューを経てマージされます。

## ローカル検証コマンド

```bash
python -X utf8 scripts/validate_repo.py --sync-index
python -X utf8 scripts/validate_repo.py
python -X utf8 scripts/security_preflight.py /path/to/candidate
python -X utf8 scripts/discover_candidates.py --limit 10
```
