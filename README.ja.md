# IteraCompute Agent Skills & MCP ハブ

🌐 [English](README.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md)

[IteraCompute](https://github.com/IteraCompute) が毎日キュレーション・セキュリティ監査を行う、高評価 **AI Agent Skills** および **Model Context Protocol (MCP) サーバー** の公開カタログです。誰でも自由にクローン・ダウンロード・Issue 作成・PR 投稿が可能です。

<!-- CATALOG:STATS:START -->
**収録状況**：監査済み Skills `118` 件 · 監査済み MCP Servers `2` 件 · 掲載中サブカテゴリ `24` 件（登録済み細分類 `28` 件・自動拡張対応）
<!-- CATALOG:STATS:END -->

> **セキュリティ最優先**：すべての Skill および MCP サーバーは、**上流の固定コミット／バージョン**に対して静的セキュリティ検査（`scripts/security_preflight.py`）と AI によるソースコード逐行監査の両方を通過し、メンテナーのレビュー後にのみ `main` へマージされます。

**クイックナビゲーション**：[Agent Skills](#catalog-skills) · [MCP Servers](#catalog-mcps) · [細分類と自動同期](#taxonomy) · [使い方](#how-to-use) · [コントリビュート](#contribute)

---

<a id="catalog-skills"></a>
## 1. Agent Skills（分野別）

寛容なオープンソースライセンス（`MIT`、`Apache-2.0`、`BSD`、`ISC` 等）の高品質 Skill をファイル単位で監査し、`skills/<slug>/` にそのまま収録しています（上流 `LICENSE`、SHA-256 ハッシュ、`AUDIT.md` 同梱）。

<!-- CATALOG:SKILLS:START -->
**細分類ナビゲーション（クリックで移動）：**

- [🏗️ アーキテクチャ設計・計画 (`5`)](#skills-architecture-planning) — 要件整理、ブレインストーミング、システム設計、実装計画の作成。
- [🐛 デバッグ・テスト検証 (`5`)](#skills-debugging-testing) — 根本原因の調査、テスト駆動開発、不安定テストの切り分け、品質検証。
- [🔍 コードレビュー・リファクタリング (`2`)](#skills-code-review-refactoring) — PRレビュー、安全なリファクタリング、性能改善、保守性向上。
- [🎨 フロントエンド・UI開発 (`10`)](#skills-frontend-ui-design) — Web/モバイルUI構築、デザインシステム、アクセシビリティ、プロトタイプ制作。
- [🎬 動画制作・編集 (`14`)](#skills-video-creation) — AI動画生成、絵コンテ作成、FFmpeg編集、字幕処理、ショート動画制作。
- [🖼️ 画像生成・ビジュアル素材 (`5`)](#skills-image-generation-design) — AI画像生成、図解・SVG生成、画像加工、ブランドビジュアル制作。
- [📝 ドキュメント作成・オフィス業務 (`7`)](#skills-document-writing-publishing) — PDF/Word/PPT/Excel処理、技術文書作成、翻訳・ローカライズ、公開作業。
- [📊 データ分析・可視化 (`2`)](#skills-data-analysis-visualization) — データ探索、BIレポート、統計分析、インタラクティブグラフ生成。
- [🗄️ データベース・ストレージ (`2`)](#skills-database-storage) — SQL/NoSQLデータベース、ベクトルDB、オブジェクトストレージ、クラウドドライブ。
- [☁️ DevOps・クラウド基盤 (`8`)](#skills-devops-cloud-infra) — コンテナ、Kubernetes、クラウド/エッジ基盤、監視、デプロイ自動化。
- [🌿 Git・プロジェクト管理 (`2`)](#skills-git-project-management) — GitHub/GitLab操作、Issue・タスク管理、リリース進行管理。
- [🤖 AI/ML・モデル運用 (`13`)](#skills-ai-ml-model-ops) — モデルハブ、データセット管理、ファインチューニング、評価・推論API。
- [work エージェントワークフロー・オーケストレーション (`1`)](#skills-agent-workflow-orchestration) — スキルルーティング規約、マルチハーネスツールマッピング、エージェント実行オーケストレーション。
- [🧩 Agent スキル作成・テスト (`1`)](#skills-agent-skill-authoring) — AI エージェント用スキルの設計・構造化・発見性最適化およびテスト手法。
- [🎓 教育・学習ガイド (`1`)](#skills-education-learning-guides) — 製品オンボーディング、チュートリアル案内、コース推薦および学習リソース探索。
- [🧐 批判的思考・事実確認 (`1`)](#skills-critical-thinking-verification) — 事実確認プロンプト、前提条件の検証、推論チェックおよびAI出力の吟味。
- [plug MCP サーバー開発 (`1`)](#skills-mcp-server-development) — Model Context Protocol (MCP) サーバーの設計、SDK 実装、スキーマ検証、評価ハーネス構築に関するスキル。
- [spar プロンプト設計・評価 (`1`)](#skills-prompt-engineering-evals) — AI エージェントおよびスキルの設計・ベンチマーク評価・プロンプト/トリガー最適化のためのツール群。
- [smar モバイルアプリ開発 (`19`)](#skills-mobile-app-development) — iOS、Android、React Native、Expo などのモバイルアプリ開発とパフォーマンス最適化。
- [book 学術研究・論文 (`1`)](#skills-academic-research-papers) — 学術論文の検索、arXiv・PDF・Markdown 閲覧、書誌メタデータ取得、研究文献ワークフロー。
- [acti 監視・オブザーバビリティ (`1`)](#skills-monitoring-observability) — アプリケーション性能監視（APM）、テレメトリ計測、メトリクス照会、エラー追跡、分散トレーシング。
- [cred 決済・EC・課金基盤 (`16`)](#skills-payment-ecommerce) — 決済処理、請求・課金、チェックアウト、マーケットプレイス送金、KYC 本人確認、EC 収益ワークフロー。

<a id="skills-architecture-planning"></a>
#### 🏗️ アーキテクチャ設計・計画 (5)

_要件整理、ブレインストーミング、システム設計、実装計画の作成。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [並列エージェント実行ディスパッチ](skills/dispatching-parallel-agents) | 共有状態や依存関係のない複数の独立タスクを、分離されたコンテキストで並列サブエージェントに割り振るワークフロー指針。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/dispatching-parallel-agents` |
| [実装計画のインライン実行](skills/executing-plans) | 単一セッション内で実装計画をタスク単位で順次実行し、TDD 検証・進捗台帳記録・最終レビューまで行うスキルと補助スクリプト。 | `MIT` | 330,792 | `PASS_WITH_NOTES` (2026-12-02) | `skills/executing-plans` |
| [サブエージェント駆動開発](skills/subagent-driven-development) | タスクごとに独立した実装サブエージェント、仕様・品質レビューゲート、修正ループ、最終ブランチレビューで実装計画を実行するスキル。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/subagent-driven-development` |
| [実装計画作成スキル](skills/writing-plans) | 正確なファイルパス・インターフェース・TDD検証手順・セルフレビュー・実行引き継ぎを含む段階的な実装計画を作成するスキル。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/writing-plans` |
| [Superpowers ブレインストーミング設計](skills/brainstorming) | 実装前の要件整理・複数案比較・設計合意を構造化するワークフロー（ローカル視覚コンパニオン対応）。 | `MIT` | 330,752 | `PASS_WITH_NOTES` (2026-12-02) | `skills/brainstorming` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-debugging-testing"></a>
#### 🐛 デバッグ・テスト検証 (5)

_根本原因の調査、テスト駆動開発、不安定テストの切り分け、品質検証。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 診断](skills/diagnosing-superpowers) | セッションログを根拠付きで調査し、問題報告用のサマリー作成や機密情報のマスキング済みバンドル出力を支援する読み取り専用スキル。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/diagnosing-superpowers` |
| [テスト駆動開発 (TDD)](skills/test-driven-development) | Red-Green-Refactorサイクルに基づき、失敗テスト先行・実挙動アサーション・ミューテーション確認を徹底するTDDスキル。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/test-driven-development` |
| [完了前検証ゲート](skills/verification-before-completion) | タスク・テスト・ビルド・バグ修正の完了を主張する前に、最新の検証コマンド実行と全出力確認を義務付けるスキル。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/verification-before-completion` |
| [Superpowers 体系的デバッグ・根本原因調査](skills/systematic-debugging) | 4段階の根本原因調査メソッド（呼び出し追跡・多層防御・条件待機・テスト汚染二分探索）。 | `MIT` | 330,752 | `PASS` (2026-12-02) | `skills/systematic-debugging` |
| [Playwright Web アプリテストツールキット](skills/webapp-testing) | Playwright を用いてローカル Web アプリのサーバー起動・終了管理、DOM 検査、スクリーンショット取得、コンソールログ収集を行うテストスキル。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/webapp-testing` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-code-review-refactoring"></a>
#### 🔍 コードレビュー・リファクタリング (2)

_PRレビュー、安全なリファクタリング、性能改善、保守性向上。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [コードレビューの受領と検証](skills/receiving-code-review) | レビュー指摘を盲目的に適用せず、コードベースとの整合性・YAGNI・互換性を技術的に検証してから修正または反論するガイド。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/receiving-code-review` |
| [コードレビュー依頼とテンプレート](skills/requesting-code-review) | 実装完了やマージ前に専用の読み取り専用レビュアーサブエージェントへ正確な Git 差分範囲と要件を渡して品質検証するスキル。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/requesting-code-review` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-frontend-ui-design"></a>
#### 🎨 フロントエンド・UI開発 (10)

_Web/モバイルUI構築、デザインシステム、アクセシビリティ、プロトタイプ制作。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [フロントエンドデザイン指針](skills/frontend-design) | テンプレート感を排した独自の配色、タイポグラフィ、レイアウト設計と簡潔な UI コピーライティングを支援するフロントエンド設計ガイド。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/frontend-design` |
| [Theme Factory テーマ・スタイル適用スキル](skills/theme-factory) | 10 種類の厳選された配色・フォントテーマの適用やカスタムテーマ生成により、スライド・ドキュメント・HTML 成果物を統一感のあるデザインに仕上げます。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/theme-factory` |
| [Web アーティファクトビルダー（React + shadcn/ui）](skills/web-artifacts-builder) | React、TypeScript、Tailwind CSS、shadcn/ui を用いたマルチコンポーネント Web アプリを初期化し、単一 HTML ファイルへバンドルするスキル。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/web-artifacts-builder` |
| [React コンポジションパターン](skills/composition-patterns) | コンパウンドコンポーネント、Context 状態分離、React 19 API を扱うスケーラブルな React コンポーネント設計ガイド。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/composition-patterns` |
| [Vercel React ベストプラクティス](skills/react-best-practices) | ウォーターフォール解消、バンドル最適化、SSR/RSC、再レンダリング対策など 70 項目の React / Next.js 最適化ガイド。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/react-best-practices` |
| [React View Transitions ガイド](skills/react-view-transitions) | React の `<ViewTransition>`、`addTransitionType`、CSS レシピ、Next.js 連携を用いた View Transition API アニメーション実装ガイド。 | `NOASSERTION` | 35,322 | `PASS` (2026-12-02) | `skills/react-view-transitions` |
| [Web デザインガイドライン監査](skills/web-design-guidelines) | バンドル済みの Vercel Web Interface Guidelines に基づき、アクセシビリティ・フォーカス・フォーム・性能・i18n をレビューするスキル。 | `NOASSERTION` | 35,322 | `PASS` (2026-12-02) | `skills/web-design-guidelines` |
| [Hugging Face Gradio UI 開発](skills/huggingface-gradio) | Interface、Blocks、ChatInterface、カスタム HTML コンポーネント、ワークフロー、MCP サーバー対応のインタラクティブな Python Web UI と ML デモを構築します。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-gradio` |
| [Expo デザインシステム](skills/expo-design-system) | セマンティックトークン、タイポグラフィ、再利用可能なコンポーネント規約、ネイティブUIアンチパターン監査を用いてExpoアプリのデザインシステムを構築・維持します。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-design-system` |
| [Expo ネイティブUI](skills/expo-native-ui) | Apple HIGやMaterial 3に準拠し、セマンティックカラーやSF Symbols、ネイティブ操作部品、メディア、視覚効果を備えたExpo画面を構築します。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-native-ui` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-video-creation"></a>
#### 🎬 動画制作・編集 (14)

_AI動画生成、絵コンテ作成、FFmpeg編集、字幕処理、ショート動画制作。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Remotion ベストプラクティス](skills/remotion-best-practices) | Reactによる動画コンポジション作成、Studioプレビュー、字幕、地図アニメーション、マルチメディア処理、SaaSレンダリングを網羅するRemotion統合スキル。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-best-practices` |
| [Remotion 字幕・文字起こし](skills/remotion-captions) | Whisper WebGPUによる音声文字起こし、SRT取り込み、Studio編集可能な字幕表示・アニメーションを行う公式Remotionスキル。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-captions` |
| [Remotion プロジェクト作成](skills/remotion-create) | create-videoによる新規プロジェクト作成、Studio起動、コンポジション設計を行う公式Remotionスキル。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-create` |
| [Remotion ドキュメント検索](skills/remotion-docs) | Algolia検索とMarkdownページ取得で最新のRemotion公式ドキュメントを参照するスキル。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-docs` |
| [Remotion Elements管理](skills/remotion-elements) | 再利用可能な動画コンポーネントElementの検索、ライブラリ登録、プロジェクトへの導入を行う公式Remotionスキル。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-elements` |
| [Remotion インタラクティブ編集設計](skills/remotion-interactivity) | Interactiveスキーマやインラインスタイル、タイムライン構造を用いてRemotion Studioで編集可能な動画コードを書く公式スキル。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-interactivity` |
| [Remotion ライセンス案内](skills/remotion-license) | Remotionの公式ライセンス文書、FAQ、利用規約、価格ページを参照するための公式スキル。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-license` |
| [Remotion マップアニメーション](skills/remotion-maps) | 静止マップ、Mapbox、MapLibre、MapTiler、CesiumJS を用いて Remotion 動画内で決定論的な 2D・3D マップアニメーションを作成するガイドと再利用コンポーネント集。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-maps` |
| [Remotion マークアップ・アニメーション指針](skills/remotion-markup) | フレーム駆動アニメーション、メディア要素、エフェクト、音声・フォント設定、FFmpeg 連携など Remotion React マークアップのベストプラクティス集。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-markup` |
| [Remotion マルチメディア (Mediabunny)](skills/remotion-multimedia) | Mediabunny ライブラリを使用してブラウザ、Node.js、Bun 環境で音声の長さや動画の解像度・再生時間を取得するためのガイド。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-multimedia` |
| [Remotion レンダー & タイムライン書き出し](skills/remotion-render) | Remotion で動画・静止画・透過 ProRes/WebM 動画、および編集ソフト向け OpenTimelineIO (.otio) タイムラインを書き出すための手順ガイド。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-render` |
| [Remotion SaaS アプリ構築ガイド](skills/remotion-saas) | React フレームワーク、@remotion/player、Node.js SSR、AWS Lambda を用いて Remotion ベースの Web アプリや動画 SaaS を構築するための設計ガイド。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-saas` |
| [Remotion Studio プレビュー](skills/remotion-studio) | ブラウザやエディタ内ブラウザで Remotion Studio を起動し、ポート・ログ・多重起動フラグを用いて動画プレビューを確認するためのワークフロー指針。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-studio` |
| [Remotion アップグレード](skills/remotion-upgrade) | Remotion および @remotion/* 依存関係、関連パッケージ、ロックファイル、ローカルスキルを一貫してアップグレードします。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-upgrade` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-image-generation-design"></a>
#### 🖼️ 画像生成・ビジュアル素材 (5)

_AI画像生成、図解・SVG生成、画像加工、ブランドビジュアル制作。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [アルゴリズミック・アート (p5.js)](skills/algorithmic-art) | 計算美学の理念とシード制御された p5.js アルゴリズムを組み合わせ、パラメータ探索可能な単一 HTML ジェネレーティブアートを生成します。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/algorithmic-art` |
| [Anthropic ブランドガイドライン](skills/brand-guidelines) | ドキュメントや視覚成果物に Anthropic 公式カラーパレットと Poppins/Lora タイポグラフィ基準を適用するスタイルガイド。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/brand-guidelines` |
| [キャンバスデザイン](skills/canvas-design) | 視覚デザイン哲学と同梱の 81 個の OFL フォント資産を活用し、PNG・PDF 形式のオリジナルポスターやアート作品を制作します。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/canvas-design` |
| [Slack アニメーション GIF・絵文字クリエーター](skills/slack-gif-creator) | Pillow によるフレーム描画、イージング曲線、減色最適化、バリデーション機能を用いて Slack 向けのアニメーション GIF やカスタム絵文字を作成するスキル。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/slack-gif-creator` |
| [Expo マスコット設計・Rive アニメーション](skills/expo-mascot) | コンセプトシート、透過 WebP 素材、Rive リグと衣装バインド、React Native 組み込みまで Expo 用 2D マスコット制作を支援します。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-mascot` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-document-writing-publishing"></a>
#### 📝 ドキュメント作成・オフィス業務 (7)

_PDF/Word/PPT/Excel処理、技術文書作成、翻訳・ローカライズ、公開作業。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [ドキュメント共同執筆ワークフロー](skills/doc-coauthoring) | コンテキスト収集、反復ドラフト作成、読者テストの3段階で技術仕様書・PRD・提案書を共同執筆するための構造化ワークフロー。 | `NOASSERTION` | 203,366 | `PASS_WITH_NOTES` (2026-12-02) | `skills/doc-coauthoring` |
| [DOCX 文書作成・編集・検証](skills/docx) | OOXML XSD 検証、変更履歴の検査、コメント付与、LibreOffice 変換に対応した Word (.docx/.dotx) 作成・編集スキル。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/docx` |
| [社内コミュニケーション作成支援](skills/internal-comms) | 3P 週報、全社ニュースレター、社内 FAQ、一般アナウンスを作成するための社内広報フォーマット・執筆ガイド。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/internal-comms` |
| [PDF 処理・フォーム入力ガイド](skills/pdf) | Python と CLI ツールを用いて PDF の抽出、結合・分割、OCR、作成、入力可能/注釈フォーム記入を行う包括的スキル。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/pdf` |
| [PPTX プレゼンテーション作成・編集](skills/pptx) | pptxgenjs、OOXML スクリプト、LibreOffice レンダリングを用いて PowerPoint（.pptx/.potx）を作成・編集・検証・テキスト抽出するスキル。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/pptx` |
| [XLSX スプレッドシート作成・編集](skills/xlsx) | openpyxl、pandas、LibreOffice 数式再計算を用いて .xlsx/.xlsm/.csv スプレッドシートを作成・編集・検証します。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/xlsx` |
| [Writing Guidelines 文書レビュー](skills/writing-guidelines) | Vercel の writing-guidelines リポジトリから最新ルールを取得し、ドキュメントや文章の文体・表記準拠をレビューするスキル。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/writing-guidelines` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-data-analysis-visualization"></a>
#### 📊 データ分析・可視化 (2)

_データ探索、BIレポート、統計分析、インタラクティブグラフ生成。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Stripe BFCM ダッシュボード](skills/stripe-bfcm-dashboard) | Stripe MCPのAnalyticsとQuery Runs APIを使い、2026年BFCM期間の決済・顧客・継続収益ダッシュボードを構築します。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-bfcm-dashboard` |
| [Stripe BFCM 分析ダッシュボード](skills/stripe-stripe-bfcm-dashboard) | 接続された Stripe MCP アカウントから決済・顧客・MRR/ARR データを取得し、ブラックフライデー／サイバーマンデー向け分析ダッシュボードを生成します。 | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-stripe-bfcm-dashboard` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-database-storage"></a>
#### 🗄️ データベース・ストレージ (2)

_SQL/NoSQLデータベース、ベクトルDB、オブジェクトストレージ、クラウドドライブ。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Supabase 開発・運用ガイド](skills/supabase) | Postgres、Auth、RLS セキュリティ、Edge Functions、Storage、CLI マイグレーション、MCP 接続トラブルシューティングを網羅する公式 Supabase スキル。 | `MIT` | 3,178 | `PASS` (2026-12-02) | `skills/supabase` |
| [Supabase Postgres ベストプラクティス](skills/supabase-postgres-best-practices) | インデックス設計、接続プーリング、RLS、スキーマ設計、ロック制御、EXPLAIN 解析を網羅した Supabase 公式 PostgreSQL 最適化ガイド。 | `MIT` | 3,178 | `PASS` (2026-12-02) | `skills/supabase-postgres-best-practices` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-devops-cloud-infra"></a>
#### ☁️ DevOps・クラウド基盤 (8)

_コンテナ、Kubernetes、クラウド/エッジ基盤、監視、デプロイ自動化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Vercel デプロイガイド](skills/deploy-to-vercel) | Git 連携、Vercel CLI、または認証不要の一時プレビューデプロイでアプリを Vercel に公開するワークフロー。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/deploy-to-vercel` |
| [Vercel CLI（トークン認証）](skills/vercel-cli-with-tokens) | `VERCEL_TOKEN` を用いたトークン認証で Vercel CLI からデプロイ、環境変数、ドメイン、ログを管理するスキル。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/vercel-cli-with-tokens` |
| [Vercel Optimize（コスト・パフォーマンス監査）](skills/vercel-optimize) | Vercel CLI のメトリクスと静的スキャナーを用い、Next.js/SvelteKit/Nuxt/Astro アプリのコストと性能を監査するスキル。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/vercel-optimize` |
| [AWS コンテキスト検出（Hugging Face Cloud）](skills/hf-cloud-aws-context-discovery) | AWS や SageMaker タスク開始前に、ローカルの有効な AWS プロファイル・リージョン・アカウント ID・呼び出し元 ARN・SSO ロール制約を検出するスキル。 | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/hf-cloud-aws-context-discovery` |
| [SageMaker 用 Python 環境セットアップ](skills/hf-cloud-python-env-setup) | uv または venv を使って SageMaker / AWS 向けの隔離された Python 3.10–3.12 環境と最新の boto3・awscli を構築します。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-python-env-setup` |
| [SageMaker IAM 事前チェック](skills/hf-cloud-sagemaker-iam-preflight) | SageMaker デプロイ前に既存の実行ロールを検出・検証し、必要な場合のみ最小権限の IAM ロールを作成します。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-sagemaker-iam-preflight` |
| [EAS Hosting デプロイ](skills/eas-hosting) | Expo Web アプリと +api.ts ルートを EAS Hosting（Cloudflare Workers）へデプロイし、シークレットや独自ドメインを管理します。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-hosting` |
| [EAS ワークフロー](skills/eas-workflows) | Expo プロジェクト向けの EAS CI/CD ワークフロー YAML の作成・編集・検証を支援し、公式スキーマと構文ドキュメントを参照します。 | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/eas-workflows` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-git-project-management"></a>
#### 🌿 Git・プロジェクト管理 (2)

_GitHub/GitLab操作、Issue・タスク管理、リリース進行管理。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [開発ブランチの完了処理](skills/finishing-a-development-branch) | テスト通過を確認した上で、ローカルマージ・PR作成・保持の選択肢を提示し、安全なワークツリー後処理を行う Git ワークフロー。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/finishing-a-development-branch` |
| [Git Worktree 分離ワークスペース](skills/using-git-worktrees) | 既存のworktreeやサブモジュールを検出し、ネイティブツールまたはgit worktreeで作業環境を分離してベースラインテストを確認するスキル。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/using-git-worktrees` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-ai-ml-model-ops"></a>
#### 🤖 AI/ML・モデル運用 (13)

_モデルハブ、データセット管理、ファインチューニング、評価・推論API。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [SageMaker デプロイプランナー](skills/hf-cloud-sagemaker-deployment-planner) | リアルタイム・ゼロスケール・非同期など Amazon SageMaker の最適な推論構成を選択し、GPU クォータを確認してデプロイを計画します。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-sagemaker-deployment-planner` |
| [SageMaker 本番デフォルトデプロイ](skills/hf-cloud-sagemaker-production-defaults) | 自動スケーリングと CloudWatch アラーム付きのリアルタイム／ゼロスケール／非同期 SageMaker エンドポイントを構築・テスト・削除します。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-sagemaker-production-defaults` |
| [SageMaker 推論コンテナイメージ選定](skills/hf-cloud-serving-image-selection) | LLM・埋め込み・リランカー・画像生成向けに最適な AWS DLC イメージ URI、CUDA AMI、環境変数設定を選定・ミラーリングします。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-serving-image-selection` |
| [Hugging Face モデル VRAM 見積もり (hf-mem)](skills/hf-mem) | 重みをダウンロードせずに、Safetensors・GGUF・ONNX 形式の Hugging Face モデルの必要 GPU VRAM とマルチ GPU 適合性を推定します。 | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/hf-mem` |
| [Hugging Face ベストモデル検索](skills/huggingface-best) | 公式ベンチマークリーダーボード、パラメータ数、ライセンス、デバイスのメモリ制約をもとにタスク最適な Hugging Face モデルを検索・比較します。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-best` |
| [Hugging Face データセットビューア](skills/huggingface-datasets) | Dataset Viewer API を用いて Hugging Face データセットの検索・フィルタ・ページングや Parquet 取得を行い、データセットやトレースの作成・アップロードを支援します。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-datasets` |
| [Hugging Face LoRA Space ビルダー](skills/huggingface-lora-space-builder) | 画像・動画拡散パイプライン向けの Hugging Face LoRA モデルに合わせた ZeroGPU Gradio Space を設計・生成・公開・スモークテストします。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-lora-space-builder` |
| [Hugging Face Spaces 構築・運用](skills/huggingface-spaces) | ZeroGPU、永続バケット、Inference Providers を活用して Hugging Face Spaces 上の Gradio / Docker / Static アプリを作成・設定・デプロイ・デバッグします。 | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/huggingface-spaces` |
| [Hugging Face Trackio 実験トラッキング](skills/huggingface-trackio) | TrackioのPython APIとCLIでML学習メトリクスを記録・可視化し、診断アラート送信やHugging Face Spacesへのダッシュボード同期を行うスキル。 | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/huggingface-trackio` |
| [Hugging Face ビジョンモデル学習](skills/huggingface-vision-trainer) | TransformersとHugging Face JobsのクラウドGPUを使い、物体検出・画像分類・SAM/SAM2セグメンテーションモデルを学習・ファインチューニングします。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-vision-trainer` |
| [Hugging Face ZeroGPU 開発ガイド](skills/huggingface-zerogpu) | Hugging Face Spaces ZeroGPU上のGradio MLデモ向けに、@spaces.GPU、クォータ管理、Pickleプロセス分離、並行性、CUDAホイール制約を解説します。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-zerogpu` |
| [Transformers.js ML 推論ガイド](skills/transformers-js) | Transformers.jsを用いてブラウザやNode.js/Bun/Deno上でWebGPUまたはWASMによりNLP・画像・音声・マルチモーダルMLモデルを実行するスキル。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/transformers-js` |
| [TRL LLM ポストトレーニング](skills/trl-training) | Hugging Face TRLのPython APIやCLIを使い、SFT・DPO・GRPO・KTO・報酬モデル学習やvLLM連携によるLLMの事後学習を行うスキル。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/trl-training` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-agent-workflow-orchestration"></a>
#### work エージェントワークフロー・オーケストレーション (1)

_スキルルーティング規約、マルチハーネスツールマッピング、エージェント実行オーケストレーション。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers スキルルーティング規約](skills/using-superpowers) | 応答前のスキル優先確認と実行順序を定義し、Claude Code・Codex・Gemini CLI・Antigravity等へのツールマッピングを提供するスキル。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/using-superpowers` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-agent-skill-authoring"></a>
#### 🧩 Agent スキル作成・テスト (1)

_AI エージェント用スキルの設計・構造化・発見性最適化およびテスト手法。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers スキル作成ガイド](skills/writing-skills) | テスト駆動手法による AI エージェント用スキルの設計・構造化・発見性最適化・サブエージェント検証ガイド（Graphviz 描画スクリプト付き）。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/writing-skills` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-education-learning-guides"></a>
#### 🎓 教育・学習ガイド (1)

_製品オンボーディング、チュートリアル案内、コース推薦および学習リソース探索。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Claude Academy ガイド](skills/academy-guide) | Claude や関連製品の使い方を尋ねられた際、Anthropic 公式カタログから該当コース・チュートリアル・活用事例を推薦するスキル。 | `Apache-2.0` | 203,366 | `PASS_WITH_NOTES` (2026-12-02) | `skills/academy-guide` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-critical-thinking-verification"></a>
#### 🧐 批判的思考・事実確認 (1)

_事実確認プロンプト、前提条件の検証、推論チェックおよびAI出力の吟味。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [批判的検証ナッジ (Discernment Nudge)](skills/discernment-nudge) | 実質的な助言や分析の末尾に2〜3個の具体的な確認質問を添え、利用者が事実確認・前提検証・文脈不足に気づけるよう支援します。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/discernment-nudge` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-mcp-server-development"></a>
#### plug MCP サーバー開発 (1)

_Model Context Protocol (MCP) サーバーの設計、SDK 実装、スキーマ検証、評価ハーネス構築に関するスキル。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [MCP サーバー開発・評価ガイド](skills/mcp-builder) | TypeScript (v1/v2) や Python (FastMCP) で高品質な MCP サーバーを設計・実装・評価するための開発ガイドと評価ハーネス。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/mcp-builder` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-prompt-engineering-evals"></a>
#### spar プロンプト設計・評価 (1)

_AI エージェントおよびスキルの設計・ベンチマーク評価・プロンプト/トリガー最適化のためのツール群。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Agent Skill 作成・評価オプティマイザー](skills/skill-creator) | 構造化評価、ブラインド比較、HTML レビュービューア、トリガー説明チューニングを通じて Agent Skill を作成・ベンチマーク・継続改善するスキル。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/skill-creator` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-mobile-app-development"></a>
#### smar モバイルアプリ開発 (19)

_iOS、Android、React Native、Expo などのモバイルアプリ開発とパフォーマンス最適化。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [React Native & Expo ベストプラクティス](skills/react-native-skills) | FlashList 仮想化、Reanimated アニメーション、ネイティブナビゲーション、UI 最適化を扱う React Native / Expo ガイド。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/react-native-skills` |
| [EAS アプリストア公開](skills/eas-app-stores) | EAS を使って iOS/Android アプリをビルドし、TestFlight、App Store、Google Play へ提出します。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-app-stores` |
| [Expo Simulators (EAS Simulator)](skills/eas-simulator) | クラウド上のリモート iOS/Android シミュレータでアプリを実行・操作し、ブラウザプレビューや Fast Refresh で検証します。 | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/eas-simulator` |
| [EAS Update (OTA 更新)](skills/eas-update) | expo-updates と EAS CLI を用いて OTA JavaScript/アセット更新の設定・配信・テスト・デバッグを行います。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-update` |
| [EAS Update インサイト](skills/eas-update-insights) | 公開済み EAS Update の健全性（クラッシュ率、インストール数、ユニークユーザー数、ペイロードサイズ、OTA 比率）を確認します。 | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/eas-update-insights` |
| [Expo アニメーション](skills/expo-animation) | Reanimated、Gesture Handler、Expo Router、expo-haptics を用いて滑らかな React Native / Expo モバイルアニメーションを実装します。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-animation` |
| [Expo App Clip](skills/expo-app-clip) | Expo アプリに iOS App Clip ターゲットを追加し、AASA 設定、関連ドメイン、Smart App Banner、TestFlight 配布までを構成します。 | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/expo-app-clip` |
| [Expo ブラウンフィールド統合](skills/expo-brownfield) | 既存の iOS / Android ネイティブアプリへ Expo と React Native を組み込むための設計・実装ガイド（分離型 AAR/XCFramework・統合型対応）。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-brownfield` |
| [Expo データ取得・通信](skills/expo-data-fetching) | Expo アプリにおける fetch、React Query、認証トークン管理、オフライン対応、リクエストキャンセル、Expo Router ローダーの実装・デバッグを支援します。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-data-fetching` |
| [Expo 開発クライアント](skills/expo-dev-client) | 実機でのネイティブコード検証向けに、ローカルまたはEAS Build・TestFlight経由でExpo開発クライアントをビルド・配布します。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-dev-client` |
| [Expo DOM コンポーネント](skills/expo-dom) | Expoの 'use dom' ディレクティブを使い、ネイティブのWebViewとWeb上でReactのWebコードをそのまま動作させます。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-dom` |
| [Expo サンプル集](skills/expo-examples) | 公式 expo/examples の各種連携テンプレートを検索・参照して既存アプリへ安全に組み込み、または @expo/agent-cli で新規作成します。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-examples` |
| [Expo ネイティブモジュール](skills/expo-module) | Swift・Kotlin・TypeScriptを用いたExpo Modules APIでネイティブモジュールやビュー、ライフサイクルフック、Config Pluginを開発します。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-module` |
| [Expo 概要・タスクルーター](skills/expo-overview) | Expo および EAS タスクのエントリーポイント。SDK バージョン判定、共通セットアップ規則適用、適切な leaf スキルへの振り分けを行います。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-overview` |
| [Expo プロジェクト構成](skills/expo-project-structure) | 新規 Expo Router アプリ向けの推奨ディレクトリ構成ガイド。routes 専用の src/app、screens、components、サーバーコード分離を定義します。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-project-structure` |
| [Expo Router ナビゲーション](skills/expo-router) | Expo Router のファイルベースルーティング、NativeTabs、ネイティブ Stack、モーダル、フォームシート、ヘッダー検索バーの実装ガイドです。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-router` |
| [Expo UI (@expo/ui)](skills/expo-ui) | @expo/ui を用いた SwiftUI / Jetpack Compose ネイティブ UI 構築ガイド。ユニバーサルコンポーネントと型定義検査スクリプトを提供します。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-ui` |
| [Expo SDK アップグレード](skills/expo-upgrade) | Expo SDK のアップグレード、依存関係の修復、React 19 / React Compiler 対応、非推奨パッケージ移行のための手順ガイドです。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-upgrade` |
| [Web から Expo ネイティブ移行](skills/expo-web-to-native) | Next.js・Vite などの Web React アプリを段階的に Expo ネイティブ iOS/Android アプリへ移行・再設計する実践ガイドです。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-web-to-native` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-academic-research-papers"></a>
#### book 学術研究・論文 (1)

_学術論文の検索、arXiv・PDF・Markdown 閲覧、書誌メタデータ取得、研究文献ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Hugging Face 論文ページ連携](skills/huggingface-papers) | Hugging Face Paper Pages や arXiv の論文を Markdown で取得し、構造化メタデータや関連モデル・データセット・Space を検索・照会します。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-papers` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-monitoring-observability"></a>
#### acti 監視・オブザーバビリティ (1)

_アプリケーション性能監視（APM）、テレメトリ計測、メトリクス照会、エラー追跡、分散トレーシング。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [EAS Observe 監視・計測](skills/eas-observe) | expo-observe を導入し、EAS CLI で起動・画面遷移・イベント・エラー・ネットワークトレースを調査します。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-observe` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<a id="skills-payment-ecommerce"></a>
#### cred 決済・EC・課金基盤 (16)

_決済処理、請求・課金、チェックアウト、マーケットプレイス送金、KYC 本人確認、EC 収益ワークフロー。_

| 名称 | 概要 | ライセンス | Stars | セキュリティ監査 | ディレクトリ |
| --- | --- | --- | ---: | --- | --- |
| [Stripe Connect 構成レコメンド](skills/connect-recommend) | ビジネスモデルとコードベースを分析し、Stripe Connect のアカウント構成、課金パターン、負債責任、埋め込みコンポーネントを提案します。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/connect-recommend` |
| [Stripe Connect 本人確認要件照会](skills/connect-required-verification-information) | プラットフォーム国、アカウント国、事業形態、ケイパビリティ別に Stripe Connect のオンボーディング・KYC 必要情報を照会します。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/connect-required-verification-information` |
| [Metronome 従量課金・Stripe 連携ガイド](skills/metronome) | イベント取り込み、課金メトリクス、契約・レートカード、クレジット管理、Stripe 請求書同期まで Metronome の従量課金実装を支援します。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/metronome` |
| [Stripe Apps 開発ガイド](skills/stripe-apps) | Stripe Apps、Dashboard UI拡張、スクリプト拡張、バックエンド、Webhook、Secret Storeの設計と構築を支援します。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-apps` |
| [Stripe 実装ベストプラクティス](skills/stripe-best-practices) | Checkout、PaymentIntents、Connect v2、Billing、Metronome、Stripe Tax、Treasuryを網羅する公式設計・セキュリティ指針。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-best-practices` |
| [Stripe Connect 構成レコメンド](skills/stripe-connect-recommend) | 事業URLや説明、コードベースを基に最適な Stripe Connect v2 構成、課金パターン、手数料負担、埋め込みコンポーネントを提案します。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-connect-recommend` |
| [Stripe Connect 本人確認要件チェッカー](skills/stripe-connect-required-verification-information) | Stripe 公式ドキュメント API を参照し、国・事業形態・機能ごとの Connect アカウント KYC/KYB 提出要件を正確に解決します。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-connect-required-verification-information` |
| [Stripe ドキュメント検索](skills/stripe-docs) | Stripe CLIの `stripe docs` を使って、制限付きドキュメントを含むStripe公式文書やAPIリファレンスを端末から検索・閲覧します。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-docs` |
| [Stripe 実装プランナー](skills/stripe-implementation-planner) | ビジネスモデルや決済要件に基づき、`stripe tools plan` CLIやMCPで最適なStripe製品選定と連携構成を設計します。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-implementation-planner` |
| [Stripe & Metronome 従量課金ガイド](skills/stripe-metronome) | Metronome の従量課金設計、イベント取り込み、契約・レートカード、クレジット管理、Stripe 請求書連携の実装をガイドします。 | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-metronome` |
| [Stripe Pay 企業間送金](skills/stripe-pay) | `stripe pay` とStripe Directoryを用い、事前確認・ドライラン保護付きで他のStripe事業者へ送金や決済リンク取得を行います。 | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-pay` |
| [Stripe Apps & 拡張機能開発](skills/stripe-stripe-apps) | Stripe Apps、ダッシュボード UI 拡張、スクリプト拡張、カスタムワークフローアクション、認証・Secret Store の開発と公開を支援します。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-apps` |
| [Stripe 統合ベストプラクティス](skills/stripe-stripe-best-practices) | Checkout Sessions、PaymentIntents、Connect v2、Billing、Tax、Treasury、API キーや Webhook のセキュリティベストプラクティスを案内します。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-best-practices` |
| [Stripe ドキュメント検索](skills/stripe-stripe-docs) | 公式 Stripe CLI を使って Stripe ドキュメント、API リファレンス、限定ドキュメントをターミナルから検索・閲覧するスキル。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-docs` |
| [Stripe 実装プランナー](skills/stripe-stripe-implementation-planner) | ビジネスモデルや決済要件に基づき、Stripe CLI の `stripe tools plan` を用いて最適な Stripe 製品構成と導入設計を立案するスキル。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-implementation-planner` |
| [Stripe Pay 送金ワークフロー](skills/stripe-stripe-pay) | 公式 Stripe CLI（`stripe directory` / `stripe pay`）を使い、事前確認とドライランを徹底した上で他の Stripe 事業者へ送金するスキル。 | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-stripe-pay` |

[↑ Agent Skills カテゴリ一覧へ戻る](#catalog-skills)

<details>
<summary>その他の登録済み細分類（未収録 6 件 — クリックで表示・推薦）</summary>

新規エントリーは監査完了後に該当サブカテゴリへ自動追加されます。該当分類がない場合は `catalog/categories.json` に新しい細分類を作成できます（[Issue で推薦](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)）。

- 🌐 **ブラウザ自動化** (`browser-automation`) — ブラウザ操作、アクセシビリティツリー解析、フォーム操作、E2E自動化。
- 🔎 **Web検索・スクレイピング** (`web-search-scraping`) — Web検索、Markdown抽出、サイトクロール、構造化データ収集。
- 🎙️ **音声・オーディオ・音楽** (`audio-speech-music`) — 音声文字起こし、音声合成（TTS）、ポッドキャスト編集、音響処理。
- 📚 **ナレッジベース・チーム連携** (`knowledge-base-notes`) — Wiki、ノート管理、カレンダー・メール、チャット連携などの協業ツール。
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
<summary>その他の登録済み細分類（未収録 26 件 — クリックで表示・推薦）</summary>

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
- work **エージェントワークフロー・オーケストレーション** (`agent-workflow-orchestration`) — スキルルーティング規約、マルチハーネスツールマッピング、エージェント実行オーケストレーション。
- 🧩 **Agent スキル作成・テスト** (`agent-skill-authoring`) — AI エージェント用スキルの設計・構造化・発見性最適化およびテスト手法。
- 🎓 **教育・学習ガイド** (`education-learning-guides`) — 製品オンボーディング、チュートリアル案内、コース推薦および学習リソース探索。
- 🧐 **批判的思考・事実確認** (`critical-thinking-verification`) — 事実確認プロンプト、前提条件の検証、推論チェックおよびAI出力の吟味。
- plug **MCP サーバー開発** (`mcp-server-development`) — Model Context Protocol (MCP) サーバーの設計、SDK 実装、スキーマ検証、評価ハーネス構築に関するスキル。
- spar **プロンプト設計・評価** (`prompt-engineering-evals`) — AI エージェントおよびスキルの設計・ベンチマーク評価・プロンプト/トリガー最適化のためのツール群。
- smar **モバイルアプリ開発** (`mobile-app-development`) — iOS、Android、React Native、Expo などのモバイルアプリ開発とパフォーマンス最適化。
- book **学術研究・論文** (`academic-research-papers`) — 学術論文の検索、arXiv・PDF・Markdown 閲覧、書誌メタデータ取得、研究文献ワークフロー。
- acti **監視・オブザーバビリティ** (`monitoring-observability`) — アプリケーション性能監視（APM）、テレメトリ計測、メトリクス照会、エラー追跡、分散トレーシング。
- cred **決済・EC・課金基盤** (`payment-ecommerce`) — 決済処理、請求・課金、チェックアウト、マーケットプレイス送金、KYC 本人確認、EC 収益ワークフロー。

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
