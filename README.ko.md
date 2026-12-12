<div align="center">

<p align="center">
  <a href="https://iteracompute.com/ko/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/iteracompute-wordmark-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/brand/iteracompute-wordmark-light.svg">
      <img alt="IteraCompute" src="assets/brand/iteracompute-wordmark-light.svg" width="260">
    </picture>
  </a>
</p>

# 🛡️ Agent Skills & MCP 보안 허브

**매일 선별 · 2단계 보안 감사 · 700+ SHA-256 검증 AI Agent Skills & MCP 서버 디렉터리**

🌐 [English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어**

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

**실시간 수록 현황**: 보안 감사 완료 Skills `443`개 · MCP Servers `276`개 · 활성 세부 카테고리 `82`개 (전체 등록 `84`개 · 자동 확장 지원)
<!-- CATALOG:STATS:END -->

[⚡ 30초 빠른 시작](#quick-start) · [📦 스타터 팩](#starter-packs) · [🚨 차단된 위협](SECURITY_FINDINGS.md) · [🍴 팀용 Fork](#fork-template) · [Agent Skills](#catalog-skills) · [MCP Servers](#catalog-mcps) · [IteraCompute](https://github.com/IteraCompute/.github/blob/main/profile/README.ko.md)

</div>

---

<a id="quick-start"></a>
## ⚡ 30초 빠른 시작

**Claude Code, Cursor, Codex, Antigravity, Windsurf**에 SHA-256 검증을 거쳐 즉시 설치할 수 있습니다:

```bash
# 1. 클론 없이 감사 완료된 단일 Skill 즉시 설치
npx skills add IteraCompute/agent-skills-mcp --skill planning-with-files

# 2. 무의존성 로컬 CLI로 검색·SHA-256 검증 설치·번들 일괄 적용
git clone --depth 1 https://github.com/IteraCompute/agent-skills-mcp.git && cd agent-skills-mcp
python -X utf8 scripts/hub.py search mermaid
python -X utf8 scripts/hub.py install-bundle fullstack-engineer --client claude
python -X utf8 scripts/hub.py print-mcp context7-mcp playwright-mcp mcp-mermaid

# 3. 외부 Skill / MCP 저장소를 설치 전에 무료 로컬 보안 스캔
python -X utf8 scripts/security_preflight.py /path/to/any-skill-or-mcp-repo
```

---

<a id="starter-packs"></a>
## 📦 역할별 스타터 팩 ([`catalog/bundles.json`](catalog/bundles.json))

| 스타터 팩 | 포함된 Skills (SHA-256 검증) | 포함된 MCP (버전 고정) | 설치 명령어 |
| --- | --- | --- | --- |
| 🏗️ **풀스택 엔지니어링** | `brainstorming`, `writing-plans`, `test-driven-development`, `systematic-debugging`, `ponytail`, `planning-with-files` | `context7-mcp`, `playwright-mcp`, `github-mcp-server` | `python -X utf8 scripts/hub.py install-bundle fullstack-engineer --client claude` |
| 🎨 **프론트엔드·시각화** | `frontend-ui-engineering`, `accessibility-engineering`, `animate`, `stack-diagram`, `drawio-skill` | `mcp-mermaid`, `shadcn-ui-mcp-server`, `chrome-devtools-mcp` | `python -X utf8 scripts/hub.py install-bundle frontend-design-craft --client cursor` |
| 🎬 **영상·모션·3D 제작** | `claude-motion-design`, `diagram-design` | `claude-video-vision`, `ffmpeg-skill`, `rust-blender-mcp` | `python -X utf8 scripts/hub.py install-bundle video-3d-creator --client claude` |
| 📊 **데이터·SQL·리서치** | `sql-queries`, `database-optimizer`, `ab-test-analysis`, `translate-book` | `dbhub-mcp`, `mcp-server-chart`, `tavily-mcp` | `python -X utf8 scripts/hub.py install-bundle data-db-research --client claude` |
| 🛡️ **보안 감사·관측성** | `code-review-and-quality`, `blast-radius`, `observability-and-instrumentation`, `offensive-k8s-attacks` | `cve-mcp-server`, `grafana-mcp`, `sonarqube-mcp-server` | `python -X utf8 scripts/hub.py install-bundle security-ops-audit --client claude` |

---

<a id="fork-template"></a>
## 🍴 Fork 활용 가이드 (팀 전용 화이트리스트 & 무료 보안 감사 PR)

- **🏢 팀 / 기업 전용 레지스트리**: 저장소를 Fork한 뒤 [`profiles/team-allowlist.example.json`](profiles/team-allowlist.example.json)을 수정하고 `scripts/validate_repo.py`로 검증해 사내 표준 레지스트리로 운영하세요.
- **🚨 115건의 실제 위협 차단 기록**: 미공개 텔레메트리, 시작 시 원격 툴 주입, `curl | sh` 등 실제 차단 근거를 [`SECURITY_FINDINGS.md`](SECURITY_FINDINGS.md)에 공개합니다.
- **🤝 내 Skill / MCP PR 제출**: Fork 후 `python -X utf8 scripts/hub.py new-entry --kind skill --slug <name> --category <cat>`로 스캐폴딩하고 PR을 열면 무료 라인별 보안 감사와 4개 언어 등재를 받을 수 있습니다.

---

<a id="catalog-skills"></a>
## 1. Agent Skills (세부 분야별)

<!-- CATALOG:SKILLS:START -->
**세부 분야 바로가기 (클릭하여 이동):**

[📢 소셜 미디어 및 콘텐츠 배포 (`35`)](#skills-social-media-marketing) · [📝 문서 작성 및 퍼블리싱 (`28`)](#skills-document-writing-publishing) · [🛡️ 보안 스캔 및 컴플라이언스 감사 (`26`)](#skills-security-compliance-audit) · [🎨 프론트엔드 및 UI 엔지니어링 (`25`)](#skills-frontend-ui-design) · [📱 모바일 앱 개발 (`23`)](#skills-mobile-app-development) · [🏗️ 아키텍처 설계 및 기획 (`21`)](#skills-architecture-planning) · [💳 결제 및 전자상거래 (`17`)](#skills-payment-ecommerce) · [🎬 영상 제작 및 편집 (`16`)](#skills-video-creation) · [🐛 디버깅 및 테스트 검증 (`15`)](#skills-debugging-testing) · [🔍 코드 리뷰 및 리팩토링 (`14`)](#skills-code-review-refactoring) · [🤖 AI/ML 및 모델 운영 (`14`)](#skills-ai-ml-model-ops) · [🔎 웹 검색 및 스크래핑 (`13`)](#skills-web-search-scraping) · [📚 지식 베이스 및 협업 (`13`)](#skills-knowledge-base-notes) · [🧩 에이전트 스킬 작성 및 테스트 (`13`)](#skills-agent-skill-authoring) · [☁️ DevOps 및 클라우드 인프라 (`12`)](#skills-devops-cloud-infra) · [📈 금융 리서치 및 시장 분석 (`12`)](#skills-finance-research-quant) · [🔁 에이전트 워크플로우 및 오케스트레이션 (`12`)](#skills-agent-workflow-orchestration) · [📣 디지털 마케팅 및 유료 광고 (`12`)](#skills-digital-marketing-ads) · [🧭 SEO·AI 검색 및 앱스토어 최적화 (`11`)](#skills-seo-search-marketing) · [🚀 마케팅 및 그로스 (`9`)](#skills-marketing-growth) · [⚔️ 모의해킹 및 레드팀 (`8`)](#skills-penetration-testing) · [✍️ 창작 및 소설 집필 (`8`)](#skills-creative-writing-fiction) · [🌐 브라우저 자동화 (`7`)](#skills-browser-automation) · [🖼️ 이미지 생성 및 비주얼 에셋 (`7`)](#skills-image-generation-design) · [🎯 제품 관리 및 전략 (`7`)](#skills-product-management) · [🗄️ 데이터베이스 및 스토리지 (`6`)](#skills-database-storage) · [🌿 Git 및 프로젝트 관리 (`6`)](#skills-git-project-management) · [📊 데이터 분석 및 시각화 (`5`)](#skills-data-analysis-visualization) · [🧭 프로덕트 관리 및 디스커버리 (`5`)](#skills-product-management-discovery) · [💡 스타트업 전략 및 사업 검증 (`5`)](#skills-startup-business-validation) · [⚙️ 백엔드 및 API 개발 (`4`)](#skills-backend-api-development) · [🧐 비판적 사고 및 사실 검증 (`3`)](#skills-critical-thinking-verification) · [📡 모니터링 및 관측성 (`3`)](#skills-monitoring-observability) · [🏷️ 제품 포지셔닝·브랜딩·출시 (`3`)](#skills-product-marketing-launch) · [💼 비즈니스 전략 및 운영 (`3`)](#skills-business-strategy-ops) · [📐 기술 다이어그램 및 아키텍처 시각화 (`3`)](#skills-diagramming-technical-visuals) · [🎓 교육 및 학습 가이드 (`2`)](#skills-education-learning-guides) · [✨ 프롬프트 엔지니어링 및 평가 (`2`)](#skills-prompt-engineering-evals) · [📈 마케팅 및 프로덕트 분석 (`2`)](#skills-marketing-analytics) · [🔌 MCP 서버 개발 (`1`)](#skills-mcp-server-development) · [📑 학술 연구 및 논문 (`1`)](#skills-academic-research-papers) · [✅ 개인 생산성 및 집중 (`1`)](#skills-personal-productivity) · [🖥️ OS 및 시스템 유틸리티 (`1`)](#skills-os-system-utilities) · [⌨️ CLI 및 터미널 도구 개발 (`1`)](#skills-cli-terminal-tooling) · [⚡ 시스템 프로그래밍 (`1`)](#skills-systems-programming) · [🎒 진학·커리어 자문 (`1`)](#skills-career-education-advising) · [🧠 에이전트 메모리 및 지식 그래프 (`1`)](#skills-agent-memory-context) · [🔬 리버스 엔지니어링 및 바이너리 분석 (`1`)](#skills-reverse-engineering) · [🎮 게임 개발 및 3D 엔진 (`1`)](#skills-game-development) · [🛰️ OSINT 및 글로벌 인텔리전스 (`1`)](#skills-osint-global-intelligence) · [📖 도서 및 장문 문서 번역 (`1`)](#skills-book-document-translation) · [🪞 멘탈 모델 및 인지 증류 (`1`)](#skills-mental-models-perspectives)

<a id="skills-architecture-planning"></a>
#### 🏗️ 아키텍처 설계 및 기획 (21)

_요구사항 정리, 브레인스토밍, 시스템 설계 및 구현 계획 수립._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [병렬 에이전트 작업 분배](skills/dispatching-parallel-agents) | 공유 상태나 순차 의존성이 없는 독립 작업들을 격리된 컨텍스트의 병렬 서브에이전트에 위임하는 워크플로 가이드입니다. | `MIT` | 330,792 | [`PASS`](skills/dispatching-parallel-agents/AUDIT.md) (2026-12-02) |
| [구현 계획 인라인 실행](skills/executing-plans) | 단일 세션에서 구현 계획을 작업별로 순차 실행하며 TDD 검증, 진행 원장 기록, 최종 리뷰를 수행하는 스킬과 보조 스크립트입니다. | `MIT` | 330,792 | [`PASS_WITH_NOTES`](skills/executing-plans/AUDIT.md) (2026-12-02) |
| [서브에이전트 기반 개발](skills/subagent-driven-development) | 작업별 독립 구현 서브에이전트, 명세·품질 리뷰 게이트, 수정 루프, 최종 브랜치 리뷰를 통해 구현 계획을 실행하는 스킬입니다. | `MIT` | 330,792 | [`PASS`](skills/subagent-driven-development/AUDIT.md) (2026-12-02) |
| [구현 계획 작성 스킬](skills/writing-plans) | 정확한 파일 경로, 인터페이스, TDD 검증 단계, 자체 점검 및 실행 인계를 포함한 체계적인 구현 계획을 작성하는 스킬입니다. | `MIT` | 330,792 | [`PASS`](skills/writing-plans/AUDIT.md) (2026-12-02) |
| [Superpowers 브레인스토밍 설계](skills/brainstorming) | 구현 전 요구사항 정리·대안 비교·설계 문서 합의를 구조화하는 워크플로우(로컬 시각 컴패니언 지원). | `MIT` | 330,752 | [`PASS_WITH_NOTES`](skills/brainstorming/AUDIT.md) (2026-12-02) |
| [Interview Me (요구사항 명확화 인터뷰)](skills/interview-me) | 기획·구현 전에 한 번에 한 질문씩 가설을 붙여 인터뷰하여 실제 의도와 제약·범위 외 항목을 도출하고 명시적 합의를 이끌어내는 스킬. | `MIT` | 122,658 | [`PASS`](skills/interview-me/AUDIT.md) (2026-12-05) |
| [아이디어 구체화 및 수렴](skills/idea-refine) | 구조화된 발산·수렴 사고를 통해 모호한 아이디어를 HMW 문제 정의, 숨은 가정 검증, MVP 범위 및 Not-Doing 목록이 담긴 원페이저로 다듬는 스킬. | `MIT` | 122,455 | [`PASS`](skills/idea-refine/AUDIT.md) (2026-12-04) |
| [API 및 인터페이스 설계](skills/api-and-interface-design) | 계약 우선 스키마, 경계 검증, 일관된 오류 규약 및 원자적 멱등성 키를 통해 안정적인 REST/GraphQL/TS 인터페이스를 설계합니다. | `MIT` | 121,920 | [`PASS`](skills/api-and-interface-design/AUDIT.md) (2026-12-02) |
| [지원 중단 및 마이그레이션](skills/deprecation-and-migration) | 안전한 코드 폐기, 스트랭글러/어댑터 패턴, 피처 플래그 및 무중단 Expand/Contract 데이터베이스 스키마 마이그레이션 전략을 안내합니다. | `MIT` | 121,920 | [`PASS`](skills/deprecation-and-migration/AUDIT.md) (2026-12-02) |
| [백엔드 아키텍처 패턴 (Clean / DDD)](skills/architecture-patterns) | 클린 아키텍처, 헥사고날 포트/어댑터, 도메인 주도 설계(DDD) 패턴을 Python 예제로 안내하는 설계 스킬입니다. | `MIT` | 43,128 | [`PASS`](skills/architecture-patterns/AUDIT.md) (2026-12-02) |
| [EGM Brainstorm](skills/egm-brainstorm) | 대화형 요구사항 구체화와 7개 Goldfish 서브에이전트의 다각도 리뷰로 concepts_brief.md 초안을 작성합니다. | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-brainstorm/AUDIT.md) (2026-12-02) |
| [EGM Draft](skills/egm-draft) | 명확한 아키텍처 선택 게이트와 사전 브리프 정합성 검증을 거쳐 기술 설계 문서를 섹션별로 작성합니다. | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-draft/AUDIT.md) (2026-12-02) |
| [EGM-Lite 빠른 반복 프로토콜](skills/egm-lite) | 소규모 사양 수정, 코드 리팩토링 및 버그 수정을 위해 격리된 서브에이전트 리뷰를 포함한 경량 5단계 프로토콜을 실행합니다. | `Apache-2.0` | 24,448 | [`PASS`](skills/egm-lite/AUDIT.md) (2026-12-02) |
| [EGM Goldfish 리뷰 해결](skills/egm-resolve) | Goldfish 리뷰어의 지적 사항을 CONTEST, ESCALATE, PROPOSE FIX, DECLINE으로 분류하고 대화형 게이트를 통해 승인된 수정을 적용합니다. | `Apache-2.0` | 24,448 | [`PASS`](skills/egm-resolve/AUDIT.md) (2026-12-02) |
| [EGM 설계 리뷰](skills/egm-review) | Zoom Out, 이해도 테스트, 설계 비평, 중간 Zoom Out, 구현 준비도 점검의 5단계 EGM Goldfish 설계 리뷰 파이프라인을 실행합니다. | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-review/AUDIT.md) (2026-12-02) |
| [API 디자이너](skills/api-designer) | OpenAPI 3.1 명세, 리소스 모델링, 버전 관리, 페이지네이션, RFC 7807 오류 처리를 포함해 REST 및 GraphQL API를 설계합니다. | `MIT` | 12,575 | [`PASS`](skills/api-designer/AUDIT.md) (2026-12-02) |
| [아키텍처 디자이너](skills/architecture-designer) | 확장 가능한 시스템 아키텍처 설계, 아키텍처 결정 기록(ADR) 작성, 기술 트레이드오프 평가 및 분산 컴포넌트 계획을 지원합니다. | `MIT` | 12,575 | [`PASS`](skills/architecture-designer/AUDIT.md) (2026-12-02) |
| [Replica 아키텍처 설계 스킬](skills/replica-architect) | 앱 분석 결과를 바탕으로 기술 스택, RLS 기반 PostgreSQL 스키마, API 라우트 표, 예외 케이스 및 수직 슬라이스 구현 순서를 설계하는 스킬입니다. | `MIT` | 11,165 | [`PASS`](skills/replica-architect/AUDIT.md) (2026-12-02) |
| [Replica Recon (앱 구조 분석)](skills/replica-recon) | 공개 페이지와 사용자 화면을 바탕으로 화면 목록, 사용자 흐름, UI 컴포넌트, 추정 데이터 모델 및 기능 매트릭스를 정리하는 클린룸 분석 스킬. | `MIT` | 11,165 | [`PASS`](skills/replica-recon/AUDIT.md) (2026-12-02) |
| [Think (아키텍처 및 구현 계획)](skills/think) | 막연한 아이디어를 코딩 전 의사결정이 완료된 아키텍처·구현 계획으로 구체화합니다. 가치 평가, 트리아지, 핸드오프 설계를 지원하며 승인 전 임의 수정을 방지합니다. | `MIT` | 7,672 | [`PASS`](skills/think/AUDIT.md) (2026-12-02) |
| [아키텍처 설계](skills/architect) | 구현 전 영향 시스템을 추적하고 두 가지 타입·모듈 구조를 스케치해 단일 소유자 상태 모델을 선택하도록 돕는 설계 스킬입니다. | `MIT` | 5,673 | [`PASS`](skills/architect/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-debugging-testing"></a>
#### 🐛 디버깅 및 테스트 검증 (15)

_근본 원인 분석, 테스트 주도 개발, 불안정 테스트 추적 및 품질 검증._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Superpowers 진단](skills/diagnosing-superpowers) | 세션 기록을 근거 기반으로 분석해 버그 리포트 작성 및 민감 정보 마스킹 진단 번들 내보내기를 지원하는 읽기 전용 스킬입니다. | `MIT` | 330,792 | [`PASS`](skills/diagnosing-superpowers/AUDIT.md) (2026-12-02) |
| [테스트 주도 개발 (TDD)](skills/test-driven-development) | 실패하는 테스트 우선 작성, 실제 동작 검증, 변이 점검을 포함한 엄격한 Red-Green-Refactor TDD 워크플로우를 적용하는 스킬입니다. | `MIT` | 330,792 | [`PASS`](skills/test-driven-development/AUDIT.md) (2026-12-02) |
| [완료 전 검증 게이트](skills/verification-before-completion) | 작업, 테스트, 빌드 또는 버그 수정 완료를 보고하기 전에 최신 검증 명령 실행과 전체 출력 확인을 요구하는 스킬입니다. | `MIT` | 330,792 | [`PASS`](skills/verification-before-completion/AUDIT.md) (2026-12-02) |
| [Superpowers 체계적 디버깅 및 근본 원인 분석](skills/systematic-debugging) | 호출 추적·다층 방어·조건 기반 대기·테스트 오염 이분 탐색을 포함한 4단계 디버깅 방법론. | `MIT` | 330,752 | [`PASS`](skills/systematic-debugging/AUDIT.md) (2026-12-02) |
| [Playwright 웹 앱 테스팅 툴킷](skills/webapp-testing) | Playwright로 로컬 웹 앱의 서버 수명 주기 관리, DOM 검사, 스크린샷 캡처 및 브라우저 콘솔 로그 수집을 자동화해 테스트·디버깅합니다. | `Apache-2.0` | 203,366 | [`PASS`](skills/webapp-testing/AUDIT.md) (2026-12-02) |
| [제약 주도 개발](skills/constraint-driven-development) | CONSTRAINTS.md에 프로젝트 품질 기준을 명문화하고, diff 기반 가드와 Semgrep/axe 게이트 스크립트로 기준 약화를 차단합니다. | `MIT` | 121,920 | [`PASS_WITH_NOTES`](skills/constraint-driven-development/AUDIT.md) (2026-12-02) |
| [디버깅 및 오류 복구](skills/debugging-and-error-recovery) | 재현, git bisect 위치 추적, 최소 재현 사례, 회귀 테스트 및 신뢰할 수 없는 오류 출력의 안전한 처리를 다루는 체계적 근본 원인 디버깅 가이드입니다. | `MIT` | 121,920 | [`PASS`](skills/debugging-and-error-recovery/AUDIT.md) (2026-12-02) |
| [병렬 디버깅 및 근본 원인 중재](skills/parallel-debugging) | 경쟁 가설 분석(ACH), 병렬 조사 템플릿, 파일:라인 근거 수집 및 근본 원인 중재 프로토콜로 복합 버그를 디버깅합니다. | `MIT` | 43,128 | [`PASS`](skills/parallel-debugging/AUDIT.md) (2026-12-02) |
| [스크린 리더 테스팅](skills/screen-reader-testing) | VoiceOver, NVDA, JAWS, TalkBack을 활용한 웹 접근성 검증을 위해 ARIA 테스트 시나리오, 단축키 및 QA 체크리스트를 제공합니다. | `MIT` | 43,128 | [`PASS`](skills/screen-reader-testing/AUDIT.md) (2026-12-02) |
| [더미 데이터셋 생성기](skills/dummy-dataset) | 사용자 지정 컬럼과 비즈니스 제약 조건을 반영해 테스트 및 데모용 현실적인 더미 데이터(CSV, JSON, SQL, Python 스크립트)를 생성합니다. | `MIT` | 28,445 | [`PASS`](skills/dummy-dataset/AUDIT.md) (2026-12-02) |
| [Replica Diff (기능 패리티·레이아웃 비교)](skills/replica-diff) | CSV 기능 매트릭스 기반 패리티 점수와 색상 변경을 배제한 엣지 밀도 스크린샷 레이아웃 비교 도구로 완성도를 검증합니다. | `MIT` | 11,165 | [`PASS`](skills/replica-diff/AUDIT.md) (2026-12-02) |
| [Replica Test (E2E·QA 테스트)](skills/replica-test) | 구현된 클론 앱을 대상으로 테스트 계획, Playwright 및 axe-core 기반 E2E 테스트, 심각도별 버그 리포트를 작성하는 QA 스킬. | `MIT` | 11,165 | [`PASS`](skills/replica-test/AUDIT.md) (2026-12-02) |
| [Hunt 근본 원인 디버깅](skills/hunt) | 코드 수정 전 소스 추적, 결정론적 재현, 격리된 git bisect, 유사 패턴 전수 조사 및 회귀 테스트로 근본 원인을 규명합니다. | `MIT` | 7,672 | [`PASS`](skills/hunt/AUDIT.md) (2026-12-02) |
| [Hunt 근본 원인 디버깅](skills/tw93-hunt) | 수정 전 한 문장 가설 수립, git bisect 워크트리 보호, 런타임 증거 검증 및 유사 결함 일괄 점검을 수행하는 체계적 디버깅 스킬입니다. | `MIT` | 7,672 | [`PASS`](skills/tw93-hunt/AUDIT.md) (2026-12-02) |
| [이슈 재현 및 수정 워크플로우](skills/reproduce-and-fix-issues) | 앱 제어 어댑터를 통해 Slack 버그 리포트를 실제 UI로 이중 재현하고, 기존 수정 검증 및 전후 증빙 기반의 드래프트 PR을 생성하는 스킬입니다. | `MIT` | 5,673 | [`PASS`](skills/reproduce-and-fix-issues/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-code-review-refactoring"></a>
#### 🔍 코드 리뷰 및 리팩토링 (14)

_PR 리뷰, 구조 리팩토링, 성능 최적화 및 유지보수성 개선._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [코드 리뷰 수용 및 검증](skills/receiving-code-review) | 코드 리뷰 피드백을 맹목적으로 수용하지 않고 코드베이스 사실 확인과 YAGNI 점검을 거쳐 기술적으로 대응하는 워크플로입니다. | `MIT` | 330,792 | [`PASS`](skills/receiving-code-review/AUDIT.md) (2026-12-02) |
| [코드 리뷰 요청 및 템플릿](skills/requesting-code-review) | 작업 완료나 병합 전에 읽기 전용 리뷰어 서브에이전트에게 정확한 Git 범위와 요구사항을 전달해 코드 품질을 검증하는 스킬입니다. | `MIT` | 330,792 | [`PASS`](skills/requesting-code-review/AUDIT.md) (2026-12-02) |
| [Ponytail (YAGNI·최소 변경 모드)](skills/ponytail) | 불필요한 추상화와 코드 비대화를 배제하고 가장 간결하고 안전한 최소 변경으로 문제를 해결하도록 이끄는 코딩·리팩토링 스킬. | `MIT` | 204,896 | [`PASS`](skills/ponytail/AUDIT.md) (2026-12-05) |
| [성능 최적화](skills/performance-optimization) | 측정 우선 애플리케이션 성능 최적화 워크플로로 Core Web Vitals, TTFB 진단, SQL 실행 계획, 커넥션 풀, 캐싱 전략 및 회귀 방지를 다룹니다. | `MIT` | 123,080 | [`PASS`](skills/performance-optimization/AUDIT.md) (2026-12-07) |
| [코드 리뷰 및 품질 관리](skills/code-review-and-quality) | 정확성, 가독성, 아키텍처, 보안, 성능의 5가지 축과 의존성 보안 기준을 바탕으로 체계적인 코드 리뷰를 수행합니다. | `MIT` | 121,920 | [`PASS`](skills/code-review-and-quality/AUDIT.md) (2026-12-02) |
| [코드 단순화](skills/code-simplification) | 기존 동작과 테스트를 그대로 유지하면서 프로젝트 규칙에 따라 복잡한 코드를 단계적으로 정리하고 단순화합니다. | `MIT` | 121,920 | [`PASS`](skills/code-simplification/AUDIT.md) (2026-12-02) |
| [다중 리뷰어 코드 리뷰 패턴](skills/multi-reviewer-patterns) | 차원별 체크리스트, 중복 지적 병합, 심각도 보정 및 통합 리포트 템플릿으로 병렬 다차원 코드 리뷰를 조율합니다. | `MIT` | 43,128 | [`PASS`](skills/multi-reviewer-patterns/AUDIT.md) (2026-12-02) |
| [EGM 드리프트 리포트](skills/egm-drift-report) | 설계 문서 또는 README와 소스 코드 간의 불일치를 탐지하여 실행 가능한 {YYYY-MM-DD}_DRIFT_REPORT.md 보고서를 생성합니다. | `Apache-2.0` | 24,448 | [`PASS`](skills/egm-drift-report/AUDIT.md) (2026-12-02) |
| [코드 리뷰어](skills/code-reviewer) | 스펙 준수, 버그, OWASP 보안 위험, N+1 쿼리를 다루는 구조화된 PR 및 코드 리뷰를 수행합니다. | `MIT` | 12,575 | [`PASS`](skills/code-reviewer/AUDIT.md) (2026-12-02) |
| [Check 코드 리뷰 및 릴리스 검증](skills/check) | 코드 diff와 PR 리뷰, 프로젝트 품질 스코어카드 감사, 릴리스 게이트 및 배포 준비 상태를 검증합니다. | `MIT` | 7,672 | [`PASS`](skills/check/AUDIT.md) (2026-12-02) |
| [Check (코드 리뷰 및 릴리스 검증)](skills/tw93-check) | 코드 변경분·PR 리뷰, 이슈 트리아지, Release Gate 2.0 기반 배포 준비 점검 및 프로젝트 품질 감사를 수행하며, 읽기 전용 감사 스크립트를 포함합니다. | `MIT` | 7,672 | [`PASS`](skills/tw93-check/AUDIT.md) (2026-12-02) |
| [벤치마크 검증 체크리스트](skills/benchmark-checklist) | 병목, 튜닝, 이론적 한계, 오류 집계, 재현성, 실제 작업 수행 여부를 점검하는 7가지 질문으로 성능 측정 결과를 검증합니다. | `MIT` | 5,673 | [`PASS`](skills/benchmark-checklist/AUDIT.md) (2026-12-02) |
| [변경 영향 범위(Blast Radius) 분석](skills/blast-radius) | 디프 너머의 잠재적 장애 지점을 추적하고 실제 코드나 테스트 실행으로 핵심 안전 근거를 증명하는 변경 영향 분석 스킬입니다. | `MIT` | 5,673 | [`PASS`](skills/blast-radius/AUDIT.md) (2026-12-02) |
| [반복 실수 방지 및 저장소 개선](skills/correct) | 에이전트가 반복하는 실수를 분류해 아키텍처, 타입, 린트, 테스트, 규칙표 순으로 재발을 구조적으로 차단합니다. | `MIT` | 5,673 | [`PASS`](skills/correct/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-frontend-ui-design"></a>
#### 🎨 프론트엔드 및 UI 엔지니어링 (25)

_웹/모바일 UI 구축, 디자인 시스템, 접근성 및 인터랙티브 프로토타입._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [프론트엔드 디자인 가이드](skills/frontend-design) | 천편일률적인 템플릿을 벗어나 의도적인 색상, 타이포그래피, 레이아웃 및 간결한 UX 카피를 설계하도록 돕는 프론트엔드 디자인 지침. | `Apache-2.0` | 203,366 | [`PASS`](skills/frontend-design/AUDIT.md) (2026-12-02) |
| [Theme Factory 테마 스타일링 툴킷](skills/theme-factory) | 엄선된 10가지 색상 팔레트 및 타이포그래피 테마를 적용하거나 맞춤 테마를 생성해 슬라이드, 문서, HTML 아티팩트를 일관되게 스타일링합니다. | `Apache-2.0` | 203,366 | [`PASS`](skills/theme-factory/AUDIT.md) (2026-12-02) |
| [Web 아티팩트 빌더 (React + shadcn/ui)](skills/web-artifacts-builder) | React, TypeScript, Tailwind CSS 및 shadcn/ui 기반의 다중 컴포넌트 웹 앱을 스캐폴딩하고 단일 HTML 파일로 번들링합니다. | `Apache-2.0` | 203,366 | [`PASS`](skills/web-artifacts-builder/AUDIT.md) (2026-12-02) |
| [프론트엔드 UI 엔지니어링](skills/frontend-ui-engineering) | 디자인 시스템 준수, WCAG 2.1/2.2 AA 접근성, 반응형 레이아웃 및 상태 관리를 갖춘 프로덕션 수준 UI 구축 스킬. | `MIT` | 122,142 | [`PASS`](skills/frontend-ui-engineering/AUDIT.md) (2026-12-03) |
| [접근성 엔지니어링](skills/accessibility-engineering) | axe-core, pa11y 및 키보드·스크린 리더·명암비 수동 점검을 통해 웹 인터페이스의 WCAG 2.2 AA 준수를 감사하고 개선합니다. | `MIT` | 121,920 | [`PASS`](skills/accessibility-engineering/AUDIT.md) (2026-12-02) |
| [웹 UI 애니메이션 설계 및 구현](skills/animate) | 빈도 게이트, 목적 정의, CSS/WAAPI/Motion 선택, 합성기 전용 속성, 커브 및 reduced-motion 대응을 반영해 웹 애니메이션을 구현합니다. | `MIT` | 61,969 | [`PASS`](skills/animate/AUDIT.md) (2026-12-02) |
| [웹 애니메이션 성능 진단 및 최적화](skills/animation-performance) | 합성기 전용 속성, CSS/WAAPI 전환, 프레임당 리렌더링 및 상속 CSS 변수 제거로 8~16ms 프레임 예산 내 애니메이션 끊김을 진단하고 수정합니다. | `MIT` | 61,969 | [`PASS`](skills/animation-performance/AUDIT.md) (2026-12-02) |
| [애니메이션 용어 역검색 사전](skills/animation-vocabulary) | 모호한 모션 설명을 정확한 웹 애니메이션·물리·UI 전문 용어(Stagger, Rubber-banding 등)로 변환해 주는 용어집 스킬. | `MIT` | 61,969 | [`PASS`](skills/animation-vocabulary/AUDIT.md) (2026-12-02) |
| [Apple 디자인 원칙 (웹 구현)](skills/apple-design) | Apple의 유체 인터페이스 원칙(스프링, 중단 가능한 제스처, 반투명 재질, 타이포그래피, 접근성)을 웹 기술로 번역한 가이드입니다. | `MIT` | 61,969 | [`PASS`](skills/apple-design/AUDIT.md) (2026-12-02) |
| [Ask Emil (UI 스킬 라우터)](skills/ask-emil) | UI·애니메이션 작업 상황에 맞는 emilkowalski/skills 내 최적의 스킬과 워크플로를 추천해 주는 라우터 스킬입니다. | `MIT` | 61,969 | [`PASS_WITH_NOTES`](skills/ask-emil/AUDIT.md) (2026-12-02) |
| [Sonner 토스트 구현 및 API 가이드](skills/ask-sonner) | React 토스트 알림 라이브러리 Sonner의 설치, 사용 패턴, 스타일링, 트러블슈팅 및 전체 API 레퍼런스 가이드입니다. | `MIT` | 61,969 | [`PASS`](skills/ask-sonner/AUDIT.md) (2026-12-02) |
| [Emil 디자인 엔지니어링 실전 가이드](skills/emil-design-eng) | UI 완성도, 커스텀 이징, 스프링 물리, clip-path 기법, 성능 규칙, 코드 리뷰 체크리스트를 다룬 디자인 엔지니어링 가이드입니다. | `MIT` | 61,969 | [`PASS`](skills/emil-design-eng/AUDIT.md) (2026-12-02) |
| [제스처 기반 UI 구현 가이드](skills/gestures) | 손가락을 1:1로 추적하는 드래그·스와이프·드로어 인터랙션을 속도 전달과 중단 가능한 물리 모델로 구현하는 가이드입니다. | `MIT` | 61,969 | [`PASS`](skills/gestures/AUDIT.md) (2026-12-02) |
| [WCAG 2.2 접근성 감사 패턴](skills/wcag-audit-patterns) | POUR 체크리스트, axe-core/Playwright 자동화 예제, HTML/CSS/ARIA 수정 패턴으로 WCAG 2.2 웹 접근성 감사를 수행합니다. | `MIT` | 43,128 | [`PASS`](skills/wcag-audit-patterns/AUDIT.md) (2026-12-02) |
| [React 컴포지션 패턴](skills/composition-patterns) | 컴파운드 컴포넌트, 컨텍스트 상태 분리 및 React 19 API를 다루는 확장 가능한 React 컴포넌트 설계 가이드. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/composition-patterns/AUDIT.md) (2026-12-02) |
| [Vercel React 모범 사례](skills/react-best-practices) | 워터폴 제거, 번들 최적화, SSR/RSC 및 리렌더링 개선 등 70개 규칙을 담은 React/Next.js 성능 가이드. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/react-best-practices/AUDIT.md) (2026-12-02) |
| [React View Transitions 가이드](skills/react-view-transitions) | React의 `<ViewTransition>`, `addTransitionType`, CSS 레시피 및 Next.js 통합을 활용한 View Transition API 애니메이션 구현 가이드. | `NOASSERTION` | 35,322 | [`PASS`](skills/react-view-transitions/AUDIT.md) (2026-12-02) |
| [웹 디자인 가이드라인 감사](skills/web-design-guidelines) | 번들된 Vercel Web Interface Guidelines를 기준으로 접근성, 포커스, 폼, 모션, 성능 및 i18n 준수 여부를 검토하는 스킬. | `NOASSERTION` | 35,322 | [`PASS`](skills/web-design-guidelines/AUDIT.md) (2026-12-02) |
| [Angular 아키텍트](skills/angular-architect) | Standalone 컴포넌트, Signals, RxJS, NgRx, 라우팅 및 테스트를 다루는 Angular 21+ 아키텍처 스킬. | `MIT` | 12,575 | [`PASS`](skills/angular-architect/AUDIT.md) (2026-12-02) |
| [Hugging Face Gradio UI 개발](skills/huggingface-gradio) | Interface, Blocks, ChatInterface, 커스텀 HTML 컴포넌트, 워크플로 및 MCP 서버를 활용해 Python 웹 UI와 ML 데모를 구축합니다. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-gradio/AUDIT.md) (2026-12-02) |
| [Replica Build (클린룸 UI 구현)](skills/replica-build) | 설계 맵과 디자인 토큰을 기반으로 모든 UI 상태, 접근성, 반응형 레이아웃을 갖춘 화면을 클린룸 방식으로 단계별 구현합니다. | `MIT` | 11,165 | [`PASS`](skills/replica-build/AUDIT.md) (2026-12-02) |
| [Replica Design (디자인 토큰·대비 검증)](skills/replica-design) | 오픈 에셋을 사용해 시맨틱 디자인 토큰과 컴포넌트 명세를 구축하고 표준 라이브러리 기반 WCAG 명도 대비 검사기로 검증합니다. | `MIT` | 11,165 | [`PASS`](skills/replica-design/AUDIT.md) (2026-12-02) |
| [UI (프로덕션 UI 및 시각적 완성도)](skills/ui) | 독창적인 방향성을 갖춘 프로덕션 UI 설계와 스크린샷 기반 시각적 다듬기를 수행합니다. 디자인 토큰, 모션, 타이포그래피 및 접근성 기준을 준수합니다. | `MIT` | 7,672 | [`PASS`](skills/ui/AUDIT.md) (2026-12-02) |
| [Expo 디자인 시스템](skills/expo-design-system) | 시맨틱 토큰, 타이포그래피, 재사용 컴포넌트 규칙 및 네이티브 안티패턴 감사를 통해 Expo 앱 디자인 시스템을 구축하고 관리합니다. | `MIT` | 4,278 | [`PASS`](skills/expo-design-system/AUDIT.md) (2026-12-02) |
| [Expo 네이티브 UI](skills/expo-native-ui) | Apple HIG와 Material 3에 맞춰 시맨틱 컬러, SF Symbols, 네이티브 컨트롤, 미디어 및 시각 효과를 갖춘 Expo 화면을 구현합니다. | `MIT` | 4,278 | [`PASS`](skills/expo-native-ui/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-browser-automation"></a>
#### 🌐 브라우저 자동화 (7)

_브라우저 제어, DOM 탐색, 폼 자동화 및 E2E 워크플로우._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [ego-browser (skills 미러)](skills/citrolabs-ego-browser) | 로그인된 ego lite 브라우저 상태를 공유하는 Chromium 자동화 스킬로 plugins/ego/skills/ego-browser와 동일합니다. | `MIT` | 25,738 | [`PASS_WITH_NOTES`](skills/citrolabs-ego-browser/AUDIT.md) (2026-12-02) |
| [ego-browser](skills/ego-browser) | 로그인된 ego lite 브라우저 상태를 AI 에이전트와 공유해 웹 작업을 수행하는 Chromium 자동화 스킬입니다. | `MIT` | 25,738 | [`PASS_WITH_NOTES`](skills/ego-browser/AUDIT.md) (2026-12-02) |
| [ego-browser 런타임 가이드 (skill-body)](skills/skill-body) | TaskSpace, Page, 선택자, 다운로드 및 사용자 인계를 다루는 ego-browser Node.js API 가이드입니다. | `MIT` | 25,738 | [`PASS_WITH_NOTES`](skills/skill-body/AUDIT.md) (2026-12-02) |
| [Browser CDP (Chrome 로그인 세션 재사용)](skills/browser-cdp) | 로컬 Chrome 프로필을 디버그 전용 디렉터리로 복사해 CDP(9222)로 로그인 세션을 재사용하며 웹 자동화 및 토큰 조회를 수행합니다. | `MIT` | 9,064 | [`PASS_WITH_NOTES`](skills/browser-cdp/AUDIT.md) (2026-12-02) |
| [Amazon Alexa/Rufus Q&A 자동화](skills/amazon-alexa-qa) | 로그인된 browser-act 세션에서 Amazon Alexa/Rufus 쇼핑 어시스턴트에 질문을 전송하고 구조화된 JSON 응답을 추출합니다. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/amazon-alexa-qa/AUDIT.md) (2026-12-02) |
| [BrowserAct (AI 에이전트용 브라우저 자동화 CLI)](skills/browser-act) | 독립 다중 세션, JS 렌더링 추출, 네트워크 캡처, 폼 자동화를 지원하는 BrowserAct CLI 연동 스킬. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/browser-act/AUDIT.md) (2026-12-02) |
| [BrowserAct Skill Forge (웹 자동화 스킬 생성기)](skills/browser-act-skill-forge) | browser-act로 대상 웹사이트의 API와 DOM을 탐색해 재사용 가능한 SKILL.md 및 Python/JS 스크립트 패키지를 생성하는 스킬. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/browser-act-skill-forge/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-web-search-scraping"></a>
#### 🔎 웹 검색 및 스크래핑 (13)

_웹 검색, 마크다운 추출, 사이트 크롤링 및 구조화 데이터 수집._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Defuddle 웹 페이지 마크다운 추출](skills/defuddle) | Defuddle CLI로 웹 페이지의 내비게이션과 광고를 제거하고 깔끔한 Markdown 및 메타데이터를 추출하는 스킬입니다. | `MIT` | 55,691 | [`PASS_WITH_NOTES`](skills/defuddle/AUDIT.md) (2026-12-02) |
| [AIHOT 중국어 AI 뉴스 조회](skills/aihot) | API 키 없이 aihot.news에서 최신 중국어 AI 뉴스, 일간·주간 다이제스트, 핫 토픽 및 키워드 동향을 실시간으로 조회합니다. | `MIT` | 22,746 | [`PASS_WITH_NOTES`](skills/aihot/AUDIT.md) (2026-12-02) |
| [장편 웹소설 랭킹 스캐너 (story-long-scan)](skills/story-long-scan) | 치디엔·판체·진장·치마오 등 주요 웹소설 플랫폼의 장편 순위와 신작 데이터를 수집·집계해 시장 트렌드를 분석하는 스킬. | `MIT` | 9,064 | [`PASS_WITH_NOTES`](skills/story-long-scan/AUDIT.md) (2026-12-02) |
| [ScrapeCreators API 라우터](skills/scrapecreators-api) | ScrapeCreators REST API를 통해 27개 이상의 소셜 플랫폼에서 공개 프로필, 게시물, 댓글, 자막 및 광고 라이브러리를 수집합니다. | `MIT` | 8,549 | [`PASS`](skills/scrapecreators-api/AUDIT.md) (2026-12-02) |
| [Read (URL·PDF·문서 읽기)](skills/read) | URL, PDF, Feishu/WeChat 문서를 가져와 근거 기반 요약이나 깔끔한 Markdown으로 변환합니다. 기본은 로컬 추출만 수행하며 서드파티 프록시 및 DeepSeek 검색은 선택적입니다. | `MIT` | 7,672 | [`PASS_WITH_NOTES`](skills/read/AUDIT.md) (2026-12-02) |
| [1688 상품 상세 데이터 추출](skills/1688-product-detail) | browser-act를 통해 1688.com 상품 페이지에서 구간별 가격, SKU 스펙, 프로모션, 셀러 평점 등 도매 데이터를 추출하는 스킬. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/1688-product-detail/AUDIT.md) (2026-12-02) |
| [Airbnb 숙소 상세 정보 추출](skills/airbnb-listing-detail) | browser-act 브라우저 컨텍스트 내 내부 GraphQL API를 통해 Airbnb 숙소의 상세 정보, 편의시설, 사진, 규칙, 평점을 수집하는 스킬. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/airbnb-listing-detail/AUDIT.md) (2026-12-02) |
| [Airbnb 검색 결과 추출](skills/airbnb-search-listing) | browser-act를 통해 Airbnb 검색 페이지의 SSR 데이터에서 숙소 목록, 좌표, 가격, 평점, 사진 및 페이지네이션 커서를 추출합니다. | `MIT` | 6,454 | [`PASS`](skills/airbnb-search-listing/AUDIT.md) (2026-12-02) |
| [Amazon ASIN 상품 조회 API 스킬](skills/amazon-asin-lookup-api-skill) | BrowserAct 워크플로 API를 통해 ASIN 기반으로 Amazon 상품 상세 정보, 가격, 평점 및 사양을 구조화된 데이터로 추출합니다. | `MIT` | 6,454 | [`PASS`](skills/amazon-asin-lookup-api-skill/AUDIT.md) (2026-12-02) |
| [Amazon 베스트셀러 상품 검색 API 스킬](skills/amazon-best-selling-products-finder-api-skill) | BrowserAct API를 통해 키워드 기반으로 Amazon 베스트셀러 상품 목록, 가격, 판매량 및 평점을 추출합니다. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/amazon-best-selling-products-finder-api-skill/AUDIT.md) (2026-12-02) |
| [Amazon 베스트셀러 목록 추출](skills/amazon-bestseller-listing) | browser-act를 통해 Amazon 베스트셀러 카테고리 페이지에서 순위, ASIN, 가격, 평점 및 페이지네이션 메타데이터를 스크래핑합니다. | `MIT` | 6,454 | [`PASS`](skills/amazon-bestseller-listing/AUDIT.md) (2026-12-02) |
| [Amazon Buy Box 모니터링 API 스킬](skills/amazon-buy-box-monitor-api-skill) | BrowserAct API를 사용하여 ASIN별로 Amazon Buy Box 소유자, 배송 방식, 경쟁사 가격 및 판매자 평점을 모니터링합니다. | `MIT` | 6,454 | [`PASS`](skills/amazon-buy-box-monitor-api-skill/AUDIT.md) (2026-12-02) |
| [Amazon 경쟁사 분석 스킬](skills/amazon-competitor-analyzer) | BrowserAct API로 여러 Amazon ASIN 상품 데이터를 수집하고 CSV, Markdown, JSON 경쟁 분석 보고서를 생성합니다. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/amazon-competitor-analyzer/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-video-creation"></a>
#### 🎬 영상 제작 및 편집 (16)

_AI 영상 생성, 스토리보드 작성, FFmpeg 편집, 자막 및 숏폼 제작 워크플로우._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Stitch to Remotion 워크스루 영상 제작](skills/stitch-remotion) | Stitch 화면 검색과 Remotion React 영상 합성을 결합해 줌 애니메이션, 화면 전환, 텍스트 오버레이가 포함된 앱 소개 영상을 생성합니다. | `Apache-2.0` | 17,735 | [`PASS`](skills/stitch-remotion/AUDIT.md) (2026-12-11) |
| [Remotion 모범 사례](skills/remotion-best-practices) | React 기반 영상 컴포지션 제작, Studio 미리보기, 자막, 지도 애니메이션, 멀티미디어 처리 및 SaaS 렌더링을 아우르는 Remotion 통합 스킬. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-best-practices/AUDIT.md) (2026-12-02) |
| [Remotion 자막 및 전사](skills/remotion-captions) | Whisper WebGPU 오디오 전사, SRT 가져오기 및 편집 가능한 자막 표시·애니메이션을 지원하는 공식 Remotion 스킬입니다. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-captions/AUDIT.md) (2026-12-02) |
| [Remotion 프로젝트 생성](skills/remotion-create) | create-video로 새 비디오 프로젝트를 스캐폴딩하고 Studio 미리보기 및 컴포지션 구조를 잡는 공식 Remotion 스킬입니다. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-create/AUDIT.md) (2026-12-02) |
| [Remotion 문서 검색](skills/remotion-docs) | Algolia 검색 및 Markdown 페이지 조회로 최신 Remotion 공식 문서를 찾아보는 공식 스킬입니다. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-docs/AUDIT.md) (2026-12-02) |
| [Remotion Elements 관리](skills/remotion-elements) | 재사용 가능한 비디오 컴포넌트 Element를 검색하고 라이브러리를 등록·설치하는 공식 Remotion 스킬입니다. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-elements/AUDIT.md) (2026-12-02) |
| [Remotion 인터랙티브 편집 설계](skills/remotion-interactivity) | Interactive 스키마, 인라인 스타일, 키프레임 및 타임라인 구조로 Remotion Studio에서 편집 가능한 코드를 작성하는 공식 스킬입니다. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-interactivity/AUDIT.md) (2026-12-02) |
| [Remotion 라이선스 안내](skills/remotion-license) | 공식 Remotion 라이선스 문서, FAQ, 약관 및 요금제 안내 리소스로 연결하는 공식 스킬입니다. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-license/AUDIT.md) (2026-12-02) |
| [Remotion 지도 애니메이션](skills/remotion-maps) | 정적 지도, Mapbox, MapLibre, MapTiler, CesiumJS를 활용해 Remotion 영상에서 결정론적 2D·3D 지도 애니메이션을 구현하기 위한 가이드와 재사용 컴포넌트입니다. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-maps/AUDIT.md) (2026-12-02) |
| [Remotion 마크업 및 애니메이션 모범 사례](skills/remotion-markup) | 프레임 기반 애니메이션, 미디어 컴포넌트, 시각 효과, 오디오, 폰트 및 FFmpeg 사용을 포함한 Remotion React 마크업 작성 모범 사례 가이드입니다. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-markup/AUDIT.md) (2026-12-02) |
| [Remotion 멀티미디어 (Mediabunny)](skills/remotion-multimedia) | 브라우저, Node.js, Bun 환경의 Remotion 워크플로에서 Mediabunny 라이브러리로 오디오 길이, 비디오 길이 및 해상도를 추출하는 가이드입니다. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-multimedia/AUDIT.md) (2026-12-02) |
| [Remotion 렌더링 및 타임라인 내보내기](skills/remotion-render) | Remotion에서 동영상, 정지 이미지, 투명 ProRes/WebM 출력 및 편집기용 OpenTimelineIO(.otio) 타임라인을 내보내는 가이드입니다. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-render/AUDIT.md) (2026-12-02) |
| [Remotion SaaS 앱 아키텍처 가이드](skills/remotion-saas) | React 프레임워크, @remotion/player, Node.js SSR 및 AWS Lambda를 활용해 Remotion 기반 웹 앱과 비디오 SaaS를 구축하기 위한 아키텍처 가이드입니다. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-saas/AUDIT.md) (2026-12-02) |
| [Remotion Studio 미리보기](skills/remotion-studio) | 브라우저 또는 IDE 내장 브라우저에서 Remotion Studio를 실행하고 포트·로그 CLI 플래그로 영상 미리보기를 검증하는 워크플로 가이드입니다. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-studio/AUDIT.md) (2026-12-02) |
| [Remotion 업그레이드](skills/remotion-upgrade) | Remotion 및 @remotion/* 종속성, 호환 보조 패키지, 락파일, 로컬 스킬을 일관되게 업그레이드합니다. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-upgrade/AUDIT.md) (2026-12-02) |
| [코드 기반 모션 디자인 영상 파이프라인](skills/claude-motion-design) | 결정론적 seek(t) HTML 엔진, Playwright 서브프레임 모션 블러, FFmpeg BT.709 인코딩 및 -14 LUFS 오디오 믹싱을 활용한 순수 코드 모션 영상 제작 스킬입니다. | `MIT` | 937 | [`PASS_WITH_NOTES`](skills/claude-motion-design/AUDIT.md) (2026-12-09) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-image-generation-design"></a>
#### 🖼️ 이미지 생성 및 비주얼 에셋 (7)

_AI 이미지 생성, 다이어그램/SVG 렌더링 및 비주얼 에셋 처리._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [알고리즘 아트 (p5.js)](skills/algorithmic-art) | 시드 기반 p5.js 제너러티브 알고리즘과 미학적 철학을 결합해 파라미터를 실시간 탐색할 수 있는 단일 HTML 인터랙티브 아트를 제작합니다. | `Apache-2.0` | 203,366 | [`PASS`](skills/algorithmic-art/AUDIT.md) (2026-12-02) |
| [Anthropic 브랜드 가이드라인](skills/brand-guidelines) | 문서와 시각 자료에 Anthropic 공식 색상 팔레트 및 Poppins/Lora 타이포그래피 표준을 적용하는 브랜드 스타일 가이드입니다. | `Apache-2.0` | 203,366 | [`PASS`](skills/brand-guidelines/AUDIT.md) (2026-12-02) |
| [캔버스 디자인](skills/canvas-design) | 시각 디자인 철학과 번들된 81개 OFL 폰트 에셋을 활용해 고품격 PNG 및 PDF 포스터·아트워크를 제작합니다. | `Apache-2.0` | 203,366 | [`PASS`](skills/canvas-design/AUDIT.md) (2026-12-02) |
| [Slack 애니메이션 GIF 및 이모지 생성기](skills/slack-gif-creator) | Pillow 프레임 합성, 이징 곡선, 색상 양자화 및 검증기를 활용해 Slack에 최적화된 애니메이션 GIF와 커스텀 이모지를 제작합니다. | `Apache-2.0` | 203,366 | [`PASS`](skills/slack-gif-creator/AUDIT.md) (2026-12-02) |
| [Story Cover (소설 표지 디자인 및 생성)](skills/story-cover) | 소설 제목·필명·장르에 맞춰 연재 플랫폼 규격의 표지 프롬프트를 설계하고 내장 이미지 생성기 또는 API로 표지를 제작합니다. | `MIT` | 9,064 | [`PASS`](skills/story-cover/AUDIT.md) (2026-12-02) |
| [로고 디자인 및 브랜드 시스템](skills/logo-design) | 1,400개 이상의 SVG 로고 레퍼런스 라이브러리, SVG 품질 감사, 테스트 시트, 목업 및 웹 아이콘 내보내기를 포함한 로고 디자인 워크플로. | `MIT` | 8,310 | [`PASS`](skills/logo-design/AUDIT.md) (2026-12-02) |
| [Expo 마스코트 디자인 및 Rive 애니메이션](skills/expo-mascot) | 콘셉트 시트, 투명 WebP 에셋, Rive 리깅과 의상 바인딩, React Native 화면 연동까지 Expo 앱용 2D 마스코트 제작을 안내합니다. | `MIT` | 4,278 | [`PASS`](skills/expo-mascot/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-document-writing-publishing"></a>
#### 📝 문서 작성 및 퍼블리싱 (28)

_PDF/DOCX/PPTX/XLSX 처리, 기술 문서 작성, 번역 및 콘텐츠 발행._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [문서 공동 작성 워크플로](skills/doc-coauthoring) | 컨텍스트 수집, 반복 초안 작성, 독자 테스트의 3단계를 거쳐 기술 사양서, PRD, 제안서를 공동 작성하는 구조화된 워크플로. | `NOASSERTION` | 203,366 | [`PASS_WITH_NOTES`](skills/doc-coauthoring/AUDIT.md) (2026-12-02) |
| [DOCX 문서 생성·편집·검증](skills/docx) | OOXML XSD 검증, 변경 내용 추적 검사, 주석 추가, LibreOffice 변환을 지원하는 Word(.docx/.dotx) 작성 및 편집 스킬. | `Apache-2.0` | 203,366 | [`PASS`](skills/docx/AUDIT.md) (2026-12-02) |
| [사내 커뮤니케이션 작성 지원](skills/internal-comms) | 3P 주간 보고, 사내 뉴스레터, FAQ 답변 및 일반 사내 공지를 일관된 형식으로 작성하기 위한 가이드와 템플릿. | `Apache-2.0` | 203,366 | [`PASS`](skills/internal-comms/AUDIT.md) (2026-12-02) |
| [PDF 처리 및 양식 작성 도구](skills/pdf) | Python과 CLI 도구를 사용해 PDF 텍스트·표 추출, 병합·분할, OCR, 생성 및 입력/주석 양식 작성을 수행하는 종합 가이드. | `Apache-2.0` | 203,366 | [`PASS`](skills/pdf/AUDIT.md) (2026-12-02) |
| [PPTX 프레젠테이션 생성 및 편집](skills/pptx) | pptxgenjs, OOXML 스크립트 및 LibreOffice 렌더링을 활용해 PowerPoint(.pptx/.potx) 슬라이드를 생성·편집·검증·추출하는 스킬입니다. | `Apache-2.0` | 203,366 | [`PASS`](skills/pptx/AUDIT.md) (2026-12-02) |
| [XLSX 스프레드시트 작성 및 편집](skills/xlsx) | openpyxl, pandas 및 LibreOffice 수식 재계산을 사용하여 .xlsx/.xlsm/.csv 스프레드시트를 생성·편집·검증합니다. | `Apache-2.0` | 203,366 | [`PASS`](skills/xlsx/AUDIT.md) (2026-12-02) |
| [문서화 및 ADR 작성](skills/documentation-and-adrs) | 아키텍처 결정 기록(ADR), API 문서, 변경 로그, 의도 중심 인라인 주석 및 Git 기반 문서 드리프트 탐지를 다루는 기술 문서 작성 스킬입니다. | `MIT` | 121,920 | [`PASS`](skills/documentation-and-adrs/AUDIT.md) (2026-12-02) |
| [Humanizer (AI 문체 자연화)](skills/humanizer) | 26가지 AI 특유의 문체 패턴을 제거하면서도 사실관계와 작성자의 어조, 프롬프트 인젝션 방어를 유지한 채 자연스러운 문장으로 다듬는 스킬입니다. | `MIT` | 76,005 | [`PASS`](skills/humanizer/AUDIT.md) (2026-12-02) |
| [Knap](skills/knap) | Knap CLI를 사용하여 템플릿과 JSON, CSV 또는 Defuddle 구조화 데이터로부터 Markdown 노트를 렌더링하고 일괄 생성합니다. | `MIT` | 55,691 | [`PASS`](skills/knap/AUDIT.md) (2026-12-02) |
| [AI 문체 제거 글쓰기 감사](skills/avoid-ai-writing) | 기계적인 문체와 상투적 표현, 단조로운 리듬을 탐지하고 저자의 어조를 유지하며 자연스럽게 다듬는 글쓰기 스킬입니다. | `MIT` | 43,128 | [`PASS`](skills/avoid-ai-writing/AUDIT.md) (2026-12-02) |
| [Writing Guidelines 문서 검토](skills/writing-guidelines) | Vercel의 writing-guidelines 저장소에서 규칙을 가져와 문서와 산문의 문체 및 작성 가이드라인 준수 여부를 검토하는 스킬. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/writing-guidelines/AUDIT.md) (2026-12-02) |
| [Google 문서 도구](skills/gws-docs) | gws CLI를 통해 Google 문서 생성, 읽기 및 일괄 업데이트를 수행합니다. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-docs/AUDIT.md) (2026-12-02) |
| [Google 문서 텍스트 추가](skills/gws-docs-write) | gws CLI 도우미 명령을 사용하여 기존 Google 문서 끝에 일반 텍스트를 추가합니다. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-docs-write/AUDIT.md) (2026-12-02) |
| [EGM Bootstrap](skills/egm-bootstrap) | 저장소 하위 트리를 스캔해 Interface, Invariants, Side Effects를 포함한 README.md 계약을 생성합니다. | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-bootstrap/AUDIT.md) (2026-12-02) |
| [횡종 분석 심층 리서치](skills/hv-analysis) | 제품, 기업, 개념 또는 인물을 시간축과 경쟁 구도 양축으로 체계적으로 심층 조사하여 Markdown, HTML, PDF 보고서를 생성합니다. | `MIT` | 22,746 | [`PASS`](skills/hv-analysis/AUDIT.md) (2026-12-02) |
| [Khazix 장문 글쓰기 (WeChat)](skills/khazix-writer) | 구어체 리듬, HKR 주제 검증, AI 투 배제 규칙을 적용해 위챗 장문 아티클을 작성하는 중국어 글쓰기 스킬입니다. | `MIT` | 22,746 | [`PASS`](skills/khazix-writer/AUDIT.md) (2026-12-02) |
| [코드 문서화 전문가](skills/code-documenter) | Docstring, JSDoc, OpenAPI/Swagger 명세, 개발자 가이드 및 정적 문서 포털을 생성하고 검증합니다. | `MIT` | 12,575 | [`PASS`](skills/code-documenter/AUDIT.md) (2026-12-02) |
| [Learn (심층 리서치 및 문서화)](skills/learn) | 원천 자료 수집, 소화, 개요 작성, 집필, 다듬기, 자체 검토의 6단계 리서치 워크플로를 통해 낯선 도메인의 자료를 출판 가능한 글이나 레퍼런스로 정리합니다. | `MIT` | 7,672 | [`PASS`](skills/learn/AUDIT.md) (2026-12-02) |
| [Learn 6단계 리서치 및 집필](skills/tw93-learn) | 1차 자료 수집부터 개념 소화, 목차 구성, 초안 작성, 퇴고, 발행 전 자체 검토까지 수행하는 6단계 리서치·문서 작성 워크플로 스킬입니다. | `MIT` | 7,672 | [`PASS`](skills/tw93-learn/AUDIT.md) (2026-12-02) |
| [Write (문체 다듬기 및 AI 톤 제거)](skills/write) | 중국어·영어 산문, 기술 문서, 릴리스 노트 및 다국어 카피에서 AI 특유의 문체를 제거하고 자연스럽게 다듬습니다. 로컬 문장부호·CJK 혼용 검사 스크립트를 포함합니다. | `MIT` | 7,672 | [`PASS`](skills/write/AUDIT.md) (2026-12-02) |
| [Humanize Korean (오케스트레이터)](skills/epoko77-ai-humanize-korean) | 10대 카테고리 85개 AI 문체 패턴, 어휘 점검 레이어, Python 정량 지표·게이트 스크립트로 한국어 텍스트를 자연스럽게 윤문하는 메인 스킬입니다. | `MIT` | 6,882 | [`PASS`](skills/epoko77-ai-humanize-korean/AUDIT.md) (2026-12-02) |
| [Humanize Korean (Copilot CLI용)](skills/epoko77-ai-humanize-korean-copilot) | 사실과 문체 레지스터를 유지하면서 단일 호출로 한국어 AI 텍스트를 자연스럽게 윤문하는 GitHub Copilot CLI용 스킬입니다. | `MIT` | 6,882 | [`PASS_WITH_NOTES`](skills/epoko77-ai-humanize-korean-copilot/AUDIT.md) (2026-12-02) |
| [/humanize 실행 진입 스킬](skills/humanize) | route_hint 또는 --strict 옵션에 따라 humanize-korean 파이프라인을 호출해 한국어 텍스트를 자연스럽게 윤문하는 슬래시 명령 진입 스킬입니다. | `MIT` | 6,882 | [`PASS_WITH_NOTES`](skills/humanize/AUDIT.md) (2026-12-02) |
| [Humanize Korean (Codex용)](skills/humanize-korean) | 번역투·기계적 병렬 등 85개 AI 문체 패턴을 진단하고 light·standard·heavy 경로와 변경률 게이트로 한국어 글을 자연스럽게 윤문하는 Codex용 스킬입니다. | `MIT` | 6,882 | [`PASS_WITH_NOTES`](skills/humanize-korean/AUDIT.md) (2026-12-02) |
| [Humanize Redo (한국어 2차 윤문)](skills/humanize-redo) | 기존 humanize-korean 워크스페이스 결과를 대상으로 카테고리·문단·강도를 지정해 2차 윤문이나 부분 재실행을 수행하는 스킬. | `MIT` | 6,882 | [`PASS_WITH_NOTES`](skills/humanize-redo/AUDIT.md) (2026-12-02) |
| [Humanize Scan (한국어 AI 티 정찰)](skills/humanize-scan) | 실측 판별력이 검증된 상위 6개 AI 신호만으로 한국어 글의 AI 티를 빠르게 진단하고 전수 윤문 필요 여부를 판단하는 정찰 스킬. | `MIT` | 6,882 | [`PASS`](skills/humanize-scan/AUDIT.md) (2026-12-02) |
| [Answer Me With HTML (시각화 HTML 해설 생성)](skills/answer-me-with-html) | Markdown 초안을 바탕으로 다이어그램·차트·나레이션 해설 영상까지 포함된 단일 HTML 설명 페이지를 생성하는 스킬. | `MIT` | 6,766 | [`PASS_WITH_NOTES`](skills/answer-me-with-html/AUDIT.md) (2026-12-02) |
| [쉬운 말로 다시 설명(Bro)](skills/bro) | 직전 AI 응답을 전문 용어 없이 간결하고 이해하기 쉬운 일상 언어로 다시 설명합니다. | `MIT` | 5,673 | [`PASS_WITH_NOTES`](skills/bro/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-knowledge-base-notes"></a>
#### 📚 지식 베이스 및 협업 (13)

_위키, 노트, 캘린더, 이메일, 메신저 등 팀 협업 도구 연동._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [JSON Canvas](skills/json-canvas) | 텍스트·파일·링크·그룹 노드, 엣지, 색상 및 CJK 맞춤 레이아웃을 활용해 Obsidian JSON Canvas(.canvas) 파일을 생성하고 편집합니다. | `MIT` | 55,691 | [`PASS`](skills/json-canvas/AUDIT.md) (2026-12-02) |
| [Obsidian Bases](skills/obsidian-bases) | 필터, 수식, 요약 및 테이블·카드·리스트·칸반·지도 뷰를 갖춘 Obsidian Bases(.base) YAML 파일을 생성하고 편집합니다. | `MIT` | 55,691 | [`PASS`](skills/obsidian-bases/AUDIT.md) (2026-12-02) |
| [Obsidian CLI](skills/obsidian-cli) | 공식 Obsidian CLI로 실행 중인 Obsidian 보관함을 제어해 노트·작업·속성을 관리하고 플러그인을 개발·디버깅합니다. | `MIT` | 55,691 | [`PASS`](skills/obsidian-cli/AUDIT.md) (2026-12-02) |
| [Obsidian Headless](skills/obsidian-headless) | 데스크톱 앱 없이 Obsidian Headless(ob)를 사용해 명령줄에서 Obsidian 보관함을 동기화하고 게시합니다. | `MIT` | 55,691 | [`PASS`](skills/obsidian-headless/AUDIT.md) (2026-12-02) |
| [Obsidian Markdown](skills/obsidian-markdown) | 위키링크, 블록 ID, 임베드, 콜아웃, YAML 프론트매터 속성, 태그, 수식 및 Mermaid를 사용해 Obsidian Markdown을 작성합니다. | `MIT` | 55,691 | [`PASS`](skills/obsidian-markdown/AUDIT.md) (2026-12-02) |
| [Google 캘린더 관리 (gws)](skills/gws-calendar) | gws CLI를 통해 Google 캘린더, 일정, ACL, 가용 시간 조회, 설정 및 알림 채널을 관리하는 스킬입니다. | `Apache-2.0` | 32,600 | [`PASS_WITH_NOTES`](skills/gws-calendar/AUDIT.md) (2026-12-02) |
| [Google 캘린더 일정 조회 (gws +agenda)](skills/gws-calendar-agenda) | 날짜 범위와 시간대 필터를 사용해 모든 캘린더의 다가오는 일정을 읽기 전용으로 조회하는 gws 보조 스킬입니다. | `Apache-2.0` | 32,600 | [`PASS_WITH_NOTES`](skills/gws-calendar-agenda/AUDIT.md) (2026-12-02) |
| [Google 캘린더 일정 생성](skills/gws-calendar-insert) | gws CLI를 통해 참석자, 위치, 설명 및 자동 Google Meet 링크가 포함된 Google 캘린더 일정을 생성합니다. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-calendar-insert/AUDIT.md) (2026-12-02) |
| [Google Chat 관리](skills/gws-chat) | gws CLI를 통해 Google Chat 스페이스, 멤버십, 메시지, 미디어 첨부 파일 및 맞춤 이모지를 관리합니다. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-chat/AUDIT.md) (2026-12-02) |
| [Google Chat 메시지 전송](skills/gws-chat-send) | gws CLI 도우미 명령을 사용하여 Google Chat 스페이스에 일반 텍스트 메시지를 보냅니다. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-chat-send/AUDIT.md) (2026-12-02) |
| [GWS 이벤트](skills/gws-events) | gws CLI를 사용해 Google Workspace Events API 구독 관리, 작업 업데이트 스트리밍 및 장기 실행 작업을 처리합니다. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-events/AUDIT.md) (2026-12-02) |
| [라이브 투표 진행](skills/live-polls) | 회의와 워크숍에서 의사결정에 활용되는 실시간 투표, 도트 보팅, 확신도 투표, 퀴즈, 워드 클라우드를 설계하고 운영합니다. | `MIT` | 28,445 | [`PASS_WITH_NOTES`](skills/live-polls/AUDIT.md) (2026-12-02) |
| [라이브 Q&A 운영 및 FAQ 정리](skills/live-qa) | 전사 회의, 웨비나, 스프린트 리뷰에서 익명 Q&A 수집·검토·답변과 담당자 지정 후속 FAQ 작성을 체계적으로 지원합니다. | `MIT` | 28,445 | [`PASS_WITH_NOTES`](skills/live-qa/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-data-analysis-visualization"></a>
#### 📊 데이터 분석 및 시각화 (5)

_탐색적 데이터 분석, BI 대시보드, 통계 리포팅 및 차트 시각화._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [A/B 테스트 설계 및 분석](skills/ab-testing) | 가설 수립, 표본 크기 및 기간 산정, 조기 중단(Peeking) 방지, 통계적 유의성과 신뢰구간 해석을 다루는 A/B·다변량 실험 설계 스킬입니다. | `MIT` | 63,864 | [`PASS`](skills/ab-testing/AUDIT.md) (2026-12-02) |
| [A/B 테스트 분석](skills/ab-test-analysis) | 통계적 유의성, 표본 크기 검증, 신뢰구간, 가드레일 지표를 기반으로 A/B 테스트 결과를 평가하고 출시 여부를 권고하는 스킬. | `MIT` | 28,445 | [`PASS`](skills/ab-test-analysis/AUDIT.md) (2026-12-02) |
| [코호트 분석 및 리텐션 탐색](skills/cohort-analysis) | 사용자 참여 데이터를 바탕으로 코호트별 리텐션 곡선, 기능 채택 추세, 이탈 패턴을 분석하고 시각화하는 스킬. | `MIT` | 28,445 | [`PASS`](skills/cohort-analysis/AUDIT.md) (2026-12-02) |
| [Stripe BFCM 대시보드](skills/stripe-bfcm-dashboard) | Stripe MCP Analytics 및 Query Runs API를 활용해 2026 BFCM 시즌 결제·고객·반복 매출 대시보드를 생성합니다. | `MIT` | 2,107 | [`PASS`](skills/stripe-bfcm-dashboard/AUDIT.md) (2026-12-02) |
| [Stripe BFCM 분석 대시보드](skills/stripe-stripe-bfcm-dashboard) | 연결된 Stripe MCP 계정에서 결제, 고객 및 MRR/ARR 지표를 조회해 블랙프라이데이·사이버먼데이 분석 대시보드를 생성합니다. | `MIT` | 2,107 | [`PASS_WITH_NOTES`](skills/stripe-stripe-bfcm-dashboard/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-database-storage"></a>
#### 🗄️ 데이터베이스 및 스토리지 (6)

_SQL/NoSQL DB, 벡터 스토어, 오브젝트 스토리지 및 클라우드 드라이브._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Google 드라이브 관리](skills/gws-drive) | gws CLI를 통해 Google 드라이브의 파일, 폴더, 권한, 댓글, 수정 버전 및 공유 드라이브를 관리합니다. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-drive/AUDIT.md) (2026-12-02) |
| [GWS Drive 업로드](skills/gws-drive-upload) | gws CLI를 통해 MIME 유형 자동 감지, 사용자 지정 파일 이름, 상위 폴더 지정으로 Google Drive에 파일을 업로드합니다. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-drive-upload/AUDIT.md) (2026-12-02) |
| [SQL 쿼리 생성기](skills/sql-queries) | 자연어 요구사항과 데이터베이스 스키마를 바탕으로 BigQuery, PostgreSQL, MySQL, Snowflake용 최적화된 SQL 쿼리와 설명을 생성합니다. | `MIT` | 28,445 | [`PASS`](skills/sql-queries/AUDIT.md) (2026-12-02) |
| [데이터베이스 최적화 전문가](skills/database-optimizer) | EXPLAIN ANALYZE 실행 계획 분석, 커버링/부분 인덱스 설계, 쿼리 재작성 및 PostgreSQL/MySQL 성능 튜닝을 수행합니다. | `MIT` | 12,575 | [`PASS`](skills/database-optimizer/AUDIT.md) (2026-12-02) |
| [Supabase 개발 및 운영 가이드](skills/supabase) | Postgres, Auth, RLS 보안, Edge Functions, Storage, CLI 마이그레이션 및 MCP 연결 문제 해결을 다루는 공식 Supabase 스킬입니다. | `MIT` | 3,178 | [`PASS`](skills/supabase/AUDIT.md) (2026-12-02) |
| [Supabase Postgres 모범 사례](skills/supabase-postgres-best-practices) | 인덱스 최적화, 커넥션 풀링, RLS, 스키마 설계, 잠금 관리 및 EXPLAIN 분석을 다루는 Supabase 공식 PostgreSQL 가이드입니다. | `MIT` | 3,178 | [`PASS`](skills/supabase-postgres-best-practices/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-devops-cloud-infra"></a>
#### ☁️ DevOps 및 클라우드 인프라 (12)

_컨테이너, Kubernetes, 클라우드/엣지 플랫폼, 모니터링 및 배포 도구._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [CI/CD 및 자동화](skills/ci-cd-and-automation) | 품질 게이트가 포함된 CI/CD 파이프라인, GitHub Actions 워크플로, 단계적 배포, 피처 플래그 및 안전한 롤백 절차를 구성합니다. | `MIT` | 121,920 | [`PASS`](skills/ci-cd-and-automation/AUDIT.md) (2026-12-02) |
| [Vercel 배포 가이드](skills/deploy-to-vercel) | Git 연동, Vercel CLI 또는 인증 없는 임시 프리뷰 배포를 통해 애플리케이션을 Vercel에 배포하는 워크플로입니다. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/deploy-to-vercel/AUDIT.md) (2026-12-02) |
| [Vercel CLI(토큰 인증)](skills/vercel-cli-with-tokens) | `VERCEL_TOKEN` 기반 토큰 인증으로 Vercel CLI를 통해 프로젝트 배포, 환경 변수, 도메인 및 로그를 관리하는 스킬. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/vercel-cli-with-tokens/AUDIT.md) (2026-12-02) |
| [Vercel Optimize(비용 및 성능 감사)](skills/vercel-optimize) | Vercel CLI 메트릭과 정적 스캐너를 활용해 Next.js, SvelteKit, Nuxt, Astro 앱의 비용과 성능을 감사하는 스킬. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/vercel-optimize/AUDIT.md) (2026-12-02) |
| [카오스 엔지니어](skills/chaos-engineer) | 제어된 카오스 실험, 장애 주입 프레임워크, 폭발 반경 가드레일, 롤백 절차 및 게임 데이 훈련을 설계합니다. | `MIT` | 12,575 | [`PASS`](skills/chaos-engineer/AUDIT.md) (2026-12-02) |
| [클라우드 아키텍트](skills/cloud-architect) | AWS, Azure, GCP 전반의 멀티 클라우드 아키텍처, 마이그레이션 계획, 재해 복구 전략 및 FinOps 비용 최적화를 설계합니다. | `MIT` | 12,575 | [`PASS_WITH_NOTES`](skills/cloud-architect/AUDIT.md) (2026-12-02) |
| [AWS 컨텍스트 탐색(Hugging Face Cloud)](skills/hf-cloud-aws-context-discovery) | AWS 또는 SageMaker 작업 시작 전에 로컬의 활성 AWS 프로필, 리전, 계정 ID, 호출자 ARN 및 SSO 역할 제약을 확인하는 스킬. | `Apache-2.0` | 11,456 | [`PASS_WITH_NOTES`](skills/hf-cloud-aws-context-discovery/AUDIT.md) (2026-12-02) |
| [SageMaker용 Python 환경 설정](skills/hf-cloud-python-env-setup) | uv 또는 venv를 사용해 SageMaker/AWS 작업용 격리된 Python 3.10–3.12 가상 환경과 최신 boto3·awscli를 구성합니다. | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-python-env-setup/AUDIT.md) (2026-12-02) |
| [SageMaker IAM 사전 점검](skills/hf-cloud-sagemaker-iam-preflight) | SageMaker 배포 전에 기존 실행 역할을 탐색·검증하고, 필요한 경우에만 최소 권한 IAM 역할을 생성합니다. | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-sagemaker-iam-preflight/AUDIT.md) (2026-12-02) |
| [Replica Deploy (프로덕션 배포 체크리스트)](skills/replica-deploy) | 사전 검증 게이트, 프로덕션 DB 및 환경 변수, DNS·이메일 레코드, Stripe 라이브 전환, OAuth 리디렉션, 모니터링과 앱 스토어 출시를 안내합니다. | `MIT` | 11,165 | [`PASS`](skills/replica-deploy/AUDIT.md) (2026-12-02) |
| [EAS Hosting 배포](skills/eas-hosting) | Expo 웹 앱과 +api.ts 라우트를 EAS Hosting(Cloudflare Workers)에 배포하고 시크릿 및 커스텀 도메인을 관리합니다. | `MIT` | 4,278 | [`PASS`](skills/eas-hosting/AUDIT.md) (2026-12-02) |
| [EAS 워크플로우](skills/eas-workflows) | 공식 스키마와 문서를 기반으로 Expo 프로젝트용 EAS CI/CD 워크플로우 YAML 작성, 편집 및 검증을 지원합니다. | `MIT` | 4,278 | [`PASS_WITH_NOTES`](skills/eas-workflows/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-git-project-management"></a>
#### 🌿 Git 및 프로젝트 관리 (6)

_GitHub/GitLab 워크플로우, 이슈 트래커, 스프린트 및 릴리스 관리._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [개발 브랜치 마무리](skills/finishing-a-development-branch) | 전체 테스트 통과를 검증한 뒤 로컬 병합, PR 생성, 브랜치 유지 중 선택을 받아 안전하게 워크트리를 정리하는 Git 워크플로입니다. | `MIT` | 330,792 | [`PASS`](skills/finishing-a-development-branch/AUDIT.md) (2026-12-02) |
| [Git Worktree 격리 워크스페이스](skills/using-git-worktrees) | 기존 worktree와 서브모듈을 감지하고 네이티브 도구나 git worktree로 작업 공간을 격리한 뒤 기본 테스트를 검증하는 스킬입니다. | `MIT` | 330,792 | [`PASS`](skills/using-git-worktrees/AUDIT.md) (2026-12-02) |
| [Git 워크플로 및 버전 관리](skills/git-workflow-and-versioning) | 트렁크 기반 브랜치 전략, 원자적 커밋, 병렬 에이전트용 Worktree 격리, 시맨틱 버저닝 및 체인지로그 작성을 구조화하는 스킬. | `MIT` | 122,142 | [`PASS`](skills/git-workflow-and-versioning/AUDIT.md) (2026-12-03) |
| [Atlassian MCP 가이드](skills/atlassian-mcp) | Jira JQL 쿼리, Confluence CQL 검색, 스프린트 관리 및 OAuth/PAT 설정을 위한 Atlassian MCP 서버 구성과 활용을 안내합니다. | `MIT` | 12,575 | [`PASS`](skills/atlassian-mcp/AUDIT.md) (2026-12-02) |
| [Commit-ko 한국어 커밋 메시지 윤문](skills/commit-ko) | Conventional Commits 접두사와 사실관계를 유지한 채 AI가 작성한 한글 커밋 메시지의 사무적·번역투 표현만 자연스럽게 다듬는 스킬입니다. | `MIT` | 6,882 | [`PASS`](skills/commit-ko/AUDIT.md) (2026-12-02) |
| [이슈 리포트 분류](skills/triage-issue-reports) | Slack 이슈 리포트를 분석·분류해 원인 기반 라우팅, 중복 확인, 티켓 생성 및 스레드 전용 판정 게시를 수행하는 스킬입니다. | `MIT` | 5,673 | [`PASS`](skills/triage-issue-reports/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-ai-ml-model-ops"></a>
#### 🤖 AI/ML 및 모델 운영 (14)

_모델 허브, 데이터셋 파이프라인, 파인튜닝, 평가 및 추론 API._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [SageMaker 배포 플래너](skills/hf-cloud-sagemaker-deployment-planner) | 실시간, 스케일 투 제로, 비동기 등 Amazon SageMaker 모델 배포 경로를 선택하고 GPU 할당량을 확인해 배포를 계획합니다. | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-sagemaker-deployment-planner/AUDIT.md) (2026-12-02) |
| [SageMaker 프로덕션 기본 배포](skills/hf-cloud-sagemaker-production-defaults) | 오토스케일링과 CloudWatch 경보가 기본 포함된 실시간·스케일 투 제로·비동기 SageMaker 엔드포인트를 배포·테스트·정리합니다. | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-sagemaker-production-defaults/AUDIT.md) (2026-12-02) |
| [SageMaker 서빙 컨테이너 이미지 선택](skills/hf-cloud-serving-image-selection) | LLM, 임베딩, 리랭커, 확산 모델 배포를 위한 최적의 AWS DLC 이미지 URI, CUDA AMI, 환경 설정을 선택하고 미러링합니다. | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-serving-image-selection/AUDIT.md) (2026-12-02) |
| [Hugging Face 모델 VRAM 추정 (hf-mem)](skills/hf-mem) | 가중치를 다운로드하지 않고 Safetensors, GGUF, ONNX 형식의 Hugging Face 모델에 필요한 GPU VRAM과 다중 GPU 적합성을 추정합니다. | `Apache-2.0` | 11,456 | [`PASS_WITH_NOTES`](skills/hf-mem/AUDIT.md) (2026-12-02) |
| [Hugging Face 최적 모델 탐색기](skills/huggingface-best) | 공식 벤치마크 리더보드, 파라미터 크기, 라이선스 및 로컬 기기 메모리 예산을 기준으로 작업에 가장 적합한 Hugging Face 모델을 찾고 비교합니다. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-best/AUDIT.md) (2026-12-02) |
| [Hugging Face 데이터셋 뷰어](skills/huggingface-datasets) | Dataset Viewer API로 Hugging Face 데이터셋을 탐색·검색·필터링·페이지네이션하고 Parquet 샤드를 조회하며 데이터셋 및 에이전트 트레이스를 업로드합니다. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-datasets/AUDIT.md) (2026-12-02) |
| [Hugging Face LoRA Space 빌더](skills/huggingface-lora-space-builder) | 이미지 및 비디오 디퓨전 파이프라인용 Hugging Face LoRA 모델에 맞춘 ZeroGPU Gradio Space를 설계·작성·배포하고 스모크 테스트합니다. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-lora-space-builder/AUDIT.md) (2026-12-02) |
| [Hugging Face Spaces 구축 및 운영](skills/huggingface-spaces) | ZeroGPU, 영구 버킷, Inference Providers를 활용해 Hugging Face Spaces의 Gradio, Docker, Static 앱을 생성·설정·배포·디버깅합니다. | `Apache-2.0` | 11,456 | [`PASS_WITH_NOTES`](skills/huggingface-spaces/AUDIT.md) (2026-12-02) |
| [Hugging Face Trackio 실험 추적](skills/huggingface-trackio) | Trackio Python API와 CLI로 ML 학습 메트릭을 기록·시각화하고, 진단 알림 발송 및 Hugging Face Spaces 대시보드 동기화를 지원하는 스킬. | `Apache-2.0` | 11,456 | [`PASS_WITH_NOTES`](skills/huggingface-trackio/AUDIT.md) (2026-12-02) |
| [Hugging Face 비전 모델 학습](skills/huggingface-vision-trainer) | Transformers와 Hugging Face Jobs 클라우드 GPU를 사용해 객체 탐지, 이미지 분류, SAM/SAM2 세그멘테이션 모델을 학습 및 파인튜닝합니다. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-vision-trainer/AUDIT.md) (2026-12-02) |
| [Hugging Face ZeroGPU 개발 가이드](skills/huggingface-zerogpu) | Hugging Face Spaces ZeroGPU 기반 Gradio ML 데모를 위한 @spaces.GPU, 할당량, Pickle 프로세스 격리, 동시성 및 CUDA 휠 제약을 안내합니다. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-zerogpu/AUDIT.md) (2026-12-02) |
| [Transformers.js ML 추론 가이드](skills/transformers-js) | Transformers.js로 브라우저 및 Node.js/Bun/Deno 환경에서 WebGPU 또는 WASM 기반 NLP·비전·오디오·멀티모달 ML 모델을 실행하는 스킬. | `Apache-2.0` | 11,456 | [`PASS`](skills/transformers-js/AUDIT.md) (2026-12-02) |
| [TRL LLM 사후 학습](skills/trl-training) | Hugging Face TRL Python API 및 CLI로 SFT, DPO, GRPO, KTO, 보상 모델 학습과 vLLM 연동 LLM 사후 학습을 수행하는 스킬. | `Apache-2.0` | 11,456 | [`PASS`](skills/trl-training/AUDIT.md) (2026-12-02) |
| [Inference Optimisation (로컬 LLM 추론 성능 최적화)](skills/inference-optimisation) | 로컬 LLM 추론 서버(vLLM, SGLang, llama.cpp 등)의 디코드·프리필 속도, 투기적 디코딩, KV 캐시 및 TTFT를 이론 상한 계산과 대조 A/B 실험으로 최적화하는 벤치마킹 스킬. | `MIT` | 3,249 | [`PASS`](skills/inference-optimisation/AUDIT.md) (2026-12-06) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-security-compliance-audit"></a>
#### 🛡️ 보안 스캔 및 컴플라이언스 감사 (26)

_정적 보안 분석, 공급망 감사, 시크릿 탐지 및 취약점 점검._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [APK 레드팀 파이프라인](skills/apk-redteam-pipeline) | Android APK 수집, jadx 디컴파일, 시크릿·JWT·Firebase 점검, 인증서 추출, Frida 런타임 계측을 다루는 인가된 보안 평가 파이프라인입니다. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/apk-redteam-pipeline/AUDIT.md) (2026-12-02) |
| [버그 바운티 방법론 및 검증 규율](skills/bb-methodology) | 5단계 비선형 버그 바운티·보안 평가 워크플로, 분석 프레임워크, 오탐 방지 검증 게이트를 제공하는 방법론 가이드입니다. | `MIT` | 32,109 | [`PASS`](skills/bb-methodology/AUDIT.md) (2026-12-02) |
| [Bugcrowd 리포팅 전략](skills/bugcrowd-reporting) | Bugcrowd 제출을 위한 VRT 분류 선택, 심각도 재평가 요청, 범위 제외 반박 템플릿, 체인 교차 참조 및 연구원 위생 수칙을 다룹니다. | `MIT` | 32,109 | [`PASS`](skills/bugcrowd-reporting/AUDIT.md) (2026-12-02) |
| [클라우드 IAM 심층 보안 평가](skills/cloud-iam-deep) | AWS·Azure·GCP·Kubernetes 환경에서 자격 증명 검증, IMDS 점검, 권한 상승 경로를 분석하는 인가된 클라우드 IAM 평가 가이드입니다. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/cloud-iam-deep/AUDIT.md) (2026-12-02) |
| [엔터프라이즈 VPN 보안 평가](skills/enterprise-vpn-attack) | SSL VPN 어플라이언스 핑거프린팅, CVE 트리아지, SAML 메타데이터 점검, AAA 백엔드 식별을 다루는 인가된 경계 보안 평가 매트릭스입니다. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/enterprise-vpn-attack/AUDIT.md) (2026-12-02) |
| [버그 바운티 증거 정제 가이드](skills/evidence-hygiene) | 버그 바운티 PoC 증거를 안전하게 수집·마스킹하는 규율. 세션 쿠키 가리기, 타인 PII 블라인드 처리, HAR/PCAP/Burp 내보내기 정제, 테스트 자격 증명 교체를 안내합니다. | `MIT` | 32,109 | [`PASS`](skills/evidence-hygiene/AUDIT.md) (2026-12-02) |
| [취약점 검증 및 PoC 완료 기법](skills/exploit-completion) | 보안 테스트에서 PoC 검증을 끝까지 완료하는 방법론. 3xx 리다이렉트 추적, 사전 지정 마커 기반 응답 비교, 동일 실패 2회 후 접근 방식 전환을 다룹니다. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/exploit-completion/AUDIT.md) (2026-12-02) |
| [API 보안 설정 오류 진단](skills/hunt-api-misconfig) | 인가된 API 보안 점검을 위한 가이드로, 대량 할당, 프로토타입 오염, 서버 측 파라미터 오염, OData WAF 우회, 노출된 OpenAPI 명세 점검을 다룹니다. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/hunt-api-misconfig/AUDIT.md) (2026-12-02) |
| [ASP.NET·SharePoint 보안 진단](skills/hunt-aspnet) | ASP.NET WebForms, WCF, SharePoint 환경의 보안 점검 방법론으로, ViewState MAC/암호화 확인, trace/ELMAH 노출 및 Telerik 핑거프린팅을 다룹니다. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/hunt-aspnet/AUDIT.md) (2026-12-02) |
| [계정 탈취(ATO) 취약점 점검](skills/hunt-ato) | 비밀번호 재설정 오염, 토큰 유출, 재인증 없는 이메일 변경, JWT 조작, OAuth 리다이렉트 문제 등 11가지 계정 탈취 경로를 다루는 인가 보안 테스트 가이드입니다. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/hunt-ato/AUDIT.md) (2026-12-02) |
| [AI 에이전트 스킬 보안 검사기](skills/skill-inspector) | NVIDIA SkillSpector 정적 스캔과 읽기 전용 시맨틱 소스 검토, 고정된 아티팩트 검증을 결합하여 AI 에이전트 스킬 설치 전 안전성을 감사하는 가이드입니다. | `Apache-2.0` | 28,488 | [`PASS`](skills/skill-inspector/AUDIT.md) (2026-12-02) |
| [공격적 API 보안 테스트](skills/offensive-api-security) | OWASP API Top 10 2023, REST/gRPC/WebSocket 공격 벡터, SSRF 점검 및 탐지 지표를 다루는 인가된 모의해킹용 API 보안 테스트 방법론입니다. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-api-security/AUDIT.md) (2026-12-02) |
| [공격적 JWT 보안 테스트](skills/offensive-jwt) | 알고리즘 혼동, alg:none, 취약한 HMAC 무차별 대입, kid/jku/jwk 인젝션, 타이밍 공격 및 대응 방안을 다루는 JWT 보안 테스트 방법론입니다. | `MIT` | 11,796 | [`PASS`](skills/offensive-jwt/AUDIT.md) (2026-12-02) |
| [공격적 OAuth 보안 테스트](skills/offensive-oauth) | redirect_uri 우회, CSRF/state 취약점, PKCE, 권한 범위 상승, 토큰 재사용 및 OAuth 2.1 보안 강화를 다루는 OAuth 2.0/OIDC 보안 테스트 체크리스트입니다. | `MIT` | 11,796 | [`PASS`](skills/offensive-oauth/AUDIT.md) (2026-12-02) |
| [Algorand 취약점 스캐너 (algorand-vulnerability-scanner)](skills/algorand-vulnerability-scanner) | Algorand 스마트 컨트랙트(TEAL/PyTeal)의 11가지 주요 취약점 패턴을 체계적으로 점검하고 커버리지 표를 생성하는 보안 감사 스킬. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/algorand-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [감사 컨텍스트 구축 (audit-context-building)](skills/audit-context-building) | 취약점 탐색이나 위협 모델링에 앞서 각 함수의 가정, 불변식, 호출 의존성을 체계적으로 정리하는 보안 감사 준비 스킬. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/audit-context-building/AUDIT.md) (2026-12-02) |
| [보안 감사 준비 도우미](skills/audit-prep-assistant) | Trail of Bits 체크리스트를 바탕으로 정적 분석, 테스트 커버리지, 문서화를 통해 외부 보안 감사 준비를 지원합니다. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/audit-prep-assistant/AUDIT.md) (2026-12-02) |
| [Cairo 취약점 스캐너](skills/cairo-vulnerability-scanner) | Cairo/StarkNet 스마트 컨트랙트에서 felt252 오버플로우, L1-L2 메시징, 서명 재전송 등 6가지 핵심 취약점을 점검합니다. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/cairo-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [코드 성숙도 평가 도구](skills/code-maturity-assessor) | Trail of Bits의 9개 영역 기준을 바탕으로 스마트 컨트랙트 성숙도를 근거 중심으로 평가하고 개선 로드맵을 제시합니다. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/code-maturity-assessor/AUDIT.md) (2026-12-02) |
| [Cosmos 취약점 스캐너](skills/cosmos-vulnerability-scanner) | Cosmos SDK 모듈과 CosmWasm 컨트랙트의 합의 중단, 자금 손실, IBC/EVM 및 상태 불일치 취약점을 점검합니다. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/cosmos-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [스마트 컨트랙트 가이드라인 자문](skills/guidelines-advisor) | Trail of Bits 개발 가이드라인에 따라 컨트랙트 아키텍처, 업그레이드, 프록시, 주요 함정 및 테스트 전략을 점검합니다. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/guidelines-advisor/AUDIT.md) (2026-12-02) |
| [안전한 컨트랙트 개발 워크플로우 가이드](skills/secure-workflow-guide) | Slither 분석, 업그레이드·ERC 검증, 보안 다이어그램, 퍼징 및 수동 점검의 5단계 보안 워크플로우를 안내합니다. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/secure-workflow-guide/AUDIT.md) (2026-12-02) |
| [Solana 취약점 스캐너](skills/solana-vulnerability-scanner) | Solana 및 Anchor 프로그램에서 임의 CPI, 부적절한 PDA 검증, 서명자·소유권 누락 등 6가지 핵심 취약점을 탐지합니다. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/solana-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [Substrate 취약점 스캐너](skills/substrate-vulnerability-scanner) | Substrate/Polkadot FRAME 팔레트를 대상으로 산술 오버플로, 패닉 DoS, 잘못된 가중치, Origin 검증 오류 등 7가지 핵심 취약점을 점검합니다. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/substrate-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [토큰 통합 보안 분석기](skills/token-integration-analyzer) | Trail of Bits 체크리스트와 24가지 이상의 비표준 토큰 패턴을 기준으로 ERC20/ERC721 토큰 구현 및 프로토콜 통합 위험을 분석합니다. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/token-integration-analyzer/AUDIT.md) (2026-12-02) |
| [Health (에이전트 설정·유지보수·보안 감사)](skills/tw93-health) | Claude/Codex/Pi 설정 편차, 훅·MCP 구성, 스킬 공급망 보안 및 AI 코드 유지보수성을 읽기 전용으로 감사·정리합니다. 자격 증명 마스킹과 셸 파이프 차단 훅을 포함합니다. | `MIT` | 7,672 | [`PASS_WITH_NOTES`](skills/tw93-health/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-finance-research-quant"></a>
#### 📈 금융 리서치 및 시장 분석 (12)

_재무제표 분석, 밸류에이션, 시장 데이터 조회 및 투자 리서치._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [트레이더 가격 알림](skills/trader-alerts) | NYSE 거래 시간·휴장일과 지연 시세(Yahoo/Stooq)를 바탕으로 손절·목표가·장 마감 청산 알림을 추적하는 비주문형 가격 알림 CLI 스킬입니다. | `MIT` | 10,531 | [`PASS`](skills/trader-alerts/AUDIT.md) (2026-12-02) |
| [트레이더 실적 애널리스트](skills/trader-analyst) | SEC EDGAR XBRL 공시 데이터와 10-Q/10-K/8-K 보고서를 조회해 분기별 매출, 이익률, 희석 EPS, 전년 동기 대비 성장률 및 TTM 지표를 요약합니다. | `MIT` | 10,531 | [`PASS`](skills/trader-analyst/AUDIT.md) (2026-12-02) |
| [트레이더 주문 티켓 관리](skills/trader-broker) | 일일 리스크 검증, 단일 주문별 명시적 사용자 승인 기록, 페이퍼 트레이딩 기본 설정을 강제하는 Alpaca/IBKR 연동용 주문 티켓 및 체결 원장 CLI 스킬입니다. | `MIT` | 10,531 | [`PASS_WITH_NOTES`](skills/trader-broker/AUDIT.md) (2026-12-02) |
| [트레이더 예산 및 포지션 사이징](skills/trader-budget) | 주문 실행 없이 거래당 최대 손실, 포지션 한도, 현금 버퍼 규칙에 따라 데이 트레이딩 브래킷 주문 수량과 비중을 계산합니다. | `MIT` | 10,531 | [`PASS`](skills/trader-budget/AUDIT.md) (2026-12-02) |
| [트레이더 진입 타이머](skills/trader-entry) | Yahoo Finance 1분/5분 완성 봉을 모니터링하여 시가 범위 돌파 또는 지정 가격 돌파 시점을 주문 없이 포착합니다. | `MIT` | 10,531 | [`PASS`](skills/trader-entry/AUDIT.md) (2026-12-02) |
| [트레이더 청산 플래너](skills/trader-exit) | 진입 전 시가 범위, 지정가, 비율 또는 ATR 규칙을 사용해 손절가와 R-배수 목표가 청산 계획을 계산합니다. | `MIT` | 10,531 | [`PASS`](skills/trader-exit/AUDIT.md) (2026-12-02) |
| [트레이더 뉴스 및 8-K 모니터](skills/trader-news) | 관심 종목과 보유 종목의 최신 Yahoo Finance 뉴스 헤드라인, SEC EDGAR 8-K 공시, 일간 가격 변동을 추적합니다. | `MIT` | 10,531 | [`PASS`](skills/trader-news/AUDIT.md) (2026-12-02) |
| [미국 의회 주식 거래(PTR) 추적기](skills/trader-pelosi) | 미국 하원 서기처의 공개 STOCK Act 정기 거래 보고서(PTR)를 조회하고 PDF 공시를 구조화된 거래 내역으로 파싱합니다. | `MIT` | 10,531 | [`PASS`](skills/trader-pelosi/AUDIT.md) (2026-12-02) |
| [트레이더 리스크 검증 게이트](skills/trader-risk) | 브로커 확인 전 제안된 주식 주문을 손절매, 일일 손실 한도, 거래 시간, 중복 및 PDT 규칙에 대해 검증합니다. | `MIT` | 10,531 | [`PASS`](skills/trader-risk/AUDIT.md) (2026-12-02) |
| [미국 주식 차트 스캐너](skills/trader-scanner) | Nasdaq Trader 종목 목록과 Yahoo Finance 데이터를 스캔하여 일봉 기술적 패턴 및 장중 시가 범위 돌파 종목을 찾습니다. | `MIT` | 10,531 | [`PASS`](skills/trader-scanner/AUDIT.md) (2026-12-02) |
| [트레이더 타임머신](skills/trader-timemachine) | 최근 60일 5분봉 기반 몬테카를로 시뮬레이션과 과거 세션 재검증으로 데이 트레이딩 계획의 목표·손절 도달 확률을 계산합니다. | `MIT` | 10,531 | [`PASS`](skills/trader-timemachine/AUDIT.md) (2026-12-02) |
| [Founder CFO (단위 경제성 분석)](skills/founder-cfo) | 추적 가능한 비용 입력값을 바탕으로 단위 경제성, 손익분기점, 1년 차 월별 현금흐름, 투자 회수 기간 및 가격·판매량 민감도를 모델링합니다. | `MIT` | 5,664 | [`PASS`](skills/founder-cfo/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-agent-workflow-orchestration"></a>
#### 🔁 에이전트 워크플로우 및 오케스트레이션 (12)

_스킬 라우팅 규칙, 멀티 하네스 도구 매핑 및 에이전트 실행 오케스트레이션._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Superpowers 스킬 라우팅 규칙](skills/using-superpowers) | 응답 전 적용 가능한 스킬 호출과 우선순위를 규정하고 Claude Code·Codex·Gemini CLI·Antigravity 등 하네스별 도구 매핑을 제공하는 스킬입니다. | `MIT` | 330,792 | [`PASS`](skills/using-superpowers/AUDIT.md) (2026-12-02) |
| [컨텍스트 엔지니어링](skills/context-engineering) | 규칙 파일, 선택적 컨텍스트 로딩, 예산 압축, 신뢰 경계 및 세션 인계 계약으로 AI 코딩 에이전트 컨텍스트를 최적화합니다. | `MIT` | 121,920 | [`PASS`](skills/context-engineering/AUDIT.md) (2026-12-02) |
| [병렬 기능 개발 오케스트레이션](skills/parallel-feature-development) | 파일 소유권 경계, 인터페이스 계약, 수직/수평 슬라이스 전략 및 병합 패턴으로 다중 에이전트 병렬 기능 구현을 조율합니다. | `MIT` | 43,128 | [`PASS`](skills/parallel-feature-development/AUDIT.md) (2026-12-02) |
| [다중 에이전트 작업 조율 전략](skills/task-coordination-strategies) | 복잡한 작업을 병렬 단위로 분해하고 의존성 그래프 설계, 범위 지정 작업 명세 작성 및 에이전트 팀 간 작업 부하 균형을 조정합니다. | `MIT` | 43,128 | [`PASS`](skills/task-coordination-strategies/AUDIT.md) (2026-12-02) |
| [에이전트 팀 통신 프로토콜](skills/team-communication-protocols) | 직접 메시지/브로드캐스트 선택, 계획 승인 워크플로, 팀원 식별 및 우아한 종료 절차를 다루는 구조화된 팀 통신 프로토콜입니다. | `MIT` | 43,128 | [`PASS`](skills/team-communication-protocols/AUDIT.md) (2026-12-02) |
| [에이전트 팀 구성 패턴](skills/team-composition-patterns) | 팀 규모 휴리스틱, 프리셋 팀 템플릿, 서브에이전트 역할 선택 및 디스플레이 모드 설정으로 최적의 다중 에이전트 팀을 설계합니다. | `MIT` | 43,128 | [`PASS`](skills/team-composition-patterns/AUDIT.md) (2026-12-02) |
| [EGM 리뷰 루프](skills/egm-review-loop) | 동시 실행되는 Goldfish 서브에이전트 감사자와 Elephant 해결자를 조율하여 수렴할 때까지 설계 문서 리뷰를 반복 실행합니다. | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-review-loop/AUDIT.md) (2026-12-02) |
| [Leader (에이전트 목표 명세 작성)](skills/leader) | 간단한 아이디어를 검증 기준, 치팅 방지 규칙, 멀티 에이전트 경계가 포함된 4000자 이하 /goal 명세서로 구조화합니다. | `MIT` | 22,746 | [`PASS`](skills/leader/AUDIT.md) (2026-12-02) |
| [Neat Freak (지식·규칙·메모리 동기화)](skills/neat-freak) | 프로젝트 문서, CLAUDE.md/AGENTS.md 규칙, 에이전트 메모리를 실제 코드와 배포 상태에 맞게 정렬하는 지식 정리 스킬입니다. | `MIT` | 22,746 | [`PASS`](skills/neat-freak/AUDIT.md) (2026-12-02) |
| [PM 스킬 내비게이터](skills/pm-skills-navigator) | 검증된 사실과 가정을 기준으로 제품 수명주기 단계를 진단하고 적합한 PM 스킬 경로를 추천하는 라우팅 스킬. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/pm-skills-navigator/AUDIT.md) (2026-12-02) |
| [Arena 병렬 경합 워크플로우](skills/arena) | 여러 병렬 서브에이전트 후보를 생성해 루브릭 교차 평가 후 기준안을 선택하고 강점을 이식·검증하는 멀티 에이전트 오케스트레이션 스킬입니다. | `MIT` | 5,673 | [`PASS`](skills/arena/AUDIT.md) (2026-12-02) |
| [Benny 자동화 설정](skills/setup-benny) | 대상 저장소에 Benny 분류 및 재현 자동화 팩을 설치하고 Slack, 이슈 트래커, 제어 어댑터 설정을 구성하는 가이드입니다. | `MIT` | 5,673 | [`PASS_WITH_NOTES`](skills/setup-benny/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-agent-skill-authoring"></a>
#### 🧩 에이전트 스킬 작성 및 테스트 (13)

_AI 에이전트 스킬 작성, 구조 설계, 검색 최적화 및 동작 테스트 방법론._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Superpowers 스킬 작성 가이드](skills/writing-skills) | 테스트 주도 방식(TDD)으로 AI 에이전트 스킬을 작성, 구조화, 검색 최적화 및 서브에이전트 검증하는 방법론(선택적 Graphviz 렌더러 포함). | `MIT` | 330,792 | [`PASS`](skills/writing-skills/AUDIT.md) (2026-12-02) |
| [Distilly](skills/distilly) | 대화, 문서, 이메일 및 공개 자료를 재사용 가능한 인물 프로필 Agent Skill과 소유자 컨텍스트로 증류합니다. | `MIT` | 26,981 | [`PASS_WITH_NOTES`](skills/distilly/AUDIT.md) (2026-12-02) |
| [SkillOpt-Sleep (DSH)](skills/microsoft-skillopt-sleep) | 과거 세션을 수집·재실행하고 홀드아웃 검증 게이트를 거쳐 SKILL.md와 AGENTS.md 개선안을 스테이징하는 SkillOpt-Sleep 연동 스킬. | `MIT` | 19,495 | [`PASS`](skills/microsoft-skillopt-sleep/AUDIT.md) (2026-12-02) |
| [SkillOpt-Sleep (Codex용)](skills/microsoft-skillopt-sleep-codex) | Codex 과거 세션에서 반복 작업을 추출해 홀드아웃 검증 게이트로 스킬과 메모리를 개선하는 스킬입니다. | `MIT` | 19,495 | [`PASS_WITH_NOTES`](skills/microsoft-skillopt-sleep-codex/AUDIT.md) (2026-12-02) |
| [SkillOpt-Sleep (Cursor용)](skills/microsoft-skillopt-sleep-cursor) | Cursor 로컬 세션 기록을 분석·재실행해 홀드아웃 검증을 통과한 프로젝트 스킬 개선안을 스테이징합니다. | `MIT` | 19,495 | [`PASS_WITH_NOTES`](skills/microsoft-skillopt-sleep-cursor/AUDIT.md) (2026-12-02) |
| [SkillOpt-Sleep (Claude Code용)](skills/skillopt-sleep) | 과거 Claude Code 세션을 재생·검증해 홀드아웃 게이트를 통과한 개선안만 CLAUDE.md와 SKILL.md에 반영하는 자가 최적화 스킬입니다. | `MIT` | 19,495 | [`PASS_WITH_NOTES`](skills/skillopt-sleep/AUDIT.md) (2026-12-02) |
| [Skill Builder (Skill Seekers 플러그인)](skills/skill-builder) | 문서, GitHub 저장소, PDF, 동영상 등을 감지해 Skill Seekers MCP 서버나 CLI로 AI 스킬을 생성하는 스킬입니다. | `MIT` | 15,402 | [`PASS_WITH_NOTES`](skills/skill-builder/AUDIT.md) (2026-12-02) |
| [Skill Seekers 스킬 빌더](skills/skill-seekers) | Skill Seekers MCP 서버를 사용해 문서 사이트, GitHub 저장소, PDF, 동영상을 AI 스킬로 변환하도록 안내하는 스킬입니다. | `MIT` | 15,402 | [`PASS_WITH_NOTES`](skills/skill-seekers/AUDIT.md) (2026-12-02) |
| [PM 스킬 크리에이터](skills/pm-skill-creator) | 최대 5단계 대화를 통해 PM 프레임워크나 메모를 규격에 맞는 SKILL.md 초안으로 구조화하는 스킬. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/pm-skill-creator/AUDIT.md) (2026-12-02) |
| [Health 에이전트 설정 및 유지보수성 감사](skills/health) | Claude/Codex/Pi 설정 불일치, 훅/MCP 구성, 스킬 공급망 보안 및 AI 코드 유지보수성을 점검하고 규칙을 정돈합니다. | `MIT` | 7,672 | [`PASS_WITH_NOTES`](skills/health/AUDIT.md) (2026-12-02) |
| [Automate Me (개인 모드 스킬 생성)](skills/automate-me) | 현재 워크스페이스의 세션 기록과 사용자 질의를 바탕으로 작업 스타일을 추출해 개인 맞춤형 -mode 스킬을 작성·개선하는 워크플로우입니다. | `MIT` | 5,673 | [`PASS`](skills/automate-me/AUDIT.md) (2026-12-02) |
| [정형 검증 스킬 생성기](skills/create-formal-verification-skill) | 코드베이스의 고위험 영역에 맞는 TLA+·모델 체커 기반 로컬 검증 스킬을 생성하고 결함 탐지 여부를 실증합니다. | `MIT` | 5,673 | [`PASS`](skills/create-formal-verification-skill/AUDIT.md) (2026-12-02) |
| [E2E 검증 스킬 생성기](skills/create-verification-skill) | 저장소를 분석해 실행·점검·조작·증적 수집·정리 절차와 기능 맵을 갖춘 프로젝트 로컬 검증 스킬을 생성하고 실행 검증합니다. | `MIT` | 5,673 | [`PASS`](skills/create-verification-skill/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-education-learning-guides"></a>
#### 🎓 교육 및 학습 가이드 (2)

_제품 온보딩, 인터랙티브 튜토리얼 추천, 강의 탐색 및 학습 리소스 안내._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Claude Academy 가이드](skills/academy-guide) | 사용자가 Claude 및 관련 제품 학습 방법을 질문할 때 Anthropic 공식 카탈로그에서 강좌·튜토리얼·활용 사례를 추천하는 스킬입니다. | `Apache-2.0` | 203,366 | [`PASS_WITH_NOTES`](skills/academy-guide/AUDIT.md) (2026-12-02) |
| [Google Classroom 관리](skills/gws-classroom) | gws CLI를 통해 Google Classroom 수업, 과제, 명단, 초대, 성적 기간 및 사용자 프로필을 관리합니다. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-classroom/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-critical-thinking-verification"></a>
#### 🧐 비판적 사고 및 사실 검증 (3)

_사실 확인 질문, 추론 가정 검증, 누락된 맥락 점검 및 AI 응답 비판적 검토._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [비판적 검토 넛지 (Discernment Nudge)](skills/discernment-nudge) | 실질적인 조언이나 분석 끝에 2~3개의 구체적 후속 질문을 덧붙여 사용자가 사실 확인, 가정 점검 및 누락된 맥락을 파악하도록 돕습니다. | `Apache-2.0` | 203,366 | [`PASS`](skills/discernment-nudge/AUDIT.md) (2026-12-02) |
| [의심 주도 개발 (Doubt-Driven Development)](skills/doubt-driven-development) | 중요한 엔지니어링 결정을 격리된 컨텍스트의 적대적 리뷰로 교차 검증하고 제한된 루프와 선택적 사용자 승인 교차 모델 검토를 수행하는 프로토콜입니다. | `MIT` | 121,920 | [`PASS`](skills/doubt-driven-development/AUDIT.md) (2026-12-02) |
| [자율 리서치 프로토콜](skills/autonomous-investigation) | 질문 예산, 검색 계획 게이트, Fact/Inference/Assumption 근거 라벨링 및 비교 가능한 출력 스키마를 정의하는 자율 AI 조사 프로토콜. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/autonomous-investigation/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-mcp-server-development"></a>
#### 🔌 MCP 서버 개발 (1)

_Model Context Protocol(MCP) 서버 설계, SDK 구현, 스키마 검증 및 평가 하네스 구축을 위한 스킬._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [MCP 서버 개발 및 평가 가이드](skills/mcp-builder) | TypeScript(v1/v2) 및 Python(FastMCP)으로 고품질 MCP 서버를 설계·구현·테스트하기 위한 개발 가이드와 평가 도구. | `Apache-2.0` | 203,366 | [`PASS`](skills/mcp-builder/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-prompt-engineering-evals"></a>
#### ✨ 프롬프트 엔지니어링 및 평가 (2)

_AI 에이전트 및 스킬의 작성, 벤치마킹 평가, 프롬프트·트리거 최적화를 위한 도구 모음입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Agent Skill 제작 및 평가 최적화 도구](skills/skill-creator) | 구조화된 평가, 블라인드 비교, HTML 리뷰 뷰어 및 트리거 설명 최적화를 통해 Agent Skill을 작성·벤치마킹·반복 개선하는 스킬입니다. | `Apache-2.0` | 203,366 | [`PASS`](skills/skill-creator/AUDIT.md) (2026-12-02) |
| [Prompt Master](skills/prompt-master) | 14가지 도구별 템플릿으로 라우팅하고 범위 및 근거 제약을 적용해 불필요한 토큰 낭비를 줄이는 프롬프트 엔지니어링 스킬입니다. | `MIT` | 16,511 | [`PASS`](skills/prompt-master/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-mobile-app-development"></a>
#### 📱 모바일 앱 개발 (23)

_iOS, Android, React Native, Expo 등 모바일 앱 개발 및 성능 최적화._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Expo / React Native 애니메이션 구현](skills/animate-expo) | Reanimated, Gesture Handler, Expo Router, Haptics를 활용해 UI 스레드에서 60~120fps의 부드러운 모바일 애니메이션과 제스처를 구현합니다. | `MIT` | 61,969 | [`PASS`](skills/animate-expo/AUDIT.md) (2026-12-02) |
| [React Native & Expo 모범 사례](skills/react-native-skills) | FlashList 가상화, Reanimated 애니메이션, 네이티브 내비게이션 및 모바일 UI 최적화를 다루는 React Native/Expo 가이드. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/react-native-skills/AUDIT.md) (2026-12-02) |
| [Appllama 모바일 앱 디자인 스킬](skills/appllama-app-design-skill) | Apple HIG 준수, 시맨틱 컬러, Reanimated 모션, 시뮬레이터 전체 플로우 검증을 포함한 Expo / React Native 화면 구현 가이드입니다. | `MIT` | 5,747 | [`PASS`](skills/appllama-app-design-skill/AUDIT.md) (2026-12-02) |
| [Appllama 활용 스킬](skills/appllama-usage) | Appllama MCP로 상위 매출 모바일 앱의 화면, 플로우, UI 요소를 리서치하고 이를 모바일 앱 구현에 적용하는 가이드입니다. | `MIT` | 5,747 | [`PASS`](skills/appllama-usage/AUDIT.md) (2026-12-02) |
| [Expo 네이티브 모듈 마이그레이션](skills/expo-migrate-module) | Apple/Swift Expo 네이티브 모듈을 JS/TS 계약을 유지한 채 Expo Modules API 1.0 DSL에서 2.0 매크로 API(@ExpoModule, @JS, @Event, @SharedObject, @Record)로 마이그레이션하는 스킬. | `MIT` | 4,290 | [`PASS`](skills/expo-migrate-module/AUDIT.md) (2026-12-04) |
| [EAS 앱 스토어 배포](skills/eas-app-stores) | EAS를 사용해 iOS 및 Android 앱을 빌드하고 TestFlight, App Store, Google Play에 제출합니다. | `MIT` | 4,278 | [`PASS`](skills/eas-app-stores/AUDIT.md) (2026-12-02) |
| [Expo Simulators (EAS Simulator)](skills/eas-simulator) | 클라우드 원격 iOS/Android 시뮬레이터에서 앱을 실행·제어하며 브라우저 미리보기와 실시간 Fast Refresh를 지원합니다. | `MIT` | 4,278 | [`PASS_WITH_NOTES`](skills/eas-simulator/AUDIT.md) (2026-12-02) |
| [EAS Update (OTA 업데이트)](skills/eas-update) | expo-updates와 EAS CLI로 OTA JavaScript 및 에셋 업데이트를 구성·배포·테스트·디버깅합니다. | `MIT` | 4,278 | [`PASS`](skills/eas-update/AUDIT.md) (2026-12-02) |
| [EAS Update 인사이트](skills/eas-update-insights) | 배포된 EAS Update의 상태(충돌률, 설치 수, 고유 사용자, 페이로드 크기, 임베디드 대비 OTA 비율)를 조회합니다. | `MIT` | 4,278 | [`PASS_WITH_NOTES`](skills/eas-update-insights/AUDIT.md) (2026-12-02) |
| [Expo 애니메이션](skills/expo-animation) | Reanimated, Gesture Handler, Expo Router, expo-haptics를 활용해 부드러운 React Native 및 Expo 모바일 애니메이션을 구현합니다. | `MIT` | 4,278 | [`PASS`](skills/expo-animation/AUDIT.md) (2026-12-02) |
| [Expo App Clip](skills/expo-app-clip) | Expo 앱에 iOS App Clip 타깃을 추가하고 AASA, 연결 도메인, 스마트 앱 배너 및 TestFlight 배포를 구성합니다. | `MIT` | 4,278 | [`PASS_WITH_NOTES`](skills/expo-app-clip/AUDIT.md) (2026-12-02) |
| [Expo 브라운필드 통합](skills/expo-brownfield) | 기존 iOS/Android 네이티브 앱에 Expo 및 React Native를 통합하는 가이드를 제공합니다(분리형 AAR/XCFramework 및 통합형 지원). | `MIT` | 4,278 | [`PASS`](skills/expo-brownfield/AUDIT.md) (2026-12-02) |
| [Expo 데이터 페칭](skills/expo-data-fetching) | Expo 앱의 fetch, React Query, 인증 토큰 관리, 오프라인 지원, 요청 취소 및 Expo Router 데이터 로더 구현과 디버깅을 지원합니다. | `MIT` | 4,278 | [`PASS`](skills/expo-data-fetching/AUDIT.md) (2026-12-02) |
| [Expo 개발 클라이언트](skills/expo-dev-client) | 실기기 네이티브 코드 테스트를 위해 로컬 또는 EAS Build 및 TestFlight를 통해 Expo 개발 클라이언트를 빌드하고 배포합니다. | `MIT` | 4,278 | [`PASS`](skills/expo-dev-client/AUDIT.md) (2026-12-02) |
| [Expo DOM 컴포넌트](skills/expo-dom) | Expo의 'use dom' 지시문을 사용해 네이티브 WebView와 웹에서 React 웹 코드를 동일하게 실행합니다. | `MIT` | 4,278 | [`PASS`](skills/expo-dom/AUDIT.md) (2026-12-02) |
| [Expo 예제 모음](skills/expo-examples) | 공식 expo/examples 통합 템플릿을 검색해 기존 앱에 안전하게 적용하거나 @expo/agent-cli로 새 프로젝트를 스캐폴딩합니다. | `MIT` | 4,278 | [`PASS`](skills/expo-examples/AUDIT.md) (2026-12-02) |
| [Expo 네이티브 모듈](skills/expo-module) | Swift, Kotlin, TypeScript 기반 Expo Modules API로 네이티브 모듈, 뷰, 라이프사이클 훅 및 Config Plugin을 작성합니다. | `MIT` | 4,278 | [`PASS`](skills/expo-module/AUDIT.md) (2026-12-02) |
| [Expo 개요 및 작업 라우터](skills/expo-overview) | Expo 및 EAS 작업의 진입점 스킬입니다. 프로젝트 SDK 버전 확인, 공통 설정 규칙 적용, 적합한 세부 스킬 라우팅을 안내합니다. | `MIT` | 4,278 | [`PASS`](skills/expo-overview/AUDIT.md) (2026-12-02) |
| [Expo 프로젝트 구조](skills/expo-project-structure) | 신규 Expo Router 앱을 위한 권장 폴더 구조 가이드입니다. 라우트 전용 src/app, screens, components, 서버 코드 분리를 다룹니다. | `MIT` | 4,278 | [`PASS`](skills/expo-project-structure/AUDIT.md) (2026-12-02) |
| [Expo Router 내비게이션](skills/expo-router) | Expo Router의 파일 기반 라우팅, NativeTabs, 네이티브 Stack, 모달, 폼 시트, 헤더 및 검색 바 구성 가이드입니다. | `MIT` | 4,278 | [`PASS`](skills/expo-router/AUDIT.md) (2026-12-02) |
| [Expo UI (@expo/ui)](skills/expo-ui) | @expo/ui로 SwiftUI 및 Jetpack Compose 기반 네이티브 UI를 구현하는 가이드입니다. 범용 컴포넌트와 로컬 타입 조회 스크립트를 제공합니다. | `MIT` | 4,278 | [`PASS`](skills/expo-ui/AUDIT.md) (2026-12-02) |
| [Expo SDK 업그레이드](skills/expo-upgrade) | Expo SDK 업그레이드, 의존성 충돌 해결, React 19 및 React Compiler 적용, 지원 중단 패키지 마이그레이션 가이드입니다. | `MIT` | 4,278 | [`PASS`](skills/expo-upgrade/AUDIT.md) (2026-12-02) |
| [웹에서 Expo 네이티브로 마이그레이션](skills/expo-web-to-native) | Next.js·Vite 등 웹 React 앱을 단계적으로 Expo 네이티브 iOS/Android 앱으로 전환·재설계하는 마이그레이션 가이드입니다. | `MIT` | 4,278 | [`PASS`](skills/expo-web-to-native/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-academic-research-papers"></a>
#### 📑 학술 연구 및 논문 (1)

_학술 논문 검색, arXiv·PDF·Markdown 읽기, 인용 메타데이터 조회 및 연구 문헌 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Hugging Face 논문 페이지 연동](skills/huggingface-papers) | Hugging Face Paper Pages와 arXiv 논문을 Markdown으로 조회하고 구조화된 메타데이터 및 연결된 모델·데이터셋·Space를 검색합니다. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-papers/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-monitoring-observability"></a>
#### 📡 모니터링 및 관측성 (3)

_애플리케이션 성능 모니터링, 텔레메트리 계측, 메트릭 조회, 오류 추적 및 분산 트레이싱._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Observability and Instrumentation (관측성 및 계측)](skills/observability-and-instrumentation) | 상관 ID 기반 구조화 JSON 로깅, RED/USE 메트릭, OpenTelemetry 분산 트레이싱 및 증상 기반 알림·런북 설계를 다루는 프로덕션 관측성 계측 스킬. | `MIT` | 122,891 | [`PASS`](skills/observability-and-instrumentation/AUDIT.md) (2026-12-06) |
| [Google Workspace 관리 보고서 (gws)](skills/gws-admin-reports) | gws CLI로 Google Workspace Admin SDK 감사 로그, 사용량 보고서 및 알림 채널을 조회·관리하는 스킬입니다. | `Apache-2.0` | 32,600 | [`PASS_WITH_NOTES`](skills/gws-admin-reports/AUDIT.md) (2026-12-02) |
| [EAS Observe 모니터링](skills/eas-observe) | expo-observe를 설정하고 EAS CLI로 앱 시작, 라우트, 커스텀 이벤트, 오류 및 네트워크 트레이스를 조회합니다. | `MIT` | 4,278 | [`PASS`](skills/eas-observe/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-payment-ecommerce"></a>
#### 💳 결제 및 전자상거래 (17)

_결제 처리, 청구 및 과금, 체크아웃, 마켓플레이스 정산, KYC 인증 및 전자상거래 수익 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Amazon 리스팅 경쟁사 분석 스킬](skills/amazon-listing-competitor-analysis-skill) | BrowserAct API로 Amazon ASIN 데이터를 추출해 SEO, 카피, 이미지, 리뷰 공백과 전략적 기회를 도출합니다. | `MIT` | 6,454 | [`PASS`](skills/amazon-listing-competitor-analysis-skill/AUDIT.md) (2026-12-02) |
| [Stripe Connect 구성 추천](skills/connect-recommend) | 비즈니스 모델과 코드베이스를 분석해 Stripe Connect 계정 구성, 결제 패턴, 손실 책임 및 임베디드 컴포넌트를 추천합니다. | `MIT` | 2,107 | [`PASS`](skills/connect-recommend/AUDIT.md) (2026-12-02) |
| [Stripe Connect 인증 요구사항 조회](skills/connect-required-verification-information) | 플랫폼 국가, 계정 국가, 사업자 유형 및 기능별로 Stripe Connect 온보딩과 KYC 필수 검증 항목을 조회합니다. | `MIT` | 2,107 | [`PASS`](skills/connect-required-verification-information/AUDIT.md) (2026-12-02) |
| [Metronome 사용량 기반 과금 가이드](skills/metronome) | 이벤트 수집, 과금 지표, 계약 및 요율표, 크레딧 관리, Stripe 인보이스 연동까지 Metronome 사용량 기반 빌링 통합을 안내합니다. | `MIT` | 2,107 | [`PASS`](skills/metronome/AUDIT.md) (2026-12-02) |
| [Stripe Apps 개발 가이드](skills/stripe-apps) | Stripe Apps, 대시보드 UI 확장, 스크립트 확장, 백엔드, 웹훅 및 Secret Store 통합 구축과 검토를 지원합니다. | `MIT` | 2,107 | [`PASS`](skills/stripe-apps/AUDIT.md) (2026-12-02) |
| [Stripe 연동 모범 사례](skills/stripe-best-practices) | Checkout, PaymentIntents, Connect v2, Billing, Metronome, Stripe Tax 및 Treasury를 다루는 공식 통합·보안 가이드. | `MIT` | 2,107 | [`PASS`](skills/stripe-best-practices/AUDIT.md) (2026-12-02) |
| [Stripe Connect 구성 추천](skills/stripe-connect-recommend) | 비즈니스 URL, 설명 또는 코드베이스를 분석해 적합한 Stripe Connect v2 구성, 결제 패턴, 수수료 주체 및 임베디드 컴포넌트를 추천합니다. | `MIT` | 2,107 | [`PASS`](skills/stripe-connect-recommend/AUDIT.md) (2026-12-02) |
| [Stripe Connect 인증 요건 조회](skills/stripe-connect-required-verification-information) | Stripe 공식 문서 엔드포인트를 조회하여 국가, 사업자 유형 및 기능별 Connect 계정 KYC/KYB 검증 요건을 안내합니다. | `MIT` | 2,107 | [`PASS`](skills/stripe-connect-required-verification-information/AUDIT.md) (2026-12-02) |
| [Stripe 문서 조회](skills/stripe-docs) | Stripe CLI를 통해 제한된 문서를 포함한 Stripe 공식 문서와 API 레퍼런스를 터미널에서 검색하고 조회합니다. | `MIT` | 2,107 | [`PASS`](skills/stripe-docs/AUDIT.md) (2026-12-02) |
| [Stripe 구현 플래너](skills/stripe-implementation-planner) | 비즈니스 및 결제 모델에 맞춰 `stripe tools plan` CLI 또는 MCP로 Stripe 제품 선택과 연동 아키텍처를 설계합니다. | `MIT` | 2,107 | [`PASS`](skills/stripe-implementation-planner/AUDIT.md) (2026-12-02) |
| [Stripe & Metronome 사용량 기반 과금 가이드](skills/stripe-metronome) | Metronome 사용량 기반 과금 연동, 이벤트 수집, 계약 및 요율표 설계, 크레딧 관리와 Stripe 청구서 동기화를 안내합니다. | `MIT` | 2,107 | [`PASS_WITH_NOTES`](skills/stripe-metronome/AUDIT.md) (2026-12-02) |
| [Stripe Pay B2B 송금](skills/stripe-pay) | `stripe pay` 및 Stripe Directory를 사용해 사전 확인과 드라이런 안전장치 하에 다른 Stripe 비즈니스로 송금하거나 결제 링크를 조회합니다. | `MIT` | 2,107 | [`PASS_WITH_NOTES`](skills/stripe-pay/AUDIT.md) (2026-12-02) |
| [Stripe Apps 및 확장 기능 개발](skills/stripe-stripe-apps) | Stripe Apps, 대시보드 UI 확장, 스크립트 확장, 커스텀 워크플로우 액션 및 Secret Store 인증 구현과 배포를 안내합니다. | `MIT` | 2,107 | [`PASS`](skills/stripe-stripe-apps/AUDIT.md) (2026-12-02) |
| [Stripe 통합 모범 사례](skills/stripe-stripe-best-practices) | Checkout Sessions, PaymentIntents, Connect v2, Billing, Tax, Treasury 및 API 키·웹훅 보안 모범 사례를 안내합니다. | `MIT` | 2,107 | [`PASS`](skills/stripe-stripe-best-practices/AUDIT.md) (2026-12-02) |
| [Stripe 문서 조회](skills/stripe-stripe-docs) | 공식 Stripe CLI를 통해 터미널에서 Stripe 문서, API 레퍼런스 및 권한 제한 문서를 검색·열람하는 스킬입니다. | `MIT` | 2,107 | [`PASS`](skills/stripe-stripe-docs/AUDIT.md) (2026-12-02) |
| [Stripe 구현 플래너](skills/stripe-stripe-implementation-planner) | 비즈니스 모델과 결제 요구사항에 맞춰 `stripe tools plan` CLI로 Stripe 제품 선택 및 연동 아키텍처를 설계하는 스킬입니다. | `MIT` | 2,107 | [`PASS`](skills/stripe-stripe-implementation-planner/AUDIT.md) (2026-12-02) |
| [Stripe Pay 송금 워크플로우](skills/stripe-stripe-pay) | 공식 Stripe CLI(`stripe directory` / `stripe pay`)로 수신자를 확인하고 드라이런 및 사용자 승인 후 다른 Stripe 비즈니스에 송금하는 스킬입니다. | `MIT` | 2,107 | [`PASS_WITH_NOTES`](skills/stripe-stripe-pay/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-seo-search-marketing"></a>
#### 🧭 SEO·AI 검색 및 앱스토어 최적화 (11)

_기술 SEO 감사, 키워드 리서치, 순위 추적, Search Console 분석, AI 검색 가시성(AEO/GEO) 및 앱스토어 최적화._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [AI 검색 최적화 (AI SEO / AEO·GEO)](skills/ai-seo) | ChatGPT, Perplexity, Google AI Overviews 등 AI 검색 답변에서 인용 및 추천을 얻도록 사이트와 콘텐츠를 최적화합니다. | `MIT` | 63,864 | [`PASS`](skills/ai-seo/AUDIT.md) (2026-12-02) |
| [앱스토어 최적화 (ASO Audit)](skills/aso) | Apple App Store 및 Google Play 등록 정보를 감사·최적화합니다. 제목, 키워드, 스크린샷, 평점 및 경쟁 앱 비교를 지원합니다. | `MIT` | 63,864 | [`PASS`](skills/aso/AUDIT.md) (2026-12-02) |
| [AI 검색 가시성 분석 (GEO/AEO)](skills/ai-visibility) | GA4 유입 데이터와 Search Console을 활용해 ChatGPT, Perplexity, Claude, Gemini의 실제 트래픽과 인용 페이지를 진단하는 SEO/GEO 스킬. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/ai-visibility/AUDIT.md) (2026-12-02) |
| [백링크 프로필 점검](skills/backlink-check) | DataForSEO, Ahrefs, Semrush 및 GA4 데이터를 바탕으로 도메인의 백링크, 앵커 텍스트 분포, 경쟁사 링크 격차를 분석하는 SEO 스킬. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/backlink-check/AUDIT.md) (2026-12-02) |
| [경쟁사 키워드 갭 분석](skills/competitor-gap) | DataForSEO·Ahrefs·Semrush의 경쟁사 순위 추정치와 Google Search Console 실제 데이터를 비교해 키워드 공백을 발굴하는 SEO 스킬. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/competitor-gap/AUDIT.md) (2026-12-02) |
| [SERP 기반 SEO 콘텐츠 브리프](skills/content-brief) | 실제 Google 상위 노출 페이지, Google Ads 키워드 지표, Search Console 내부 링크 데이터를 바탕으로 SEO 글 개요를 작성하는 스킬. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/content-brief/AUDIT.md) (2026-12-02) |
| [키워드 리서치](skills/keyword-research) | Google Ads 검색량/CPC, Search Console 순위, DataForSEO 검색 의도·난이도 데이터를 결합해 우선순위가 정리된 콘텐츠 클러스터를 구축하는 키워드 리서치 워크플로우입니다. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/keyword-research/AUDIT.md) (2026-12-02) |
| [검색 순위 추적](skills/rank-tracking) | 별도 순위 추적기 구독 없이 Google Search Console 실제 데이터를 기반으로 두 기간 사이의 키워드 및 페이지 순위 변동을 비교 분석합니다. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/rank-tracking/AUDIT.md) (2026-12-02) |
| [SEO 사이트 감사](skills/seo-audit) | Google Search Console과 GA4 실제 데이터를 기반으로 색인 상태, 트래픽 하락 페이지, CTR 이상, 키워드 잠식 문제를 진단하는 SEO 감사 워크플로우입니다. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/seo-audit/AUDIT.md) (2026-12-02) |
| [SEO vs 광고 중복 분석](skills/seo-vs-ads) | Google Ads 검색어와 Search Console 자연 검색 순위를 교차 분석해 중복 지출 중인 키워드, 낭비되는 광고비, 콘텐츠 공백을 찾아냅니다. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/seo-vs-ads/AUDIT.md) (2026-12-02) |
| [SEO 도메인 마이그레이션](skills/domain-migration) | 검색 순위 손실 없이 도메인 변경, 서브도메인 통합 및 URL 정리를 수행할 수 있도록 1:1 리다이렉트 설정, Canonical/Schema 전환 및 검증 스크립트를 제공합니다. | `MIT` | 2,372 | [`PASS_WITH_NOTES`](skills/domain-migration/AUDIT.md) (2026-12-12) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-marketing-analytics"></a>
#### 📈 마케팅 및 프로덕트 분석 (2)

_이벤트 추적 설계, GA4/GTM/PostHog 계측, UTM 거버넌스 및 마케팅 어트리뷰션 모델링._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [마케팅·제품 애널리틱스 (Analytics)](skills/analytics) | GA4, GTM, Mixpanel, PostHog 환경의 이벤트 추적 계획 수립·감사, UTM 규칙 및 지표 계산 검증을 지원합니다. | `MIT` | 63,864 | [`PASS`](skills/analytics/AUDIT.md) (2026-12-02) |
| [마케팅 어트리뷰션 (Attribution)](skills/attribution) | 기여 모델 비교, MMM·증분 테스트, 자가 보고 설문 및 퍼스트파티 ID 병합으로 채널별 실제 매출 기여도를 분석합니다. | `MIT` | 63,864 | [`PASS`](skills/attribution/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-marketing-growth"></a>
#### 🚀 마케팅 및 그로스 (9)

_브랜드 포지셔닝, B2B 아웃바운드, 커뮤니티 주도 성장, 경쟁사 분석, 카피라이팅 및 고객 확보 그로스 마케팅 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [광고 크리에이티브 제작 (Ad Creative)](skills/ad-creative) | Google·Meta·LinkedIn·TikTok용 광고 카피, 이미지·숏폼 영상 포맷, 훅 시스템 및 오프라인 HTML 승인 리뷰 페이지 제작을 지원하는 퍼포먼스 광고 스킬입니다. | `MIT` | 63,864 | [`PASS_WITH_NOTES`](skills/ad-creative/AUDIT.md) (2026-12-02) |
| [유료 광고 운영 및 최적화 (Paid Ads)](skills/ads) | Google, Meta, LinkedIn 유료 광고 캠페인을 기획·감사·최적화합니다. 투자 회수 계산, RSA 규격 및 라이브 계정 가드레일을 제공합니다. | `MIT` | 63,864 | [`PASS`](skills/ads/AUDIT.md) (2026-12-02) |
| [이탈 방지 및 리텐션 (Churn Prevention)](skills/churn-prevention) | 해지 플로우, 이탈 설문, 맞춤형 유지 오퍼, 고객 건강도 점수 및 결제 실패 복구(Dunning)로 SaaS 이탈률을 낮춥니다. | `MIT` | 63,864 | [`PASS`](skills/churn-prevention/AUDIT.md) (2026-12-02) |
| [공동 마케팅 파트너십 (Co-Marketing)](skills/co-marketing) | SaaS 공동 마케팅 파트너 발굴, 적합성 평가, 공동 웨비나·콘텐츠 캠페인 기획 및 파트너십 계약 구조화를 지원합니다. | `MIT` | 63,864 | [`PASS`](skills/co-marketing/AUDIT.md) (2026-12-02) |
| [콜드 이메일 및 아웃바운드 작성](skills/cold-email) | 도달률, DNS 웜업, 규정 준수를 고려해 자연스러운 B2B 콜드 이메일, 후속 시퀀스, 답장 대응을 작성하는 스킬입니다. | `MIT` | 63,864 | [`PASS`](skills/cold-email/AUDIT.md) (2026-12-02) |
| [커뮤니티 마케팅 전략](skills/community-marketing) | Discord, Slack, 포럼 등에서 온라인 커뮤니티를 기획·출시·성장시키고 앰배서더 프로그램과 건강 지표를 설계하는 스킬입니다. | `MIT` | 63,864 | [`PASS`](skills/community-marketing/AUDIT.md) (2026-12-02) |
| [경쟁사 프로파일링 및 시장 조사](skills/competitor-profiling) | 웹 스크래핑과 SEO·시장 데이터를 결합해 관찰 사실과 추론을 분리한 날짜별 경쟁사 분석 문서를 작성하는 스킬입니다. | `MIT` | 63,864 | [`PASS`](skills/competitor-profiling/AUDIT.md) (2026-12-02) |
| [Founder Brand (브랜드 설계)](skills/founder-brand) | 상표·도메인 확인을 포함한 비즈니스 네이밍, 브랜드 보이스·슬로건 작성 및 시장 포지셔닝에 맞춘 비주얼 아이덴티티 브리프를 제작합니다. | `MIT` | 5,664 | [`PASS`](skills/founder-brand/AUDIT.md) (2026-12-02) |
| [Founder Marketing (마케팅·론칭 캠페인 기획)](skills/founder-marketing) | 소비자 패널과 경쟁사 데이터를 바탕으로 포지셔닝, 핵심 채널, 10개 훅을 포함한 30일 출시 캠페인 및 CAC 예산 한도를 설계합니다. | `MIT` | 5,664 | [`PASS`](skills/founder-marketing/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-personal-productivity"></a>
#### ✅ 개인 생산성 및 집중 (1)

_인지 접근성, ADHD 친화적 출력 형식, 집중 보조 및 개인 작업 실행 워크플로입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [ADHD 친화적 실행 중심 출력 모드](skills/i-have-adhd) | 다음 행동 우선 제시, 번호 매긴 단계, 구체적 시간 추정, 매 턴 상태 재확인으로 ADHD 독자가 바로 실행할 수 있게 응답을 구성합니다. | `MIT` | 63,401 | [`PASS`](skills/i-have-adhd/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-backend-api-development"></a>
#### ⚙️ 백엔드 및 API 개발 (4)

_백엔드 서비스 스캐폴딩, REST/GraphQL API 설계, 라우팅, 유효성 검증 및 서버 측 프레임워크 패턴._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [API 설계 원칙 (REST & GraphQL)](skills/api-design-principles) | 리소스 모델링, 페이지네이션, DataLoader, 버전 관리, 오류 처리 및 FastAPI 템플릿을 다루는 REST/GraphQL 설계 가이드입니다. | `MIT` | 43,128 | [`PASS`](skills/api-design-principles/AUDIT.md) (2026-12-02) |
| [FastAPI 프로젝트 템플릿](skills/fastapi-templates) | 비동기 SQLAlchemy, DI, JWT/Argon2 인증 및 pytest 픽스처를 포함한 프로덕션용 FastAPI 프로젝트 템플릿입니다. | `MIT` | 43,128 | [`PASS`](skills/fastapi-templates/AUDIT.md) (2026-12-02) |
| [C# 개발자](skills/csharp-developer) | ASP.NET Core Minimal API, Entity Framework Core, Blazor, 비동기 취소 토큰 및 Span<T> 성능 튜닝 기반의 .NET 10+ 개발을 지원합니다. | `MIT` | 12,575 | [`PASS`](skills/csharp-developer/AUDIT.md) (2026-12-02) |
| [Replica 백엔드 구현 스킬](skills/replica-backend) | 인증, DB 마이그레이션, 행 수준 접근 제어, Stripe 웹훅, 트랜잭션 이메일, 백그라운드 작업 및 보안 체크리스트를 포함한 백엔드 구현 가이드입니다. | `MIT` | 11,165 | [`PASS`](skills/replica-backend/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-product-management"></a>
#### 🎯 제품 관리 및 전략 (7)

_제품 전략, PRD 작성, OKR 수립, JTBD 탐색, 백로그 명세 및 제품 실행 관리._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [팀 OKR 브레인스토밍](skills/brainstorm-okrs) | 회사 전략에 맞춰 정성적 목표(Objective)와 측정 가능한 핵심 결과(Key Result)를 갖춘 3가지 팀 OKR 옵션을 도출합니다. | `MIT` | 28,445 | [`PASS`](skills/brainstorm-okrs/AUDIT.md) (2026-12-02) |
| [PRD 작성 가이드](skills/create-prd) | 시장 세그먼트, 6단계 JTBD 가치 제안, OKR 및 릴리스 범위를 포함한 간결한 8개 섹션의 PRD를 작성합니다. | `MIT` | 28,445 | [`PASS`](skills/create-prd/AUDIT.md) (2026-12-02) |
| [잡 스토리(Job Stories) 작성](skills/job-stories) | 'When [상황], I want to [동기], so I can [결과]' 형식의 JTBD 잡 스토리와 측정 가능한 인수 조건을 작성합니다. | `MIT` | 28,445 | [`PASS`](skills/job-stories/AUDIT.md) (2026-12-02) |
| [PoL 검증 프로브 어드바이저](skills/pol-probe-advisor) | 제품 가설, 리스크, 리소스에 맞춰 타당성 점검·과업 테스트·시뮬레이션 등 가장 비용 효율적인 PoL 검증 방식을 추천합니다. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/pol-probe-advisor/AUDIT.md) (2026-12-02) |
| [포지셔닝 스테이트먼트 작성](skills/positioning-statement) | 제프리 무어 프레임워크를 기반으로 타깃 고객, 미충족 니즈, 카테고리, 핵심 가치, 경쟁 차별화를 명확히 정의합니다. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/positioning-statement/AUDIT.md) (2026-12-02) |
| [포지셔닝 워크숍](skills/positioning-workshop) | 대화형 질문을 통해 타깃 고객, 미충족 니즈, 카테고리, 핵심 편익, 차별화 포인트를 도출해 포지셔닝 문장을 완성합니다. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/positioning-workshop/AUDIT.md) (2026-12-02) |
| [AI 제품 추천 캔버스](skills/recommendation-canvas) | AI 제품 아이디어를 비즈니스·고객 성과, 가설, 포지셔닝, PESTEL 리스크, SMART 지표 관점에서 평가해 의사결정 문서를 작성합니다. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/recommendation-canvas/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-os-system-utilities"></a>
#### 🖥️ OS 및 시스템 유틸리티 (1)

_로컬 OS 진단, 디스크 용량 분석, 캐시 정리 및 데스크톱 유지보수 도구입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [스토리지 분석 및 정리 도우미](skills/storage-analyzer) | macOS/Windows/Linux 디스크 사용량을 읽기 전용으로 스캔해 3단계 분류와 로컬 보호 삭제 UI를 갖춘 HTML 보고서를 생성합니다. | `MIT` | 22,746 | [`PASS_WITH_NOTES`](skills/storage-analyzer/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-social-media-marketing"></a>
#### 📢 소셜 미디어 및 콘텐츠 배포 (35)

_소셜 미디어 계정 관리, 동영상·게시물 업로드, 예약 발행 및 크리에이터 콘텐츠 배포 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Alipay Life 동영상 업로드](skills/alipay-upload) | sau CLI를 사용해 알리페이 라이프(支付宝生活号) 계정 로그인, 상태 확인 및 커버·컬렉션을 포함한 동영상 업로드를 수행하는 스킬. | `MIT` | 17,180 | [`PASS`](skills/alipay-upload/AUDIT.md) (2026-12-02) |
| [바이자하오(百家号) 동영상 업로드](skills/baijiahao-upload) | sau CLI로 바이두 바이자하오 로그인 확인 및 제목·설명·태그·썸네일·모음집을 포함한 동영상 업로드를 수행하는 스킬. | `MIT` | 17,180 | [`PASS`](skills/baijiahao-upload/AUDIT.md) (2026-12-02) |
| [비리비리(Bilibili) 동영상 업로드](skills/bilibili-upload) | sau bilibili CLI로 계정 상태 확인 및 카테고리·태그·예약 설정을 포함한 동영상을 업로드하는 스킬(실행 시 biliup 자동 준비). | `MIT` | 17,180 | [`PASS_WITH_NOTES`](skills/bilibili-upload/AUDIT.md) (2026-12-02) |
| [다위하오(大鱼号) 동영상·기사 발행](skills/dayu-upload) | sau dayu CLI로 대어호에 동영상 및 HTML/Markdown/TXT 기사를 즉시·예약 발행하고 사전 준비 확인 및 결과 검증을 수행하는 스킬. | `MIT` | 17,180 | [`PASS`](skills/dayu-upload/AUDIT.md) (2026-12-02) |
| [더우인(Douyin) 동영상·이미지 게시물 업로드](skills/douyin-upload) | sau douyin CLI로 더우인 로그인, 쿠키 검증 및 동영상·다중 이미지 노트 업로드를 예약·헤드리스 옵션과 함께 수행하는 스킬. | `MIT` | 17,180 | [`PASS`](skills/douyin-upload/AUDIT.md) (2026-12-02) |
| [Facebook 개인 프로필 업로드](skills/facebook-upload) | sau CLI를 통해 Facebook 개인 프로필 로그인, 동영상·이미지 게시, 게시물 검증 및 삭제를 수행하는 스킬. | `MIT` | 17,180 | [`PASS`](skills/facebook-upload/AUDIT.md) (2026-12-02) |
| [Hupu 동영상 업로드](skills/hupu-upload) | sau CLI를 사용해 Hupu(후푸) 계정 상태 확인 및 썸네일 지정 동영상 업로드를 수행하는 스킬. | `MIT` | 17,180 | [`PASS`](skills/hupu-upload/AUDIT.md) (2026-12-02) |
| [Instagram 릴스 및 캐러셀 업로드](skills/instagram-upload) | sau CLI로 Instagram 독립 웹에 로그인해 릴스, 단일 사진, 캐러셀을 게시·검증·삭제하는 스킬. | `MIT` | 17,180 | [`PASS`](skills/instagram-upload/AUDIT.md) (2026-12-02) |
| [Kuaishou(콰이쇼우) 동영상·이미지 업로드](skills/kuaishou-upload) | sau CLI를 통해 콰이쇼우 로그인, 쿠키 확인 및 동영상·이미지 게시물 즉시/예약 발행을 수행하는 스킬. | `MIT` | 17,180 | [`PASS`](skills/kuaishou-upload/AUDIT.md) (2026-12-02) |
| [Facebook 페이지 업로드 및 예약 관리](skills/meta-upload) | sau CLI를 통해 Facebook 페이지 로그인, 동영상·이미지 즉시 또는 예약 게시, 검증 및 삭제를 수행하는 스킬. | `MIT` | 17,180 | [`PASS`](skills/meta-upload/AUDIT.md) (2026-12-02) |
| [Social Auto Upload 멀티 플랫폼 라우터](skills/social-auto-upload) | social-auto-upload의 통합 진입 스킬로, 대상 플랫폼과 콘텐츠 유형에 맞는 전용 게시 워크플로우를 선택한다. | `MIT` | 17,180 | [`PASS`](skills/social-auto-upload/AUDIT.md) (2026-12-02) |
| [WeChat 채널(视频号) 동영상 업로드](skills/tencent-upload) | sau tencent CLI를 통해 위챗 채널 로그인, 동영상 즉시/예약 게시 및 초안 저장을 수행하는 스킬. | `MIT` | 17,180 | [`PASS`](skills/tencent-upload/AUDIT.md) (2026-12-02) |
| [광고 라이브러리 분석](skills/ad-library-teardown) | Meta, Google, LinkedIn의 공개 광고를 분석하여 경쟁사의 메시징 전략, 훅, 오퍼, CTA, 영상 스크립트 및 테스트 아이디어를 도출합니다. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/ad-library-teardown/AUDIT.md) (2026-12-02) |
| [오디언스 리서치](skills/audience-research) | 공개 프로필 지표, TikTok 오디언스 인구통계, 지역·언어 신호, 댓글 등을 바탕으로 크리에이터 및 브랜드의 타겟 적합도를 평가합니다. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/audience-research/AUDIT.md) (2026-12-02) |
| [댓글 마이닝](skills/comment-mining) | TikTok, YouTube, Instagram, Facebook, Reddit, Rumble의 공개 댓글을 분석해 고객의 불만, 반론, 구매 의도 및 VOC 인사이트를 추출합니다. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/comment-mining/AUDIT.md) (2026-12-02) |
| [경쟁사 소셜 리서치](skills/competitor-social-research) | 주요 플랫폼에서 경쟁사의 소셜 미디어 전략과 게시 빈도, 고성과 콘텐츠, 메시지 공백을 비교 분석하여 실행 가능한 전략 브리프를 작성합니다. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/competitor-social-research/AUDIT.md) (2026-12-02) |
| [콘텐츠 리퍼포징](skills/content-repurposing) | 소셜 영상, 스크립트, 크리에이터 리서치 자료를 LinkedIn 포스트, X 스레드, 숏폼 대본, 뉴스레터 및 콘텐츠 캘린더로 재가공합니다. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/content-repurposing/AUDIT.md) (2026-12-02) |
| [크리에이터 프로필 분석](skills/creator-profile-teardown) | 크리에이터나 브랜드 계정의 포지셔닝, 콘텐츠 축, 아웃라이어 게시물, 반복되는 훅과 포맷을 분해하여 벤치마킹 포인트를 도출합니다. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/creator-profile-teardown/AUDIT.md) (2026-12-02) |
| [인플루언서 발굴 및 리스트업](skills/influencer-prospecting) | TikTok, Instagram, YouTube의 공개 데이터를 바탕으로 니치에 맞는 크리에이터와 제휴 후보를 발굴·평가하여 아웃리치용 CSV 리스트를 생성합니다. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/influencer-prospecting/AUDIT.md) (2026-12-02) |
| [아웃라이어 게시물 파인더](skills/outlier-post-finder) | TikTok, Instagram, YouTube, X, LinkedIn에서 평균 성과를 크게 웃도는 소셜 게시물을 찾아 반복 가능한 후크와 포맷을 추출합니다. | `MIT` | 8,549 | [`PASS`](skills/outlier-post-finder/AUDIT.md) (2026-12-02) |
| [제품 수요 및 페인포인트 리서치](skills/product-demand-research) | Reddit, TikTok, YouTube의 게시물, 댓글, 자막을 분석해 제품 아이디어를 검증하고 고객의 불편 사항과 실제 언어를 발굴합니다. | `MIT` | 8,549 | [`PASS`](skills/product-demand-research/AUDIT.md) (2026-12-02) |
| [소셜 리스닝 브리프](skills/social-listening-brief) | Reddit, TikTok, YouTube, LinkedIn 등 다양한 소셜 플랫폼의 공개 대화를 바탕으로 브랜드 언급, 감성 유의사항, 핵심 주제를 정리합니다. | `MIT` | 8,549 | [`PASS`](skills/social-listening-brief/AUDIT.md) (2026-12-02) |
| [영상 트랜스크립트 인텔리전스](skills/transcript-intelligence) | TikTok, Instagram, YouTube, Facebook, X, LinkedIn, Reddit 영상 자막에서 후크, 핵심 주장, 인용구, CTA 및 재활용 콘텐츠 아이디어를 추출합니다. | `MIT` | 8,549 | [`PASS`](skills/transcript-intelligence/AUDIT.md) (2026-12-02) |
| [LinkedIn 댓글 및 리셰어 초안 스킬](skills/linkedin-comment-drafter) | 게시물 URL을 바탕으로 7가지 템플릿과 톤 보정을 적용해 LinkedIn 댓글·리셰어 초안을 작성하고 승인 후 발행합니다. | `MIT` | 6,346 | [`PASS`](skills/linkedin-comment-drafter/AUDIT.md) (2026-12-02) |
| [LinkedIn 콘텐츠 플래너](skills/linkedin-content-planner) | 주제와 타깃 오디언스를 기반으로 필러 비율, 훅 공식, 목표 배분, 게시 시간, 일일 소통 대상을 포함한 7일 LinkedIn 콘텐츠 계획을 생성합니다. | `MIT` | 6,346 | [`PASS`](skills/linkedin-content-planner/AUDIT.md) (2026-12-02) |
| [LinkedIn 임직원 옹호 프로그램 스킬](skills/linkedin-employee-advocacy) | 14일 출시 플레이북, 게시 주기 벤치마크, 브랜드 거버넌스 SLA, ROI 측정 체계를 갖춘 팀 단위 LinkedIn 임직원 옹호 프로그램을 설계합니다. | `MIT` | 6,346 | [`PASS`](skills/linkedin-employee-advocacy/AUDIT.md) (2026-12-02) |
| [LinkedIn 참여자 분석 스킬](skills/linkedin-engager-analytics) | Apify로 게시물 좋아요·댓글 참여자를 수집해 ICP 적합도별로 분류하고 우선순위 팔로우업 및 아웃리치 목록을 생성합니다. | `MIT` | 6,346 | [`PASS`](skills/linkedin-engager-analytics/AUDIT.md) (2026-12-02) |
| [LinkedIn 훅 추출 스킬](skills/linkedin-hook-extractor) | 바이럴 LinkedIn 게시물 URL을 분석해 20가지 2026 표준 훅 공식, 구조 분석, 재사용 가능한 템플릿을 도출합니다. | `MIT` | 6,346 | [`PASS`](skills/linkedin-hook-extractor/AUDIT.md) (2026-12-02) |
| [LinkedIn 휴머나이저](skills/linkedin-humanizer) | LinkedIn 게시물과 댓글에서 AI 특유의 문체를 제거하고, 문체 밀도와 리듬을 다듬으며, 루브릭 관리 및 AI 탐지기 편차 테스트를 수행합니다. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-humanizer/AUDIT.md) (2026-12-02) |
| [LinkedIn 인터뷰어](skills/linkedin-interviewer) | 사용자 인터뷰를 통해 구체적인 수치, 전환점, 관점을 담은 스토리 뱅크를 구축하거나 게시물 뼈대를 생성하는 스킬입니다. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-interviewer/AUDIT.md) (2026-12-02) |
| [LinkedIn 게시물 라이터](skills/linkedin-post-writer) | 20가지 훅 공식과 창업자 관점을 활용해 LinkedIn 게시물을 작성하고, 근거 검증·심사·승인 후 게시까지 지원합니다. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-post-writer/AUDIT.md) (2026-12-02) |
| [LinkedIn 프로필 최적화](skills/linkedin-profile-optimizer) | 헤드라인, 소개, 추천 항목, 경력, 기술 등 LinkedIn 프로필의 9가지 핵심 요소를 진단하고 전환율을 높이도록 재작성합니다. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-profile-optimizer/AUDIT.md) (2026-12-02) |
| [LinkedIn 댓글 답글 핸들러](skills/linkedin-reply-handler) | LinkedIn의 2단계 댓글 스레드 구조를 정확히 처리하며, 저품질 댓글 필터링과 사용자 승인 기반 일괄 답글 초안을 생성합니다. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-reply-handler/AUDIT.md) (2026-12-02) |
| [LinkedIn 콘텐츠 리퍼포저](skills/linkedin-repurposer) | 트윗, 스레드, YouTube 스크립트, 블로그 글 등을 LinkedIn 알고리즘에 맞는 훅과 여백을 갖춘 네이티브 게시물로 재구성합니다. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-repurposer/AUDIT.md) (2026-12-02) |
| [LinkedIn 마케팅 스킬 번들](skills/linkedin-skills) | 승인 게이트를 갖추어 LinkedIn 게시물과 댓글의 초안 작성, 휴머나이징, 기획, 발행을 지원하는 12개 스킬 번들. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-skills/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-cli-terminal-tooling"></a>
#### ⌨️ CLI 및 터미널 도구 개발 (1)

_CLI 프레임워크, 터미널 UI, 인자 파싱, 셸 자동 완성 및 명령줄 애플리케이션 개발._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [CLI 개발자](skills/cli-developer) | Node.js, Python, Go 환경에서 인자 파싱, 대화형 프롬프트, 진행률 표시줄, 셸 자동 완성을 갖춘 크로스 플랫폼 CLI 도구를 개발합니다. | `MIT` | 12,575 | [`PASS`](skills/cli-developer/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-systems-programming"></a>
#### ⚡ 시스템 프로그래밍 (1)

_저수준 시스템 프로그래밍, 모던 C/C++ 및 네이티브 코드, 메모리 관리, SIMD, 동시성, 네이티브 빌드 도구를 다룹니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [C++ 프로](skills/cpp-pro) | Concepts, Ranges, 코루틴, RAII, SIMD, 락프리 동시성 및 CMake 기반의 모던 C++20/23 개발을 지원합니다. | `MIT` | 12,575 | [`PASS`](skills/cpp-pro/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-penetration-testing"></a>
#### ⚔️ 모의해킹 및 레드팀 (8)

_인가된 모의해킹, 레드팀 방법론, 공격 보안 도구 가이드 및 적대적 시뮬레이션을 다룹니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Active Directory 모의해킹 방법론](skills/offensive-active-directory) | BloodHound 정찰, Kerberoasting, 위임 악용, ADCS ESC1-ESC15 및 측면 이동을 다루는 인가된 AD 레드팀 평가 방법론입니다. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-active-directory/AUDIT.md) (2026-12-02) |
| [API 비즈니스 로직 모의해킹 방법론](skills/offensive-api-abuse) | 비즈니스 로직 우회, GraphQL 배칭, 웹훅 SSRF, 레이스 컨디션, JWT 변조를 다루는 인가된 API 모의해킹 방법론입니다. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-api-abuse/AUDIT.md) (2026-12-02) |
| [CI/CD 파이프라인 공격적 보안 감사](skills/offensive-cicd-pipeline) | GitHub Actions, Jenkins, GitLab CI, Azure DevOps 전반의 CI/CD 파이프라인 취약점 점검, MITRE ATT&CK 매핑 및 탐지 가이드를 다루는 레드팀 방법론입니다. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-cicd-pipeline/AUDIT.md) (2026-12-02) |
| [CI/CD 시크릿 노출 감사 방법론](skills/offensive-cicd-secrets) | 환경 변수, Vault, 클라우드 시크릿 매니저, OIDC 연동, 빌드 로그 및 캐시를 대상으로 CI/CD 자격 증명 노출을 점검하는 레드팀 방법론과 방어 지침입니다. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-cicd-secrets/AUDIT.md) (2026-12-02) |
| [클라우드(AWS/Azure/GCP) 공격적 보안 점검 방법론](skills/offensive-cloud) | AWS, Azure, GCP 환경의 자격 증명 식별, IAM 권한 상승, IMDS, 데이터 노출 및 보안 태세 점검 도구를 다루는 클라우드 모의 침투 방법론입니다. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-cloud/AUDIT.md) (2026-12-02) |
| [컨테이너 탈출 및 격리 우회 점검 방법론](skills/offensive-container-escape) | Docker, containerd, Podman의 격리 수준을 점검하는 레드팀 방법론으로 권한 마운트, 소켓 노출, 리눅스 권한, cgroup 및 런타임 CVE를 다룹니다. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-container-escape/AUDIT.md) (2026-12-02) |
| [Kubernetes 클러스터 공격적 보안 점검](skills/offensive-k8s-attacks) | Pod 정찰, RBAC 취약점, kubelet API, hostPath/hostPID 탈출, etcd 시크릿, 클라우드 IMDS 및 방어 대책을 다루는 Kubernetes 모의 침투 가이드입니다. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-k8s-attacks/AUDIT.md) (2026-12-02) |
| [NetExec (nxc) 모의해킹 레퍼런스](skills/offensive-netexec) | SMB, LDAP, WinRM, MSSQL, SSH, RDP 프로토콜 및 모듈을 포괄하는 인가된 AD 평가용 NetExec(nxc) CLI 레퍼런스입니다. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-netexec/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-product-marketing-launch"></a>
#### 🏷️ 제품 포지셔닝·브랜딩·출시 (3)

_사용자 리뷰 조사, 제품 포지셔닝, 네이밍 및 리브랜딩, 가격 전략, 랜딩 페이지, 앱 스토어 출시 워크플로우._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Replica Brand (네이밍·리브랜딩 점검)](skills/replica-brand) | 상표·도메인 스크리닝, WCAG 대비 검사 색상, 브랜드 보이스 가이드 및 코드베이스 잔여 브랜드 스캔으로 클론 앱을 리브랜딩합니다. | `MIT` | 11,165 | [`PASS`](skills/replica-brand/AUDIT.md) (2026-12-02) |
| [Replica Entrepreneur (리뷰 분석·차별화 기획)](skills/replica-entrepreneur) | 실제 공개 리뷰를 출처 링크와 함께 분류·가중치 분석하여 사용자 불만, 누락 기능, 차별화 포지셔닝과 개선 계획을 도출합니다. | `MIT` | 11,165 | [`PASS`](skills/replica-entrepreneur/AUDIT.md) (2026-12-02) |
| [Replica Launch (랜딩·가격·스토어 리스팅 점검)](skills/replica-launch) | 포지셔닝 기반 랜딩 페이지와 가격표 설계, 그리고 App Store·Google Play 글자 수 및 정책 위반 여부를 검사하는 린터를 제공합니다. | `MIT` | 11,165 | [`PASS`](skills/replica-launch/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-career-education-advising"></a>
#### 🎒 진학·커리어 자문 (1)

_대학 진학, 전공 선택, 대학원 및 실용적 커리어 의사결정 자문._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [장쉐펑 인지 프레임워크 (진학·진로 상담)](skills/zhangxuefeng-skill) | 장쉐펑의 공개 발언을 바탕으로 정립한 5가지 사고 모델과 8가지 의사결정 휴리스틱으로 전공 선택, 대학원, 진로를 분석하는 스킬. | `MIT` | 10,851 | [`PASS_WITH_NOTES`](skills/zhangxuefeng-skill/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-creative-writing-fiction"></a>
#### ✍️ 창작 및 소설 집필 (8)

_웹소설 및 창작 픽션 집필, 문체 다듬기, 플롯·인물 추적, 서사 구조 분석을 위한 카테고리입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Story (웹소설 창작 툴킷 라우터)](skills/story) | 장·단편 소설 집필, 작품 분석, AI 문체 제거, 표지 생성 등 하위 스킬로 라우팅하고 로컬 대시보드 편집기를 실행하는 메인 스킬입니다. | `MIT` | 9,064 | [`PASS`](skills/story/AUDIT.md) (2026-12-02) |
| [Story Deslop (웹소설 AI 문체 제거)](skills/story-deslop) | 표현·서술·인과관계 3개 층위에서 소설 원고의 AI 상투어와 문장 열화를 탐지하고 작품 고유의 문체를 살려 자연스럽게 교정합니다. | `MIT` | 9,064 | [`PASS`](skills/story-deslop/AUDIT.md) (2026-12-02) |
| [Story Import (기존 소설 역분석 가져오기)](skills/story-import) | 완결 또는 연재 중인 기존 소설 원고를 역분석해 설정·줄거리·본문·복선 추적 구조를 갖춘 이어쓰기 프로젝트로 변환합니다. | `MIT` | 9,064 | [`PASS`](skills/story-import/AUDIT.md) (2026-12-02) |
| [Story Long Analyze (장편 웹소설 구조 분석)](skills/story-long-analyze) | 장편 웹소설의 챕터 인덱스를 구축하고 초반 3화 진단, 회차 요약, 전개 리듬, 인물 관계도까지 단계별로 심층 분석합니다. | `MIT` | 9,064 | [`PASS`](skills/story-long-analyze/AUDIT.md) (2026-12-02) |
| [장편 웹소설 집필 (story-long-write)](skills/story-long-write) | 장편 웹소설의 기획, 권·화별 개요 작성, 연재 본문 집필, 복선 추적 및 AI 문체 점검을 지원하는 창작 워크플로우 스킬. | `MIT` | 9,064 | [`PASS_WITH_NOTES`](skills/story-long-write/AUDIT.md) (2026-12-02) |
| [소설 출간 자료 준비 (story-publish)](skills/story-publish) | 작품 설정과 개요를 바탕으로 연재 플랫폼 등록용 제목·필명·카테고리·태그·소개글을 정리하고 형식을 검증하는 스킬. | `MIT` | 9,064 | [`PASS`](skills/story-publish/AUDIT.md) (2026-12-02) |
| [소설 다중 관점 리뷰 (story-review)](skills/story-review) | 장·단편 웹소설 원고를 다중 관점으로 검토하고 AI 문체, 문장 퇴화, 문장부호 및 플랫폼 기준을 점검하는 스킬. | `MIT` | 9,064 | [`PASS`](skills/story-review/AUDIT.md) (2026-12-02) |
| [단편 웹소설 해체 분석 (story-short-analyze)](skills/story-short-analyze) | 상업 단편 웹소설의 스토리 코어, 5단 리듬, 유료화 절단점, 감정선 및 문체 지표를 정량·정성 분석하는 스킬. | `MIT` | 9,064 | [`PASS`](skills/story-short-analyze/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-digital-marketing-ads"></a>
#### 📣 디지털 마케팅 및 유료 광고 (12)

_Google, Meta 등 퍼포먼스 마케팅 플랫폼을 위한 광고 계정 구조 점검, 광고 문구 변형 생성, 확장 소재 감사 및 A/B 테스트 분석._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [A/B 테스트 통계 분석기](skills/ab-test-analyzer) | 표본 크기 계산, Z-점수·p-값·신뢰구간 기반 통계적 유의성 검증, 타당성 점검 및 세그먼트 분석을 수행하는 A/B 테스트 분석 스킬입니다. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ab-test-analyzer/AUDIT.md) (2026-12-02) |
| [A/B 테스트 설계 및 분석 (Google + Meta)](skills/ab-test-setup-and-analysis) | Google·Meta 광고와 랜딩 페이지의 분할 테스트를 통계적으로 설계하고 표본 크기 산정 및 유의성 도달 시점 판정을 지원합니다. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ab-test-setup-and-analysis/AUDIT.md) (2026-12-02) |
| [광고 계정 구조 검토 (Google + Meta)](skills/account-structure-review) | Google·Meta 광고 캠페인 구조를 목표와 예산 대비로 진단하여 과도한 세분화, 예산 분산, 타겟팅 중복 및 통합 방안을 제시합니다. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/account-structure-review/AUDIT.md) (2026-12-02) |
| [광고 카피 변형 생성기 (Google + Meta)](skills/ad-copy-variant-generator) | 성과가 우수한 Google·Meta 광고의 훅, 본문, CTA 패턴을 분석해 검증 가능한 A/B 테스트용 신규 광고 문구 변형을 생성합니다. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ad-copy-variant-generator/AUDIT.md) (2026-12-02) |
| [Google 광고 확장 소재 감사](skills/ad-extension-audit) | Google 광고의 사이트링크, 콜아웃, 구조화된 스니펫 등 확장 소재를 점검하여 누락·노후·저성과 항목을 찾아내고 대체 문구를 작성합니다. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ad-extension-audit/AUDIT.md) (2026-12-02) |
| [광고 예산 배분 최적화](skills/ad-spend-allocator) | MER, 한계 ROAS, 수확 체감 지표 및 70-20-10 프레임워크를 활용해 Google·Meta·TikTok 광고 예산을 최적화하는 스킬입니다. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ad-spend-allocator/AUDIT.md) (2026-12-02) |
| [AI 검색 가시성 감사](skills/ai-visibility-audit) | ChatGPT·Claude·Gemini·Perplexity 등 AI 답변 내 브랜드 노출도와 인용 출처를 30~50개 프롬프트 패널로 점검하고 개선안을 도출합니다. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ai-visibility-audit/AUDIT.md) (2026-12-02) |
| [광고 성과 이상 탐지](skills/anomaly-detection) | Google·Meta 광고의 CPC 급등, CVR 하락, 지출 급증 등 이상 징후를 기준선과 비교 탐지하고 추정 원인 및 조치안을 제시합니다. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/anomaly-detection/AUDIT.md) (2026-12-02) |
| [어트리뷰션 모델 비교](skills/attribution-model-comparison) | Google·Meta 전환 데이터를 라스트 클릭, 퍼스트 클릭, 선형, 시간 감쇠 등 다양한 어트리뷰션 모델로 비교 분석해 예산 배분을 개선합니다. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/attribution-model-comparison/AUDIT.md) (2026-12-02) |
| [타겟 중복 분석 (Meta)](skills/audience-overlap-analysis) | Meta 광고 세트 간 오디언스 중복으로 인한 내부 경매 경쟁과 CPM 상승을 진단하고 통합 및 제외 전략을 제시합니다. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/audience-overlap-analysis/AUDIT.md) (2026-12-02) |
| [입찰 전략 추천 (Google Ads)](skills/bid-strategy-recommendations) | Google Ads 캠페인의 전환량과 CPA 추이를 분석해 수동 CPC, 타겟 CPA/ROAS 등 맞춤 입찰 전략과 전환 계획을 제안합니다. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/bid-strategy-recommendations/AUDIT.md) (2026-12-02) |
| [AI 브랜드 답변 모니터링](skills/brand-answer-monitoring) | AI 어시스턴트가 브랜드를 설명하는 방식을 주기적으로 비교해 오류·구형 정보를 포착하고 출처 추적 및 정정 계획을 수립합니다. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/brand-answer-monitoring/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-product-management-discovery"></a>
#### 🧭 프로덕트 관리 및 디스커버리 (5)

_프로덕트 디스커버리, Lean UX, 가설 검증, 리스크 평가, 경쟁 배틀카드 및 검증 실험 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [배틀카드 빌더](skills/battle-card-builder) | 공개 근거와 출처 라벨을 기반으로 경쟁사 배틀카드, 유도 질문, 금지 발언 가이드를 작성하는 스킬. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/battle-card-builder/AUDIT.md) (2026-12-02) |
| [리스크 완화 측정 어드바이저](skills/derisk-measurement-advisor) | 내부(DUFV) 및 외부(PESTEL) 10개 차원으로 제품·AI 아이디어를 점검해 즉시 실행과 추적 항목으로 분류하는 스킬. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/derisk-measurement-advisor/AUDIT.md) (2026-12-02) |
| [에픽 가설 프레임워크](skills/epic-hypothesis) | 에픽을 검증 가능한 If/Then 가설로 구조화하고 경량 탐색 실험과 측정 가능한 검증 지표를 설계하는 스킬. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/epic-hypothesis/AUDIT.md) (2026-12-02) |
| [Lean UX 캔버스](skills/lean-ux-canvas) | 8개 영역의 Lean UX Canvas v2 워크숍을 안내해 비즈니스 문제 정의, 위험 가정 도출, 최소 실험 설계를 돕는 스킬. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/lean-ux-canvas/AUDIT.md) (2026-12-02) |
| [Proof of Life (PoL) 프로브](skills/pol-probe) | MVP 개발 전 핵심 가설을 빠르고 저렴하게 검증한 뒤 폐기하는 Proof of Life(PoL) 프로브 설계 템플릿. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/pol-probe/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-startup-business-validation"></a>
#### 💡 스타트업 전략 및 사업 검증 (5)

_사업 아이디어 검증, 시장 공백 분석, 고객 수요 검증, 포지셔닝, 가격 전략 및 시장 진출(GTM) 계획 수립._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [창업 아이디어 이사회 검증](skills/founder-board) | 세 명의 서브 에이전트가 오퍼·독점·프로덕트 프레임워크로 사업 아이디어를 평가해 리스크 메모와 투자 투표를 도출합니다. | `MIT` | 5,664 | [`PASS`](skills/founder-board/AUDIT.md) (2026-12-02) |
| [Founder Competitors (경쟁사·시장 공백 분석)](skills/founder-competitors) | 공개 출처만으로 직접·간접 경쟁사와 대체재를 조사하고, 링크가 포함된 고객 불만 분석을 통해 시장 포지셔닝 공백을 도출합니다. | `MIT` | 5,664 | [`PASS`](skills/founder-competitors/AUDIT.md) (2026-12-02) |
| [Founder Consumer (모의 소비자 패널 검증)](skills/founder-consumer) | 고객 세그먼트와 구매 행동별로 20~100명의 구매자 에이전트 패널을 시뮬레이션하여 반론, 구매율 및 적정 가격대를 집계합니다. | `MIT` | 5,664 | [`PASS`](skills/founder-consumer/AUDIT.md) (2026-12-02) |
| [Founder Launch (출시 실행 계획)](skills/founder-launch) | 저비용 실제 수요 테스트부터 주간 카운트다운, 오픈 당일 실행표, 첫 30일 점검 지표까지 날짜별 출시 계획을 수립합니다. | `MIT` | 5,664 | [`PASS`](skills/founder-launch/AUDIT.md) (2026-12-02) |
| [Founder Offer (오퍼 설계 및 재검증)](skills/founder-offer) | 구매 장벽을 비용 검증된 고가치 오퍼 스택(보너스·보증·가치 방정식 평가)으로 전환하고 소비자 패널로 수요를 재검증합니다. | `MIT` | 5,664 | [`PASS`](skills/founder-offer/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-business-strategy-ops"></a>
#### 💼 비즈니스 전략 및 운영 (3)

_사업 계획 수립, 초기 운영 프로세스, SOP, 공급업체 소싱, 가격 전략 및 단위 경제성 종합 분석._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Founder Ops (초기 운영 설계)](skills/founder-ops) | 일일 운영 주기, 공급업체 조사, 근무표, SOP, 최소 도구 스택, 인허가 체크리스트 및 리스크 대장을 작성해 첫날 운영을 구체화합니다. | `MIT` | 5,664 | [`PASS`](skills/founder-ops/AUDIT.md) (2026-12-02) |
| [Founder Plan (사업계획서 컴파일러)](skills/founder-plan) | 다른 founder 스킬 결과를 취합하고 compile.py로 수익성 판정을 계산해 사업계획서, 요약본 및 1페이지 브리프를 생성합니다. | `MIT` | 5,664 | [`PASS_WITH_NOTES`](skills/founder-plan/AUDIT.md) (2026-12-02) |
| [Founder Pricing (가격 전략 분석)](skills/founder-pricing) | 반 베스텐도르프 가격 민감도 분석, 경쟁사 가격 비교 및 단위 경제성 검증을 통해 적정 가격대, 티어 구조 및 테스트 오퍼를 도출합니다. | `MIT` | 5,664 | [`PASS`](skills/founder-pricing/AUDIT.md) (2026-12-02) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-agent-memory-context"></a>
#### 🧠 에이전트 메모리 및 지식 그래프 (1)

_지속적인 AI 어시스턴트 메모리, 지식 그래프, 엔티티-관계 저장소 및 세션 간 컨텍스트 유지 도구._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [파일 기반 영구 계획 및 작업 메모리](skills/planning-with-files) | task_plan.md·findings.md·progress.md를 디스크 기반 영구 작업 메모리로 활용하여 SHA-256 계획 무결성 검증, 논스 구분 훅 주입 및 선택적 세션 복구를 지원하는 스킬입니다. | `MIT` | 28,445 | [`PASS_WITH_NOTES`](skills/planning-with-files/AUDIT.md) (2026-12-09) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-reverse-engineering"></a>
#### 🔬 리버스 엔지니어링 및 바이너리 분석 (1)

_네이티브 실행 파일의 디스어셈블리, 디컴파일, 펌웨어 분석, 디버깅 및 리버스 엔지니어링 워크플로입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [CTF 리버스 엔지니어링 및 바이너리 분석](skills/ctf-reverse) | 바이너리·APK·WASM·펌웨어·커스텀 VM 분석을 위한 리버싱 플레이북으로 Ghidra/IDA/radare2 정적 디컴파일, Frida/GDB 동적 후킹, angr/Unicorn/Qiling 에뮬레이션 및 안티디버깅 우회를 다룹니다. | `MIT` | 3,859 | [`PASS_WITH_NOTES`](skills/ctf-reverse/AUDIT.md) (2026-12-10) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-game-development"></a>
#### 🎮 게임 개발 및 3D 엔진 (1)

_게임 엔진 연동, 씬 및 에셋 자동화, 셰이더/머티리얼 파이프라인, 인터랙티브 3D 런타임 도구._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Godogen 멀티 엔진 게임·영상 제작 가이드](skills/godogen-engine-guide) | Godot 4(C#/GDScript), Bevy, Babylon.js, three.js 및 HTML 기반 프로젝트의 엔진 선택, 빌드 게이트, 무음 실패 함정 회피, 결정론적 헤드리스 캡처 워크플로를 제공합니다. | `MIT` | 7,613 | [`PASS`](skills/godogen-engine-guide/AUDIT.md) (2026-12-10) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-osint-global-intelligence"></a>
#### 🛰️ OSINT 및 글로벌 인텔리전스 (1)

_공개 출처 정보(OSINT), 지정학적 리스크 모니터링, 국방·항공·해상 추적, 재난 경보 및 다중 도메인 상황 인식._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [이메일 도메인 보안 및 스푸핑 감사](skills/email-domain-security) | 공개 DNS TXT 레코드 기반의 수동 이메일 스푸핑 판정 및 SPF 공급망 감사 스킬. SPF/DMARC 정렬, RFC 7208 조회 한도 및 만료된 include 점검을 지원합니다. | `MIT` | 3,284 | [`PASS`](skills/email-domain-security/AUDIT.md) (2026-12-12) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-diagramming-technical-visuals"></a>
#### 📐 기술 다이어그램 및 아키텍처 시각화 (3)

_아키텍처 다이어그램, draw.io 및 SVG 기술 도식, UML, ERD, 순서도, 시퀀스 다이어그램 및 인프라 시각화._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [에디토리얼 기술 다이어그램 디자인](skills/diagram-design) | 54종의 기술 다이어그램(아키텍처, 시퀀스, ER, 워들리 맵, 간트, 생키 등)을 HTML/SVG로 생성하고 기하학 검증 및 .drawio/Mermaid/Excalidraw/PlantUML 가져오기를 지원합니다. | `MIT` | 79,930 | [`PASS_WITH_NOTES`](skills/diagram-design/AUDIT.md) (2026-12-07) |
| [Draw.io 아키텍처 스튜디오](skills/drawio-skill) | 자연어, 소스 코드, Terraform/K8s, SQL, OpenAPI, Protobuf로부터 편집 가능한 .drawio 아키텍처·UML·ERD 다이어그램을 생성, 증분 동기화 및 검증하는 스킬. | `MIT` | 11,154 | [`PASS_WITH_NOTES`](skills/drawio-skill/AUDIT.md) (2026-12-07) |
| [기술 스택 아키텍처 다이어그램](skills/stack-diagram) | 공식 브랜드 로고(AWS, GCP, Azure, K8s, CNCF, svgl)를 활용해 클라우드 아키텍처 및 서비스 토폴로지 다이어그램을 HTML, PNG, TSX로 생성합니다. | `MIT` | 3,156 | [`PASS_WITH_NOTES`](skills/stack-diagram/AUDIT.md) (2026-12-08) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-book-document-translation"></a>
#### 📖 도서 및 장문 문서 번역 (1)

_PDF/EPUB/DOCX/Markdown 도서와 장문 문서의 청크 분할 병렬 번역, 용어집 일관성 유지 및 이중언어 전자책 퍼블리싱 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [도서 병렬 번역 파이프라인](skills/translate-book) | 병렬 서브에이전트로 PDF/DOCX/EPUB/Markdown 도서 전체를 번역하며 용어집 일관성 관리, 선택적 재번역 및 이중언어 HTML/EPUB/DOCX/PDF 퍼블리싱을 지원합니다. | `MIT` | 2,537 | [`PASS_WITH_NOTES`](skills/translate-book/AUDIT.md) (2026-12-08) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-mental-models-perspectives"></a>
#### 🪞 멘탈 모델 및 인지 증류 (1)

_1차 자료에서 멘탈 모델, 의사결정 휴리스틱, 행동 패턴 및 검증 가능한 사고 관점을 추출하는 스킬 모음입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Nuwa (멘탈 모델 및 인지 증류 스킬)](skills/nuwa-skill) | 1차 저작물, 심층 인터뷰 및 의사결정 기록에서 인물이나 도메인의 멘탈 모델, 행동 패턴, 휴리스틱과 한계 경계를 추출해 실행 가능한 관점 스킬로 제작합니다. | `MIT` | 40,180 | [`PASS_WITH_NOTES`](skills/nuwa-skill/AUDIT.md) (2026-12-11) |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<details>
<summary>추가 등록된 세부 카테고리 (32개 대기 중 — 펼쳐서 보기 및 추천)</summary>

새 항목은 보안 감사를 통과하면 해당 세부 카테고리에 자동 반영됩니다. 적합한 분류가 없으면 `catalog/categories.json`에 새 세부 카테고리를 추가하거나 [Issue로 추천](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)해 주세요.

- 🎙️ **오디오·음성 및 음악** (`audio-speech-music`) — 음성 인식(STT), 음성 합성(TTS), 팟캐스트 편집 및 오디오 처리.
- 📁 **로컬 파일 시스템 작업** (`local-filesystem-ops`) — 샌드박스된 로컬 파일 시스템 읽기, 쓰기, 편집, 디렉터리 탐색 및 경로 제한 파일 관리 도구.
- 🕒 **시간 및 시간대 유틸리티** (`time-timezone-utilities`) — 현재 시각 조회, 날짜/시간 계산 및 IANA 시간대 변환 유틸리티입니다.
- 🎛️ **EDA 및 PCB 설계** (`eda-pcb-design`) — 전자 설계 자동화(EDA), 회로도 작성, PCB 레이아웃, 배선, DRC/ERC 검증 및 하드웨어 CAD 워크플로.
- ⚖️ **법령·판례 리서치** (`legal-research-law`) — 법령 조회, 판례 검색, 규제 준수 리서치 및 법률 인용 검증 워크플로.
- 🚄 **여행 및 교통** (`travel-transportation`) — 철도·항공·대중교통 시간표, 승차권 조회, 환승 경로 탐색 및 여행 검색 워크플로.
- 🧮 **과학 및 공학 계산** (`scientific-engineering-computing`) — 과학 기술 계산, 수치 시뮬레이션, MATLAB/Simulink 자동화 및 공학 연산 도구.
- 🏛️ **정부 및 공공 오픈데이터** (`government-public-data`) — 정부 공공데이터, 입법·사법 정보, 행정 투명성, 통계 및 공공기관 API.
- 🎞️ **멀티모달 미디어 생성** (`multimodal-media-generation`) — 음성 합성, 보이스 클로닝, 이미지 생성 및 영상 제작을 통합한 멀티모달 미디어 생성 도구입니다.
- 🏠 **스마트 홈·IoT·네트워크 장비** (`smart-home-iot`) — 스마트 홈 자동화, IoT 디바이스 허브, 물리 보안 컨트롤러 및 로컬 네트워크 장비 관리.
- 🧱 **CMS 및 웹사이트 빌더** (`cms-website-management`) — WordPress, Elementor, 헤드리스 CMS, 페이지 빌더 및 웹사이트 콘텐츠·플러그인·테마 관리.
- 📏 **3D 모델링 및 CAD** (`3d-modeling-cad`) — 2D/3D CAD 설계, 파라메트릭 모델링, AutoCAD/GstarCAD/ZWCAD 자동화 및 기술 도면 워크플로.
- 🤝 **CRM 및 영업 운영** (`crm-sales-ops`) — 고객 관계 관리(CRM), 영업 파이프라인, 리드, 연락처, 계정, 청구서 발행 및 캠페인 운영 워크플로.
- ❤️ **건강·피트니스·생체 데이터** (`health-fitness-tracking`) — 개인 건강 지표, Apple Health·웨어러블 내보내기, 수면·운동·영양·생체 데이터 분석 도구.
- 🚨 **SecOps 및 위협 인텔리전스** (`secops-threat-intelligence`) — 보안 운영 센터(SIEM/SOAR), 클라우드 보안 태세 관리, 경보 트리아지 및 사이버 위협 인텔리전스 연동입니다.
- 🔗 **워크플로 자동화 및 iPaaS** (`workflow-automation`) — 노코드/로우코드 워크플로 자동화 플랫폼, iPaaS 커넥터, 트리거 및 자동화 작업 파이프라인입니다.
- 🔦 **코드 검색 및 인텔리전스** (`code-search-intelligence`) — 시맨틱 코드 검색, AST 구조 쿼리, 심볼 의존성 그래프 및 개발자·AI 에이전트용 코드베이스 인텔리전스 도구입니다.
- 🗺️ **지도 및 지리공간** (`maps-geospatial`) — 지오코딩, 장소 검색, 경로 안내, 고도, 시간대, 대기질 및 지리공간 위치 서비스.
- 🏭 **산업 자동화 및 PLC** (`industrial-automation-plc`) — 산업 자동화, PLC/SCADA 프로그래밍, HMI 엔지니어링 및 필드버스/OPC UA 제어 도구입니다.
- 🧾 **회계 및 부기** (`accounting-bookkeeping`) — 회계, 부기, 청구서 발행, 비용 추적, 총계정원장 및 재무 보고 연동을 위한 도구.
- 💰 **개인 재무 및 예산 관리** (`personal-finance-budgeting`) — 개인 은행 계좌, 가계부 예산, 지출 추적, 순자산 및 개인 자산 관리 도구입니다.
- 📲 **SMS 및 전화번호 인증** (`sms-phone-verification`) — 가상 전화번호 임대, SMS OTP 인증 코드 수신 및 2단계 인증 유틸리티입니다.
- 🖱️ **데스크톱 및 GUI 자동화** (`desktop-gui-automation`) — 데스크톱 애플리케이션 전반을 대상으로 하는 OS 수준 컴퓨터 제어, 화면 캡처, 접근성 트리 분석, OCR 및 마우스·키보드 GUI 자동화.
- 💻 **IDE 및 코드 편집기 연동** (`ide-code-editor`) — 작업 영역 진단, LSP 심볼, 리팩토링 및 편집기 자동화를 제공하는 IDE 확장 및 코드 편집기 연동.
- ⛓️ **블록체인 & Web3** (`blockchain-web3`) — EVM 및 멀티체인 RPC 조회, 스마트 컨트랙트 ABI 상호작용, 토큰/NFT 전송, 온체인 지갑 작업.
- 🧪 **API 통합 및 테스트** (`api-integration-testing`) — API 컬렉션 관리, OpenAPI/REST/GraphQL 요청 실행, 계약 검증 및 자동화 API 통합 테스트.
- 🔑 **시크릿 및 비밀번호 관리** (`secrets-password-management`) — 비밀번호 관리자, 암호화 볼트, 시크릿 수명 주기 관리, TOTP/자격 증명 조회 및 조직 접근 관리.
- 📖 **라이브러리 문서 및 코드 컨텍스트** (`library-docs-context`) — 코딩 에이전트를 위한 버전별 라이브러리 공식 문서 조회, API 레퍼런스, 업그레이드 가이드 및 소스 컨텍스트 도구.
- 📅 **프로젝트 일정 및 간트 로드맵** (`project-scheduling-roadmaps`) — 간트 차트 타임라인, 주경로법(CPM) 분석, 일정 건전성 감사(DCMA-14), 의존성 캐스케이드 및 프로젝트 로드맵 관리.
- 👁️ **영상 분석 및 멀티모달 인식** (`video-analysis-perception`) — 비디오 프레임 추출, 장면·무음 분석, 자막 파싱 및 AI 에이전트용 멀티모달 영상 이해 도구입니다.
- 🧊 **3D 그래픽·DCC 및 렌더링** (`3d-graphics-rendering`) — Blender 등 DCC 3D 모델링, PBR 머티리얼, UV 언래핑, 애니메이션 및 포토리얼 렌더링 자동화 워크플로.
- 🦾 **공간 3D 복원 및 로보틱스** (`spatial-3d-robotics`) — 영상 기반 3D SLAM·가우시안 스플래팅 공간 복원, 공간 측정, 경로 계획 및 로보틱스 시뮬레이션·학습 데이터 내보내기(LeRobot, Isaac Sim, MuJoCo).

</details>
<!-- CATALOG:SKILLS:END -->

---

<a id="catalog-mcps"></a>
## 2. MCP Servers (세부 분야별)

<!-- CATALOG:MCPS:START -->
**세부 분야 바로가기 (클릭하여 이동):**

[🔎 웹 검색 및 스크래핑 (`21`)](#mcps-web-search-scraping) · [🗄️ 데이터베이스 및 스토리지 (`19`)](#mcps-database-storage) · [📚 지식 베이스 및 협업 (`17`)](#mcps-knowledge-base-notes) · [☁️ DevOps 및 클라우드 인프라 (`15`)](#mcps-devops-cloud-infra) · [📈 금융 리서치 및 시장 분석 (`11`)](#mcps-finance-research-quant) · [🔬 리버스 엔지니어링 및 바이너리 분석 (`10`)](#mcps-reverse-engineering) · [🌐 브라우저 자동화 (`9`)](#mcps-browser-automation) · [🌿 Git 및 프로젝트 관리 (`9`)](#mcps-git-project-management) · [🔁 에이전트 워크플로우 및 오케스트레이션 (`9`)](#mcps-agent-workflow-orchestration) · [🧠 에이전트 메모리 및 지식 그래프 (`9`)](#mcps-agent-memory-context) · [🎨 프론트엔드 및 UI 엔지니어링 (`8`)](#mcps-frontend-ui-design) · [🔌 MCP 서버 개발 (`7`)](#mcps-mcp-server-development) · [📱 모바일 앱 개발 (`7`)](#mcps-mobile-app-development) · [🎮 게임 개발 및 3D 엔진 (`7`)](#mcps-game-development) · [🎬 영상 제작 및 편집 (`6`)](#mcps-video-creation) · [🖼️ 이미지 생성 및 비주얼 에셋 (`6`)](#mcps-image-generation-design) · [📝 문서 작성 및 퍼블리싱 (`5`)](#mcps-document-writing-publishing) · [🖱️ 데스크톱 및 GUI 자동화 (`5`)](#mcps-desktop-gui-automation) · [📊 데이터 분석 및 시각화 (`4`)](#mcps-data-analysis-visualization) · [🛡️ 보안 스캔 및 컴플라이언스 감사 (`4`)](#mcps-security-compliance-audit) · [📑 학술 연구 및 논문 (`4`)](#mcps-academic-research-papers) · [📢 소셜 미디어 및 콘텐츠 배포 (`4`)](#mcps-social-media-marketing) · [📏 3D 모델링 및 CAD (`4`)](#mcps-3d-modeling-cad) · [🏗️ 아키텍처 설계 및 기획 (`3`)](#mcps-architecture-planning) · [⚔️ 모의해킹 및 레드팀 (`3`)](#mcps-penetration-testing) · [📣 디지털 마케팅 및 유료 광고 (`3`)](#mcps-digital-marketing-ads) · [📁 로컬 파일 시스템 작업 (`3`)](#mcps-local-filesystem-ops) · [🚄 여행 및 교통 (`3`)](#mcps-travel-transportation) · [🏠 스마트 홈·IoT·네트워크 장비 (`3`)](#mcps-smart-home-iot) · [🐛 디버깅 및 테스트 검증 (`2`)](#mcps-debugging-testing) · [🎙️ 오디오·음성 및 음악 (`2`)](#mcps-audio-speech-music) · [🎓 교육 및 학습 가이드 (`2`)](#mcps-education-learning-guides) · [📡 모니터링 및 관측성 (`2`)](#mcps-monitoring-observability) · [🧭 SEO·AI 검색 및 앱스토어 최적화 (`2`)](#mcps-seo-search-marketing) · [⚙️ 백엔드 및 API 개발 (`2`)](#mcps-backend-api-development) · [🖥️ OS 및 시스템 유틸리티 (`2`)](#mcps-os-system-utilities) · [🎛️ EDA 및 PCB 설계 (`2`)](#mcps-eda-pcb-design) · [⚖️ 법령·판례 리서치 (`2`)](#mcps-legal-research-law) · [🏛️ 정부 및 공공 오픈데이터 (`2`)](#mcps-government-public-data) · [🎞️ 멀티모달 미디어 생성 (`2`)](#mcps-multimodal-media-generation) · [🛰️ OSINT 및 글로벌 인텔리전스 (`2`)](#mcps-osint-global-intelligence) · [🤝 CRM 및 영업 운영 (`2`)](#mcps-crm-sales-ops) · [🔦 코드 검색 및 인텔리전스 (`2`)](#mcps-code-search-intelligence) · [🧾 회계 및 부기 (`2`)](#mcps-accounting-bookkeeping) · [💻 IDE 및 코드 편집기 연동 (`2`)](#mcps-ide-code-editor) · [🔍 코드 리뷰 및 리팩토링 (`1`)](#mcps-code-review-refactoring) · [🤖 AI/ML 및 모델 운영 (`1`)](#mcps-ai-ml-model-ops) · [🧐 비판적 사고 및 사실 검증 (`1`)](#mcps-critical-thinking-verification) · [💳 결제 및 전자상거래 (`1`)](#mcps-payment-ecommerce) · [📈 마케팅 및 프로덕트 분석 (`1`)](#mcps-marketing-analytics) · [🚀 마케팅 및 그로스 (`1`)](#mcps-marketing-growth) · [✅ 개인 생산성 및 집중 (`1`)](#mcps-personal-productivity) · [⚡ 시스템 프로그래밍 (`1`)](#mcps-systems-programming) · [💡 스타트업 전략 및 사업 검증 (`1`)](#mcps-startup-business-validation) · [🕒 시간 및 시간대 유틸리티 (`1`)](#mcps-time-timezone-utilities) · [🧮 과학 및 공학 계산 (`1`)](#mcps-scientific-engineering-computing) · [🧱 CMS 및 웹사이트 빌더 (`1`)](#mcps-cms-website-management) · [❤️ 건강·피트니스·생체 데이터 (`1`)](#mcps-health-fitness-tracking) · [🚨 SecOps 및 위협 인텔리전스 (`1`)](#mcps-secops-threat-intelligence) · [🗺️ 지도 및 지리공간 (`1`)](#mcps-maps-geospatial) · [🏭 산업 자동화 및 PLC (`1`)](#mcps-industrial-automation-plc) · [💰 개인 재무 및 예산 관리 (`1`)](#mcps-personal-finance-budgeting) · [📲 SMS 및 전화번호 인증 (`1`)](#mcps-sms-phone-verification) · [⛓️ 블록체인 & Web3 (`1`)](#mcps-blockchain-web3) · [🧪 API 통합 및 테스트 (`1`)](#mcps-api-integration-testing) · [📖 라이브러리 문서 및 코드 컨텍스트 (`1`)](#mcps-library-docs-context) · [📐 기술 다이어그램 및 아키텍처 시각화 (`1`)](#mcps-diagramming-technical-visuals) · [📅 프로젝트 일정 및 간트 로드맵 (`1`)](#mcps-project-scheduling-roadmaps) · [👁️ 영상 분석 및 멀티모달 인식 (`1`)](#mcps-video-analysis-perception) · [🧊 3D 그래픽·DCC 및 렌더링 (`1`)](#mcps-3d-graphics-rendering) · [🦾 공간 3D 복원 및 로보틱스 (`1`)](#mcps-spatial-3d-robotics)

<a id="mcps-architecture-planning"></a>
#### 🏗️ 아키텍처 설계 및 기획 (3)

_요구사항 정리, 브레인스토밍, 시스템 설계 및 구현 계획 수립._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Sequential Thinking MCP 서버](mcps/sequentialthinking-mcp) | 단계별 문제 해결, 사고 수정, 분기 및 가설 검증을 지원하는 구조화된 sequentialthinking 도구를 제공하는 공식 MCP 서버입니다. | `MIT` | 92,428 | [`PASS`](mcps/sequentialthinking-mcp/AUDIT.md) (2026-12-02) |
| [AOCI-CODE MCP 서버](mcps/aoci-code-mcp) | 코드베이스와 DB 스키마의 영구적인 Git 버전 관리 인덱스를 유지·제공하는 로컬 우선 Go 기반 MCP 서버. | `NOASSERTION` | 3,170 | [`PASS_WITH_NOTES`](mcps/aoci-code-mcp/AUDIT.md) (2026-12-02) |
| [Spec-Driven Development MCP 서버](mcps/mcp-server-spec-driven-development) | EARS 형식 요구사항, 설계 문서, 코드 생성으로 이어지는 스펙 기반 개발 프롬프트를 제공하는 MCP 서버. | `MIT` | 440 | [`PASS`](mcps/mcp-server-spec-driven-development/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-debugging-testing"></a>
#### 🐛 디버깅 및 테스트 검증 (2)

_근본 원인 분석, 테스트 주도 개발, 불안정 테스트 추적 및 품질 검증._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [WinDbg MCP 서버](mcps/mcp-windbg) | Windows cdb.exe / kd.exe를 제어하여 크래시 덤프 분석, 원격 디버깅, 커널 디버깅을 수행하는 Python 기반 MCP 서버. | `MIT` | 1,685 | [`PASS_WITH_NOTES`](mcps/mcp-windbg/AUDIT.md) (2026-12-02) |
| [MCP Server Tauri](mcps/mcp-server-tauri) | Tauri v2 앱의 UI 자동화, 스크린샷, IPC 모니터링 및 모바일·콘솔 로그 수집을 지원하는 MCP 서버입니다. | `MIT` | 339 | [`PASS`](mcps/mcp-server-tauri/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-code-review-refactoring"></a>
#### 🔍 코드 리뷰 및 리팩토링 (1)

_PR 리뷰, 구조 리팩토링, 성능 최적화 및 유지보수성 개선._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Context+ 시맨틱 코드 MCP 서버](mcps/contextplus-mcp) | Tree-sitter AST, Ollama/OpenAI 임베딩, 영향 범위 추적, 정적 분석, 메모리 그래프를 결합한 대규모 코드베이스용 MCP 서버입니다. | `MIT` | 1,988 | [`PASS_WITH_NOTES`](mcps/contextplus-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-frontend-ui-design"></a>
#### 🎨 프론트엔드 및 UI 엔지니어링 (8)

_웹/모바일 UI 구축, 디자인 시스템, 접근성 및 인터랙티브 프로토타입._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Talk to Figma MCP](mcps/cursor-talk-to-figma-mcp) | AI 에이전트가 Figma 디자인을 프로그래밍 방식으로 읽고 수정할 수 있도록 연결하는 MCP 서버, WebSocket 릴레이 및 Figma 플러그인. | `MIT` | 7,144 | [`PASS_WITH_NOTES`](mcps/cursor-talk-to-figma-mcp/AUDIT.md) (2026-12-02) |
| [Magic MCP (21st.dev)](mcps/magic-mcp) | React/Tailwind UI 컴포넌트 검색, 코드 조회 및 AI UI 생성을 위한 21st.dev 호환 stdio-to-HTTP MCP 프록시 및 플러그인. | `ISC` | 6,714 | [`PASS_WITH_NOTES`](mcps/magic-mcp/AUDIT.md) (2026-12-02) |
| [Design Extract (designlang) MCP](mcps/design-extract-mcp) | Playwright로 웹사이트 디자인 시스템을 추출해 DTCG 토큰, Tailwind, Figma 변수 및 브랜드 드리프트 검증을 제공하는 MCP 서버. | `MIT` | 5,250 | [`PASS_WITH_NOTES`](mcps/design-extract-mcp/AUDIT.md) (2026-12-02) |
| [shadcn/ui v4 MCP 서버](mcps/shadcn-ui-mcp-server) | React, Svelte, Vue, React Native용 shadcn/ui v4 컴포넌트 소스, 데모, 블록 및 메타데이터를 제공하는 MCP 서버. | `MIT` | 3,114 | [`PASS`](mcps/shadcn-ui-mcp-server/AUDIT.md) (2026-12-02) |
| [Figma MCP Server (공식 가이드·원격 MCP)](mcps/mcp-server-guide) | Figma 디자인 컨텍스트, 변수 및 컴포넌트 정보를 AI 에이전트에 직접 연결하는 공식 원격 Streamable HTTP MCP 서버입니다. | `NOASSERTION` | 2,252 | [`PASS_WITH_NOTES`](mcps/mcp-server-guide/AUDIT.md) (2026-12-02) |
| [Figwright MCP](mcps/figwright-mcp) | 로컬 Figma 플러그인과 연동해 디자인을 코드로 변환하고 캔버스를 양방향으로 편집하는 무료 MCP 서버입니다. | `MIT` | 1,615 | [`PASS_WITH_NOTES`](mcps/figwright-mcp/AUDIT.md) (2026-12-02) |
| [Figma MCP Bridge](mcps/figma-mcp-bridge) | 로컬 WebSocket으로 실시간 Figma 및 FigJam 문서 데이터를 스트리밍하여 REST API 요청 제한을 우회하는 플러그인 및 MCP 서버입니다. | `MIT` | 981 | [`PASS_WITH_NOTES`](mcps/figma-mcp-bridge/AUDIT.md) (2026-12-02) |
| [Next.js DevTools MCP](mcps/next-devtools-mcp) | 실행 중인 Next.js 16+ 개발 서버에 연결해 실시간 오류, 라우트, 로그 및 버전별 문서를 조회하는 공식 MCP 서버입니다. | `MIT` | 836 | [`PASS_WITH_NOTES`](mcps/next-devtools-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-browser-automation"></a>
#### 🌐 브라우저 자동화 (9)

_브라우저 제어, DOM 탐색, 폼 자동화 및 E2E 워크플로우._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Chrome DevTools MCP](mcps/chrome-devtools-mcp) | 실시간 Chrome 브라우저 제어, 네트워크/DOM 검사 및 성능 트레이싱을 제공하는 Google 공식 MCP 서버입니다. | `Apache-2.0` | 60,128 | [`PASS_WITH_NOTES`](mcps/chrome-devtools-mcp/AUDIT.md) (2026-12-02) |
| [Playwright MCP (Microsoft 공식)](mcps/playwright-mcp) | 구조화된 접근성 스냅샷 기반으로 브라우저 자동화를 지원하는 Microsoft 공식 Playwright MCP 서버. | `Apache-2.0` | 40,401 | [`PASS_WITH_NOTES`](mcps/playwright-mcp/AUDIT.md) (2026-12-02) |
| [Browser MCP](mcps/mcp) | 페어링된 MV3 확장 프로그램과 Playwright를 통해 사용자의 실제 Chrome 브라우저 탭을 AI 에이전트가 제어할 수 있는 로컬 MCP 서버입니다. | `Apache-2.0` | 7,436 | [`PASS_WITH_NOTES`](mcps/mcp/AUDIT.md) (2026-12-02) |
| [BrowserTools MCP](mcps/browser-tools-mcp) | 로그인된 Chrome 세션의 콘솔 로그, 네트워크 요청, 스크린샷 및 Lighthouse 감사를 스트리밍하는 MCP 서버 및 브라우저 확장 프로그램. | `MIT` | 7,347 | [`PASS_WITH_NOTES`](mcps/browser-tools-mcp/AUDIT.md) (2026-12-02) |
| [Stealth Browser MCP](mcps/stealth-browser-mcp) | nodriver 및 CDP 기반 스텔스 Chrome 브라우저 자동화 MCP 서버. DOM 복제, 네트워크 인터셉트, 동적 훅을 지원합니다. | `MIT` | 3,403 | [`PASS_WITH_NOTES`](mcps/stealth-browser-mcp/AUDIT.md) (2026-12-02) |
| [Ui.Vision RPA MCP 서버](mcps/rpa-mcp) | OCR, 이미지 인식, JS 매크로 및 마우스/키보드 입력으로 브라우저와 데스크톱을 자동화하는 Ui.Vision MCP 브리지입니다. | `AGPL-family` | 2,114 | [`PASS_WITH_NOTES`](mcps/rpa-mcp/AUDIT.md) (2026-12-02) |
| [Browser Use MCP 서버](mcps/browser-use-mcp-server) | browser-use, Playwright 및 OpenAI 모델을 사용해 AI 에이전트가 웹 브라우저를 자동 제어할 수 있는 MCP 서버(SSE/stdio 지원)입니다. | `MIT` | 849 | [`PASS_WITH_NOTES`](mcps/browser-use-mcp-server/AUDIT.md) (2026-12-02) |
| [axuse MCP](mcps/axuse-mcp) | 스크린샷 대신 CDP와 접근성 트리를 사용해 브라우저 및 데스크톱을 제어하는 무의존성 Node.js MCP 서버입니다. | `NOASSERTION` | 815 | [`PASS_WITH_NOTES`](mcps/axuse-mcp/AUDIT.md) (2026-12-02) |
| [Puppeteer MCP 서버](mcps/puppeteer-mcp-server) | Puppeteer를 통해 새 브라우저나 실행 중인 Chrome 탭에 연결해 탐색, 클릭, 입력, 스크린샷 및 JS 실행을 수행하는 MCP 서버입니다. | `MIT` | 492 | [`PASS_WITH_NOTES`](mcps/puppeteer-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-web-search-scraping"></a>
#### 🔎 웹 검색 및 스크래핑 (21)

_웹 검색, 마크다운 추출, 사이트 크롤링 및 구조화 데이터 수집._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Scrapling MCP 서버](mcps/scrapling-mcp) | TLS 핑거프린트 위장, 영구 브라우저 세션, ARIA 스냅샷 상호작용 및 프롬프트 인젝션 정화 마크다운 추출을 제공하는 17개 도구 MCP 서버. | `BSD-3-Clause` | 108,030 | [`PASS_WITH_NOTES`](mcps/scrapling-mcp/AUDIT.md) (2026-12-05) |
| [Fetch MCP 서버](mcps/fetch-mcp) | 웹 URL 콘텐츠를 가져와 Markdown으로 변환하는 공식 MCP 서버입니다. robots.txt 준수, 응답 크기 제한 및 사설 IP 차단 기능을 제공합니다. | `MIT` | 92,428 | [`PASS_WITH_NOTES`](mcps/fetch-mcp/AUDIT.md) (2026-12-02) |
| [Douyin & TikTok Download API MCP](mcps/douyin-tiktok-download-api-mcp) | Douyin, TikTok, Bilibili 데이터 추출, 워터마크 없는 다운로드 및 오프라인 음성 전사를 지원하는 자체 호스팅 MCP 서버입니다. | `Apache-2.0` | 21,690 | [`PASS_WITH_NOTES`](mcps/douyin-tiktok-download-api-mcp/AUDIT.md) (2026-12-02) |
| [Apify MCP 서버](mcps/apify-mcp-server) | 수천 개의 Apify Store 스크래퍼, 크롤러, 웹 검색/수집 도구 및 클라우드 데이터셋을 AI 에이전트에 제공하는 공식 MCP 서버입니다. | `MIT` | 18,857 | [`PASS_WITH_NOTES`](mcps/apify-mcp-server/AUDIT.md) (2026-12-02) |
| [Firecrawl MCP 서버](mcps/firecrawl-mcp) | 웹 검색·마크다운 스크래핑·크롤링·문서 파싱을 제공하는 Firecrawl 공식 MCP 서버. | `MIT` | 7,972 | [`PASS_WITH_NOTES`](mcps/firecrawl-mcp/AUDIT.md) (2026-12-02) |
| [Exa MCP 서버](mcps/exa-mcp-server) | AI 에이전트를 Exa 웹 검색, 웹페이지 추출, 코드 컨텍스트 및 심층 리서치 워크플로우에 연결하는 공식 MCP 서버. | `MIT` | 5,289 | [`PASS_WITH_NOTES`](mcps/exa-mcp-server/AUDIT.md) (2026-12-02) |
| [Deep Research MCP 서버](mcps/deep-research-mcp) | 다중 LLM 웹 검색 및 심층 리서치 보고서 생성을 위한 Streamable HTTP/SSE MCP 엔드포인트를 제공하는 Next.js 앱. | `MIT` | 4,690 | [`PASS_WITH_NOTES`](mcps/deep-research-mcp/AUDIT.md) (2026-12-02) |
| [Tavily MCP 서버](mcps/tavily-mcp) | 실시간 AI 웹 검색, URL 본문 추출, 사이트 크롤링, 사이트맵 생성 및 심층 리서치를 제공하는 Tavily 공식 stdio MCP 서버. | `MIT` | 2,511 | [`PASS_WITH_NOTES`](mcps/tavily-mcp/AUDIT.md) (2026-12-05) |
| [Webclaw MCP](mcps/webclaw-mcp) | Rust 기반의 빠른 로컬 우선 웹 스크래핑, 크롤링, 사이트 매핑 및 LLM용 Markdown 추출 MCP 서버로, 선택적 클라우드 폴백을 지원합니다. | `GPL-family` | 2,465 | [`PASS_WITH_NOTES`](mcps/webclaw-mcp/AUDIT.md) (2026-12-02) |
| [Grounded Docs MCP 서버](mcps/docs-mcp-server) | 웹사이트, GitHub, npm/PyPI 및 로컬 문서를 인덱싱해 SQLite 전문 검색과 벡터 검색으로 제공하는 MCP 서버입니다. | `MIT` | 1,931 | [`PASS_WITH_NOTES`](mcps/docs-mcp-server/AUDIT.md) (2026-12-02) |
| [Brave Search MCP Server](mcps/brave-search-mcp-server) | Brave Search API를 통해 웹·로컬·뉴스·이미지·동영상 검색, LLM 컨텍스트 및 Answers 기능을 제공하는 공식 MCP 서버입니다. | `MIT` | 1,604 | [`PASS`](mcps/brave-search-mcp-server/AUDIT.md) (2026-12-02) |
| [DuckDuckGo MCP Server](mcps/duckduckgo-mcp-server) | 속도 제한과 SSRF 보호 기능을 갖추고 DuckDuckGo 웹 검색 및 페이지 텍스트·Markdown 추출을 제공하는 MCP 서버입니다. | `MIT` | 1,598 | [`PASS`](mcps/duckduckgo-mcp-server/AUDIT.md) (2026-12-02) |
| [SearXNG MCP 서버](mcps/mcp-searxng) | SSRF 보호 기능을 갖추고 SearXNG 기반 웹 검색, 페이지네이션 및 URL/PDF 콘텐츠 추출을 제공하는 개인정보 보호형 MCP 서버입니다. | `MIT` | 1,400 | [`PASS`](mcps/mcp-searxng/AUDIT.md) (2026-12-02) |
| [search2ai MCP](mcps/search2ai-mcp) | 웹 검색, 뉴스, 페이지 크롤링을 폴백 체인으로 통합 제공하는 셀프 호스팅 검색 게이트웨이 MCP 서버입니다. | `MIT` | 1,289 | [`PASS`](mcps/search2ai-mcp/AUDIT.md) (2026-12-02) |
| [Ref Tools MCP](mcps/ref-tools-mcp) | 공개 및 비공개 라이브러리·API 문서를 토큰 효율적으로 검색하고 Markdown으로 읽어오는 MCP 서버. | `MIT` | 1,188 | [`PASS`](mcps/ref-tools-mcp/AUDIT.md) (2026-12-02) |
| [RedNote(샤오홍슈) MCP 서버](mcps/rednote-mcp) | Playwright를 통해 샤오홍슈(RedNote) 게시물 검색, 본문 및 댓글 조회를 지원하는 MCP 서버입니다. | `MIT` | 1,136 | [`PASS_WITH_NOTES`](mcps/rednote-mcp/AUDIT.md) (2026-12-02) |
| [EveryInfra 원격 MCP 및 플러그인](mcps/everyinfra-agent-plugins-mcp) | TikTok, Instagram, Amazon, 샤오홍슈 등 100여 개 플랫폼의 구조화 데이터 스크래핑과 웹 검색, CAPTCHA 해제를 제공하는 원격 MCP 서버입니다. | `Apache-2.0` | 1,116 | [`PASS_WITH_NOTES`](mcps/everyinfra-agent-plugins-mcp/AUDIT.md) (2026-12-02) |
| [x-reader MCP 서버](mcps/x-reader-mcp) | X, YouTube, Bilibili, Telegram, RSS 및 웹페이지를 구조화된 소스로 읽어 증거 상태를 반환하는 범용 MCP 서버입니다. | `MIT` | 996 | [`PASS_WITH_NOTES`](mcps/x-reader-mcp/AUDIT.md) (2026-12-02) |
| [ask-search MCP 서버](mcps/ask-search-mcp) | SearxNG를 래핑하고 선택적으로 Tavily를 지원하는 셀프호스팅 웹·뉴스 검색 MCP 서버 및 CLI로, 기본 사용 시 유료 검색 키가 필요 없습니다. | `MIT` | 539 | [`PASS`](mcps/ask-search-mcp/AUDIT.md) (2026-12-02) |
| [MCP Reddit 서버](mcps/mcp-reddit) | redditwarp를 통해 Reddit 인기 스레드, 게시물 상세 내용 및 댓글 트리를 조회하는 MCP 서버입니다. | `MIT` | 439 | [`PASS`](mcps/mcp-reddit/AUDIT.md) (2026-12-02) |
| [MCP Omnisearch](mcps/mcp-omnisearch) | Tavily, Brave, Kagi, Exa, GitHub, Linkup, Firecrawl 검색 및 추출 API를 격리된 QuickJS 샌드박스에서 제공하는 통합 MCP 서버입니다. | `MIT` | 359 | [`PASS`](mcps/mcp-omnisearch/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-video-creation"></a>
#### 🎬 영상 제작 및 편집 (6)

_AI 영상 생성, 스토리보드 작성, FFmpeg 편집, 자막 및 숏폼 제작 워크플로우._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [FFmpeg Skill MCP 서버](mcps/ffmpeg-skill) | 기계 판독 가능한 계약을 기반으로 41개의 FFmpeg 영상·오디오 편집, 자막, 라우드니스 및 검증 도구를 제공하는 로컬 stdio MCP 서버입니다. | `MIT` | 14,523 | [`PASS_WITH_NOTES`](mcps/ffmpeg-skill/AUDIT.md) (2026-12-06) |
| [Adobe Premiere Pro MCP](mcps/adobe-premiere-pro-mcp) | 로컬 MCP 서버와 CEP 브리지를 통해 Adobe Premiere Pro에서 프로젝트 조회, 타임라인 편집, 오디오 처리 및 내보내기를 283개 도구로 자동화합니다. | `MIT` | 974 | [`PASS_WITH_NOTES`](mcps/adobe-premiere-pro-mcp/AUDIT.md) (2026-12-02) |
| [After Effects MCP Server](mcps/after-effects-mcp) | 로컬 ExtendScript 패널 브리지를 통해 Adobe After Effects의 컴포지션, 레이어, 키프레임 및 이펙트를 제어하는 MCP 서버입니다. | `MIT` | 971 | [`PASS_WITH_NOTES`](mcps/after-effects-mcp/AUDIT.md) (2026-12-02) |
| [Flow MCP (Google Flow 자동화)](mcps/flow-mcp) | Chrome CDP로 Google Flow를 제어해 AI 영상/이미지 생성, 로컬 내레이션 및 FFmpeg 편집을 수행하는 로컬 MCP 서버. | `NOASSERTION` | 912 | [`PASS_WITH_NOTES`](mcps/flow-mcp/AUDIT.md) (2026-12-02) |
| [Manim MCP Server](mcps/manim-mcp-server) | Manim 애니메이션 Python 코드를 실행해 수학·과학 시각화 영상을 생성하는 경량 stdio MCP 서버입니다. | `MIT` | 664 | [`PASS_WITH_NOTES`](mcps/manim-mcp-server/AUDIT.md) (2026-12-02) |
| [YouTube Transcript MCP Server](mcps/mcp-server-youtube-transcript) | YouTube 동영상 자막 추출 및 광고 구간 필터링, 선택적 TwelveLabs 영상 분석을 지원하는 MCP 서버입니다. | `MIT` | 610 | [`PASS`](mcps/mcp-server-youtube-transcript/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-image-generation-design"></a>
#### 🖼️ 이미지 생성 및 비주얼 에셋 (6)

_AI 이미지 생성, 다이어그램/SVG 렌더링 및 비주얼 에셋 처리._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Next AI Draw.io MCP](mcps/next-ai-draw-io-mcp) | 실시간 브라우저 미리보기, 버전 기록 및 클라우드 아이콘을 지원하는 draw.io 다이어그램 생성·편집 MCP 서버입니다. | `Apache-2.0` | 37,294 | [`PASS_WITH_NOTES`](mcps/next-ai-draw-io-mcp/AUDIT.md) (2026-12-02) |
| [MeiGen AI Design MCP](mcps/meigen-ai-design-mcp) | OAuth 또는 API 키로 MeiGen 호스팅 서비스에 연결해 레퍼런스 탐색과 AI 이미지·영상 생성을 지원하는 MCP 브리지입니다. | `MIT` | 1,814 | [`PASS_WITH_NOTES`](mcps/meigen-ai-design-mcp/AUDIT.md) (2026-12-02) |
| [Draw.io MCP 서버](mcps/drawio-mcp-server) | Draw.io(diagrams.net) 순서도, 아키텍처 다이어그램 및 Mermaid 차트를 생성·검사·내보내기하는 내장 에디터 포함 MCP 서버입니다. | `MIT` | 1,505 | [`PASS`](mcps/drawio-mcp-server/AUDIT.md) (2026-12-02) |
| [Aseprite MCP 서버](mcps/aseprite-mcp) | 123개 도구와 시각 피드백으로 Aseprite 픽셀 아트 및 스프라이트 애니메이션을 제어하는 Python MCP 서버입니다. | `MIT` | 1,092 | [`PASS_WITH_NOTES`](mcps/aseprite-mcp/AUDIT.md) (2026-12-02) |
| [Nano Banana MCP Server](mcps/nanobanana-mcp-server) | Google Gemini 기반 AI 이미지 생성 및 편집 MCP 서버로, 스마트 모델 선택, 4K 출력, Google 검색 그라운딩, Files API를 지원합니다. | `MIT` | 408 | [`PASS_WITH_NOTES`](mcps/nanobanana-mcp-server/AUDIT.md) (2026-12-02) |
| [Photoshop Python API MCP 서버](mcps/photoshop-python-api-mcp-server) | Windows COM 인터페이스를 통해 Adobe Photoshop 문서·레이어 조작 및 JSX 스크립트 자동화를 지원하는 Windows 전용 MCP 서버입니다. | `MIT` | 363 | [`PASS_WITH_NOTES`](mcps/photoshop-python-api-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-audio-speech-music"></a>
#### 🎙️ 오디오·음성 및 음악 (2)

_음성 인식(STT), 음성 합성(TTS), 팟캐스트 편집 및 오디오 처리._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Ableton Live MCP 서버](mcps/ableton-mcp) | 자연어로 Ableton Live의 트랙·MIDI 클립 생성, 편곡 및 재생을 제어하는 음악 제작 MCP 서버. | `MIT` | 3,485 | [`PASS_WITH_NOTES`](mcps/ableton-mcp/AUDIT.md) (2026-12-02) |
| [Spotify MCP 서버](mcps/spotify-mcp-server) | Spotify 재생 제어, 음악 검색, 보관함 조회 및 플레이리스트 관리를 지원하는 경량 MCP 서버입니다. | `MIT` | 527 | [`PASS`](mcps/spotify-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-document-writing-publishing"></a>
#### 📝 문서 작성 및 퍼블리싱 (5)

_PDF/DOCX/PPTX/XLSX 처리, 기술 문서 작성, 번역 및 콘텐츠 발행._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Excel MCP 서버](mcps/excel-mcp-server) | Microsoft Excel 없이 수식, 차트, 피벗 테이블이 포함된 통합 문서를 생성·편집하는 Python MCP 서버. | `MIT` | 4,394 | [`PASS`](mcps/excel-mcp-server/AUDIT.md) (2026-12-02) |
| [kordoc MCP](mcps/kordoc-mcp) | HWP·HWPX·PDF·오피스·스캔 이미지를 Markdown으로 변환하고 HWPX 생성·양식 채우기·문서 비교·렌더링을 수행하는 MCP 서버. | `MIT` | 3,203 | [`PASS_WITH_NOTES`](mcps/kordoc-mcp/AUDIT.md) (2026-12-02) |
| [Markdownify MCP 서버](mcps/markdownify-mcp) | PDF, 이미지, 오디오, Office 문서, 웹페이지, YouTube 자막 및 Git 저장소를 Markdown으로 변환하는 MCP 서버. | `MIT` | 3,008 | [`PASS_WITH_NOTES`](mcps/markdownify-mcp/AUDIT.md) (2026-12-02) |
| [anymd MCP 서버](mcps/anymd-mcp) | PDF, Office, EPUB, HTML, 이미지 OCR, 오디오·비디오를 로컬에서 Markdown으로 변환하는 고속 Rust MCP 서버입니다. | `MIT` | 1,084 | [`PASS`](mcps/anymd-mcp/AUDIT.md) (2026-12-02) |
| [Excel MCP 서버](mcps/negokaz-excel-mcp-server) | Microsoft Excel 파일의 값, 수식, 서식, 표를 읽고 쓰며 Windows 실시간 편집·캡처를 지원하는 Go 기반 MCP 서버입니다. | `MIT` | 1,047 | [`PASS`](mcps/negokaz-excel-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-knowledge-base-notes"></a>
#### 📚 지식 베이스 및 협업 (17)

_위키, 노트, 캘린더, 이메일, 메신저 등 팀 협업 도구 연동._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Google Workspace MCP 서버](mcps/google-workspace-mcp) | Gmail, Drive, Calendar, Docs, Sheets, Slides, Chat 등을 OAuth로 제어하는 종합 Google Workspace MCP 서버. | `MIT` | 3,612 | [`PASS_WITH_NOTES`](mcps/google-workspace-mcp/AUDIT.md) (2026-12-02) |
| [Slack MCP 서버](mcps/slack-mcp-server) | stdio/SSE/HTTP, OAuth 및 세션 토큰, 스마트 히스토리 조회, DM, 검색, 안전 제어 메시지 전송을 지원하는 Go 기반 Slack MCP 서버입니다. | `MIT` | 1,909 | [`PASS_WITH_NOTES`](mcps/slack-mcp-server/AUDIT.md) (2026-12-02) |
| [Arkon MCP 서버](mcps/arkon-mcp) | 사내 문서를 RBAC, OAuth 2.1 및 pgvector 시맨틱 검색을 갖춘 권한 범위별 위키로 컴파일해 제공하는 셀프 호스팅 엔터프라이즈 지식 허브 겸 FastMCP 서버입니다. | `NOASSERTION` | 1,533 | [`PASS_WITH_NOTES`](mcps/arkon-mcp/AUDIT.md) (2026-12-02) |
| [Microsoft 365 MCP 서버](mcps/ms-365-mcp-server) | Microsoft Graph API를 통해 Outlook, 캘린더, OneDrive, Teams, SharePoint 등 Microsoft 365 서비스와 연동하는 MCP 서버입니다. | `MIT` | 1,184 | [`PASS`](mcps/ms-365-mcp-server/AUDIT.md) (2026-12-02) |
| [ChatSum MCP 서버](mcps/mcp-server-chatsum) | 로컬 SQLite 채팅 로그 데이터베이스에서 메시지를 조회하고 요약하는 TypeScript MCP 서버입니다. | `NOASSERTION` | 1,028 | [`PASS_WITH_NOTES`](mcps/mcp-server-chatsum/AUDIT.md) (2026-12-02) |
| [Notion MCP 서버](mcps/mcp-notion-server) | 페이지 읽기/편집, 스키마 기반 데이터 소스 조회 및 대화형 MCP Apps를 지원하는 Notion API MCP 서버. | `MIT` | 926 | [`PASS`](mcps/mcp-notion-server/AUDIT.md) (2026-12-02) |
| [LINE Bot MCP 서버](mcps/line-bot-mcp-server) | AI 에이전트와 LINE 공식 계정을 연동하는 공식 LINE Messaging API MCP 서버로, 텍스트/Flex 메시지 전송, 리치 메뉴 관리, 프로필 및 팔로워 조회를 지원합니다. | `Apache-2.0` | 809 | [`PASS_WITH_NOTES`](mcps/line-bot-mcp-server/AUDIT.md) (2026-12-02) |
| [Obsidian MCP Server](mcps/obsidian-mcp-server) | Local REST API 플러그인을 통해 Obsidian 노트 읽기/쓰기, 검색, 프런트매터 및 태그 편집과 폴더별 권한 제어를 제공하는 MCP 서버입니다. | `Apache-2.0` | 722 | [`PASS_WITH_NOTES`](mcps/obsidian-mcp-server/AUDIT.md) (2026-12-02) |
| [WeRead MCP Server](mcps/mcp-server-weread) | 위챗 리드(WeRead) 서재, 독서 진행률, 하이라이트, 메모 및 인기 리뷰를 검색하고 조회하는 MCP 서버입니다. | `MIT` | 588 | [`PASS_WITH_NOTES`](mcps/mcp-server-weread/AUDIT.md) (2026-12-02) |
| [Obsidian Semantic Vault MCP 플러그인](mcps/obsidian-mcp-plugin) | Obsidian 내부에 내장된 Streamable HTTP MCP 서버를 통해 볼트 읽기/쓰기, 검색 및 그래프 탐색을 권한 제어와 함께 제공하는 플러그인입니다. | `MIT` | 472 | [`PASS`](mcps/obsidian-mcp-plugin/AUDIT.md) (2026-12-02) |
| [Outlook / M365 MCP 서버](mcps/outlook-mcp) | Microsoft Graph API를 통해 Outlook 메일, 일정, 폴더, 규칙, OneDrive 및 Power Automate에 접근하는 MCP 서버. | `NOASSERTION` | 461 | [`PASS_WITH_NOTES`](mcps/outlook-mcp/AUDIT.md) (2026-12-02) |
| [Nextcloud MCP 서버](mcps/nextcloud-mcp-server) | Nextcloud 노트, 캘린더, 연락처, 파일, Deck, 메일 등 110개 이상의 도구를 AI에 연동하는 MCP 서버. | `GPL-family` | 427 | [`PASS`](mcps/nextcloud-mcp-server/AUDIT.md) (2026-12-02) |
| [Email (IMAP/SMTP) MCP 서버](mcps/mcp-email-server) | IMAP 및 SMTP를 통해 다중 이메일 계정의 읽기, 검색, 정리, 발송을 지원하는 크로스플랫폼 MCP 서버. | `BSD-3-Clause` | 416 | [`PASS`](mcps/mcp-email-server/AUDIT.md) (2026-12-02) |
| [WhatsApp MCP 서버](mcps/whatsapp-mcp) | 로컬 Go 브리지를 통해 연락처 검색, 채팅 기록 조회, 음성 메시지 전사, 메시지 및 미디어 전송을 지원하는 WhatsApp MCP 서버입니다. | `MIT` | 354 | [`PASS`](mcps/whatsapp-mcp/AUDIT.md) (2026-12-02) |
| [MCP 문서 서버](mcps/mcp-documentation-server) | Orama 벡터 검색, 로컬 임베딩, PDF/MD/TXT 수집, 웹 UI 및 선택적 Gemini AI 검색을 제공하는 로컬 우선 MCP 지식 베이스 서버입니다. | `MIT` | 347 | [`PASS_WITH_NOTES`](mcps/mcp-documentation-server/AUDIT.md) (2026-12-02) |
| [AFFiNE MCP 서버](mcps/affine-mcp-server) | AFFiNE Cloud 및 자체 호스팅 환경의 워크스페이스, 문서, 데이터베이스, 협업 API를 stdio/HTTP로 연결하는 MCP 서버입니다. | `MIT` | 339 | [`PASS`](mcps/affine-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP iCal 서버](mcps/mcp-ical) | PyObjC EventKit을 통해 macOS 캘린더 목록 조회, 일정 검색 및 이벤트 생성·수정을 지원하는 MCP 서버입니다. | `MIT` | 335 | [`PASS_WITH_NOTES`](mcps/mcp-ical/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-data-analysis-visualization"></a>
#### 📊 데이터 분석 및 시각화 (4)

_탐색적 데이터 분석, BI 대시보드, 통계 리포팅 및 차트 시각화._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [AntV 차트 MCP 서버](mcps/mcp-server-chart) | stdio, SSE, Streamable HTTP로 26종 이상의 차트, 다이어그램, 피벗 테이블, 지도를 생성하는 AntV MCP 서버. | `MIT` | 4,423 | [`PASS_WITH_NOTES`](mcps/mcp-server-chart/AUDIT.md) (2026-12-02) |
| [data.gouv.fr MCP 서버](mcps/datagouv-mcp) | 프랑스 국가 오픈데이터 플랫폼 data.gouv.fr의 데이터셋 검색, 표 데이터 조회, OpenAPI 명세 확인을 지원하는 공식 MCP 서버입니다. | `MIT` | 1,644 | [`PASS`](mcps/datagouv-mcp/AUDIT.md) (2026-12-02) |
| [Jupyter MCP Server](mcps/jupyter-mcp-server) | AI 에이전트가 Jupyter Notebook을 실시간으로 제어하고 셀 편집, 코드 실행 및 샌드박스 확장을 수행할 수 있는 MCP 서버. | `BSD-3-Clause` | 1,336 | [`PASS`](mcps/jupyter-mcp-server/AUDIT.md) (2026-12-02) |
| [dbt MCP Server](mcps/dbt-mcp) | dbt Core, Fusion 및 Platform과 연동해 SQL 실행, Semantic Layer 질의, 리니지 탐색을 지원하는 공식 MCP 서버입니다. | `Apache-2.0` | 626 | [`PASS`](mcps/dbt-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-database-storage"></a>
#### 🗄️ 데이터베이스 및 스토리지 (19)

_SQL/NoSQL DB, 벡터 스토어, 오브젝트 스토리지 및 클라우드 드라이브._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [pRESTd 읽기 전용 SQL MCP 서버](mcps/prest-mcp) | PostgreSQL 및 MySQL 8용 즉시 REST 및 읽기 전용 MCP 엔드포인트(/_mcp)를 제공하는 Go 서버로, JWT 인증·테이블 ACL·100행 조회 제한을 지원합니다. | `MIT` | 4,641 | [`PASS_WITH_NOTES`](mcps/prest-mcp/AUDIT.md) (2026-12-10) |
| [DBHub 데이터베이스 MCP 서버](mcps/dbhub-mcp) | PostgreSQL, MySQL, SQLite 등 다중 DB를 지원하는 토큰 효율적인 MCP 서버. 읽기 전용 및 SSH 터널링 지원. | `MIT` | 4,036 | [`PASS_WITH_NOTES`](mcps/dbhub-mcp/AUDIT.md) (2026-12-02) |
| [Supabase 공식 MCP 서버](mcps/supabase-mcp) | Postgres 데이터베이스 쿼리, 마이그레이션 관리, 로그·보안 어드바이저 조회 및 프로젝트 운영을 지원하는 Supabase 공식 MCP 서버. | `Apache-2.0` | 3,032 | [`PASS_WITH_NOTES`](mcps/supabase-mcp/AUDIT.md) (2026-12-03) |
| [MySQL MCP Server (@benborla29/mcp-server-mysql)](mcps/mcp-server-mysql) | 기본 읽기 전용 모드, 스키마별 권한 제어, PII 마스킹 및 원격 HTTP 모드를 지원하는 MySQL MCP 서버입니다. | `MIT` | 2,232 | [`PASS_WITH_NOTES`](mcps/mcp-server-mysql/AUDIT.md) (2026-12-02) |
| [pg-aiguide MCP Server](mcps/pg-aiguide-mcp) | PostgreSQL, TimescaleDB, PostGIS 공식 문서 시맨틱 검색과 엄선된 Postgres 모범 사례 스킬을 제공하는 TigerData MCP 서버입니다. | `Apache-2.0` | 1,890 | [`PASS`](mcps/pg-aiguide-mcp/AUDIT.md) (2026-12-02) |
| [MySQL MCP 서버](mcps/mysql-mcp-server) | STDIO 또는 SSE를 통해 안전한 MySQL 데이터베이스 탐색, 스키마 조회, 데이터 샘플링 및 SQL 실행을 지원하는 MCP 서버입니다. | `MIT` | 1,423 | [`PASS`](mcps/mysql-mcp-server/AUDIT.md) (2026-12-02) |
| [MongoDB MCP 서버](mcps/mongodb-mcp-server) | MongoDB 데이터베이스 및 MongoDB Atlas 클러스터에 연결하여 조회와 관리를 수행하는 공식 MCP 서버입니다. | `Apache-2.0` | 1,168 | [`PASS`](mcps/mongodb-mcp-server/AUDIT.md) (2026-12-02) |
| [Neo4j Cypher MCP 서버](mcps/mcp-neo4j-cypher) | APOC 기반 그래프 스키마 조회와 EXPLAIN 검증 기반 Cypher 읽기/쓰기 쿼리를 지원하는 Neo4j Labs 공식 MCP 서버입니다. | `MIT` | 997 | [`PASS_WITH_NOTES`](mcps/mcp-neo4j-cypher/AUDIT.md) (2026-12-12) |
| [Neon MCP Server](mcps/mcp-server-neon) | 자연어로 Neon 프로젝트, 브랜치, Postgres SQL 실행, 스키마 마이그레이션 및 튜닝을 관리할 수 있는 Neon 공식 Streamable HTTP MCP 서버입니다. | `MIT` | 667 | [`PASS_WITH_NOTES`](mcps/mcp-server-neon/AUDIT.md) (2026-12-02) |
| [Auto Ontology MCP](mcps/auto-ontology-mcp) | SQL 데이터베이스 시맨틱 레이어·SQL 검증 및 Obsidian 내보내기를 지원하는 개인 지식 베이스 MCP 서버입니다. | `Apache-2.0` | 572 | [`PASS`](mcps/auto-ontology-mcp/AUDIT.md) (2026-12-02) |
| [MotherDuck / DuckDB MCP 서버](mcps/mcp-server-motherduck) | SQL 쿼리 실행, 카탈로그 탐색, S3 연결 및 데이터베이스 전환을 지원하는 DuckDB·MotherDuck 공식 로컬 MCP 서버입니다. | `MIT` | 546 | [`PASS`](mcps/mcp-server-motherduck/AUDIT.md) (2026-12-02) |
| [PostgreSQL MCP 서버 (pg-mcp)](mcps/pg-mcp-server) | 다중 DB 연결 ID, 스키마/데이터 리소스, 실행 계획 분석 및 PostGIS/pgvector 컨텍스트를 제공하는 읽기 전용 PostgreSQL SSE MCP 서버입니다. | `MIT` | 542 | [`PASS_WITH_NOTES`](mcps/pg-mcp-server/AUDIT.md) (2026-12-02) |
| [DB MCP 서버](mcps/db-mcp-server) | MySQL, PostgreSQL, SQLite, Oracle, TimescaleDB를 위한 구조화된 SQL, 스키마 및 성능 분석 도구를 제공하는 멀티 DB MCP 서버입니다. | `MIT` | 487 | [`PASS_WITH_NOTES`](mcps/db-mcp-server/AUDIT.md) (2026-12-02) |
| [Airtable MCP 서버](mcps/airtable-mcp-server) | Airtable 베이스, 테이블, 필드, 레코드 및 댓글의 스키마 조회와 읽기/쓰기를 제공하는 MCP 서버. | `MIT` | 455 | [`PASS`](mcps/airtable-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP Local RAG 서버](mcps/mcp-local-rag) | PDF, DOCX, Markdown 및 텍스트 문서를 LanceDB 기반 시맨틱·키워드 하이브리드 검색으로 인덱싱하는 로컬 RAG MCP 서버. | `MIT` | 440 | [`PASS`](mcps/mcp-local-rag/AUDIT.md) (2026-12-02) |
| [MCP Database Server](mcps/mcp-database-server) | SQLite, SQL Server, PostgreSQL, MySQL을 지원하며 쿼리 실행, 스키마 관리, CSV/JSON 내보내기 도구를 제공하는 멀티 DB MCP 서버입니다. | `MIT` | 409 | [`PASS_WITH_NOTES`](mcps/mcp-database-server/AUDIT.md) (2026-12-02) |
| [Microsoft SQL Server MCP Server](mcps/mssql-mcp-server) | 기본 T-SQL AST 기반 읽기 전용 검증, 선택적 쓰기 모드 및 테이블 리소스 탐색을 제공하는 Microsoft SQL Server MCP 서버입니다. | `MIT` | 406 | [`PASS`](mcps/mssql-mcp-server/AUDIT.md) (2026-12-02) |
| [Apache Doris MCP 서버](mcps/doris-mcp-server) | 카탈로그 탐색, 제한된 SQL 쿼리·진단, 클러스터 모니터링 및 거버넌스 도구를 제공하는 공식 읽기 전용 Apache Doris MCP 서버입니다. | `Apache-2.0` | 361 | [`PASS`](mcps/doris-mcp-server/AUDIT.md) (2026-12-02) |
| [Elasticsearch / OpenSearch MCP Server](mcps/elasticsearch-mcp-server) | Elasticsearch(7.x–9.x) 및 OpenSearch의 인덱스·문서 검색과 클러스터 관리를 지원하는 Python MCP 서버. | `Apache-2.0` | 324 | [`PASS`](mcps/elasticsearch-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-devops-cloud-infra"></a>
#### ☁️ DevOps 및 클라우드 인프라 (15)

_컨테이너, Kubernetes, 클라우드/엣지 플랫폼, 모니터링 및 배포 도구._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Cloudflare MCP 서버](mcps/mcp-server-cloudflare) | Docs, Browser Run, Containers, DEX, CASB 및 Blog용 공식 Cloudflare 원격 Streamable HTTP MCP 서버 모음. | `Apache-2.0` | 4,508 | [`PASS_WITH_NOTES`](mcps/mcp-server-cloudflare/AUDIT.md) (2026-12-02) |
| [Kubernetes MCP Server](mcps/kubernetes-mcp-server) | Kubernetes 및 OpenShift 클러스터, Pod, Helm 차트, Tekton 파이프라인, OpenTelemetry 관측성을 관리하는 네이티브 Go MCP 서버입니다. | `Apache-2.0` | 2,298 | [`PASS_WITH_NOTES`](mcps/kubernetes-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP Server Kubernetes](mcps/mcp-server-kubernetes) | kubectl 및 Helm 기반 클러스터 관리, 파드 진단, 포트 포워딩과 읽기 전용·비파괴 모드를 지원하는 TypeScript Kubernetes MCP 서버입니다. | `MIT` | 1,617 | [`PASS_WITH_NOTES`](mcps/mcp-server-kubernetes/AUDIT.md) (2026-12-02) |
| [Terraform MCP 서버](mcps/terraform-mcp-server) | Terraform Registry 조회, IaC 모듈/프로바이더 문서 검색 및 HCP Terraform/Enterprise 워크스페이스 자동화를 지원하는 공식 HashiCorp MCP 서버입니다. | `MPL-2.0` | 1,564 | [`PASS`](mcps/terraform-mcp-server/AUDIT.md) (2026-12-02) |
| [Cloudflare MCP Server](mcps/cloudflare-mcp) | Code Mode를 통해 2,500개 이상의 Cloudflare API 엔드포인트를 검색하고 샌드박스에서 실행하는 공식 Cloudflare MCP 서버입니다. | `Apache-2.0` | 1,223 | [`PASS`](mcps/cloudflare-mcp/AUDIT.md) (2026-12-02) |
| [StackQL MCP 서버](mcps/stackql-mcp) | SQL을 사용하여 40개 이상의 클라우드 및 SaaS 리소스를 조회하고 프로비저닝할 수 있는 공식 StackQL MCP 서버입니다. | `MIT` | 1,145 | [`PASS_WITH_NOTES`](mcps/stackql-mcp/AUDIT.md) (2026-12-02) |
| [SSH MCP 서버](mcps/ssh-mcp-server) | 명령어 화이트리스트, SFTP 파일 전송 및 백그라운드 작업 관리를 지원하는 SSH 원격 제어 MCP 서버입니다. | `ISC` | 1,104 | [`PASS_WITH_NOTES`](mcps/ssh-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP-NixOS](mcps/mcp-nixos) | NixOS 패키지, 옵션, Home Manager, nix-darwin, FlakeHub 및 NixHub 버전 이력을 조회하는 FastMCP 서버입니다. | `MIT` | 893 | [`PASS_WITH_NOTES`](mcps/mcp-nixos/AUDIT.md) (2026-12-02) |
| [Docker MCP 서버](mcps/mcp-server-docker) | Docker SDK를 사용해 컨테이너, 이미지, 네트워크, 볼륨을 관리하는 Python MCP 서버로, 로그·통계 리소스 및 자연어 Compose 프롬프트를 제공합니다. | `GPL-family` | 762 | [`PASS_WITH_NOTES`](mcps/mcp-server-docker/AUDIT.md) (2026-12-02) |
| [ProxmoxMCP-Plus](mcps/proxmoxmcp-plus) | Proxmox VE의 VM, LXC, 스냅샷, 백업, 스토리지 관리 및 정책 기반 컨테이너 명령 실행을 지원하는 MCP 및 OpenAPI 서버입니다. | `MIT` | 682 | [`PASS_WITH_NOTES`](mcps/proxmoxmcp-plus/AUDIT.md) (2026-12-02) |
| [Secure MCP Tunnel Client & Tunnel MCP](mcps/tunnel-client-mcp) | 로컬 또는 사설 네트워크의 MCP 서버를 OpenAI Secure MCP Tunnel에 연결하고 런타임을 관리하기 위한 공식 클라이언트 및 Tunnel MCP 서버입니다. | `Apache-2.0` | 670 | [`PASS_WITH_NOTES`](mcps/tunnel-client-mcp/AUDIT.md) (2026-12-02) |
| [Coolify MCP Server](mcps/coolify-mcp) | AI 어시스턴트로 셀프 호스팅 Coolify PaaS를 배포·진단·관리할 수 있는 46개 도구를 제공하는 MCP 서버입니다. | `MIT` | 632 | [`PASS`](mcps/coolify-mcp/AUDIT.md) (2026-12-02) |
| [Argo CD MCP Server](mcps/mcp-for-argocd) | Argo CD 애플리케이션, 클러스터, 리소스 동기화 및 로그 조회를 지원하는 공식 GitOps MCP 서버입니다. | `Apache-2.0` | 612 | [`PASS`](mcps/mcp-for-argocd/AUDIT.md) (2026-12-02) |
| [MCP Server Gateway](mcps/mcp-server-gateway) | OAuth 인증, Redis 세션 관리, PII 가드 및 Artifactory/GitHub/Drive 백엔드를 제공하는 Docker 기반 MCP 게이트웨이입니다. | `Apache-2.0` | 584 | [`PASS`](mcps/mcp-server-gateway/AUDIT.md) (2026-12-02) |
| [MCP SSH 매니저](mcps/mcp-ssh-manager) | 승인 게이트, 암호화 볼트, 감사 로그를 갖추고 SSH로 명령 실행 및 파일 전송을 수행하는 MCP 서버입니다. | `MIT` | 559 | [`PASS_WITH_NOTES`](mcps/mcp-ssh-manager/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-git-project-management"></a>
#### 🌿 Git 및 프로젝트 관리 (9)

_GitHub/GitLab 워크플로우, 이슈 트래커, 스프린트 및 릴리스 관리._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Git MCP 서버](mcps/git-mcp) | Git 저장소의 상태, diff, 로그, 브랜치, 원격 정보 조회 및 스테이징, 커밋, 체크아웃, 병합을 지원하는 공식 MCP 서버입니다. | `MIT` | 92,428 | [`PASS`](mcps/git-mcp/AUDIT.md) (2026-12-02) |
| [GitHub MCP Server](mcps/github-mcp-server) | 저장소 탐색, 코드 검색, 이슈·PR 자동화, GitHub Actions 워크플로 진단 및 보안 경고 분석을 지원하는 GitHub 공식 MCP 서버입니다. | `MIT` | 34,944 | [`PASS`](mcps/github-mcp-server/AUDIT.md) (2026-12-04) |
| [MCP Atlassian (Jira & Confluence)](mcps/mcp-atlassian) | Atlassian Cloud 및 Server/Data Center를 지원하는 셀프 호스팅 Python MCP 서버로, JQL/CQL 검색, 이슈 상태 변경, Confluence 페이지 관리 등 98개 도구를 제공합니다. | `MIT` | 6,200 | [`PASS_WITH_NOTES`](mcps/mcp-atlassian/AUDIT.md) (2026-12-11) |
| [GitLab MCP Server (@zereight/mcp-gitlab)](mcps/gitlab-mcp) | 프로젝트, MR, 이슈, 파이프라인 및 위키를 위한 291개 도구를 제공하는 GitLab REST/GraphQL MCP 서버입니다. | `MIT` | 2,133 | [`PASS_WITH_NOTES`](mcps/gitlab-mcp/AUDIT.md) (2026-12-02) |
| [Atlassian MCP Server](mcps/atlassian-mcp-server) | OAuth 2.1 또는 API 토큰으로 Jira, Confluence, JSM, Bitbucket, Compass, Loom에 연결하는 공식 원격 MCP 서버. | `Apache-2.0` | 1,204 | [`PASS_WITH_NOTES`](mcps/atlassian-mcp-server/AUDIT.md) (2026-12-02) |
| [Trello MCP 서버](mcps/mcp-server-trello) | 속도 제한, 워크스페이스 범위 지정, 체크리스트 및 사용자 지정 필드를 지원하는 Trello 보드 관리 MCP 서버. | `MIT` | 447 | [`PASS_WITH_NOTES`](mcps/mcp-server-trello/AUDIT.md) (2026-12-02) |
| [Azure DevOps MCP Server](mcps/mcp-server-azure-devops) | 작업 항목, 저장소, PR, 파이프라인, 위키, 테스트 계획 등 77개 도구와 기본 Spotlighting 보안 기능을 제공하는 Azure DevOps MCP 서버입니다. | `MIT` | 406 | [`PASS_WITH_NOTES`](mcps/mcp-server-azure-devops/AUDIT.md) (2026-12-02) |
| [Plane MCP Server](mcps/plane-mcp-server) | Plane의 프로젝트, 작업 항목, 사이클, 모듈 및 릴리스를 관리하는 공식 MCP 서버. | `MIT` | 379 | [`PASS`](mcps/plane-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP Git Ingest](mcps/mcp-git-ingest) | Git 저장소를 클론하여 디렉터리 구조와 주요 파일을 읽어오는 MCP 서버로, 심볼릭 링크 탈출 차단 및 호스트 허용 목록 기능을 지원합니다. | `MIT` | 315 | [`PASS_WITH_NOTES`](mcps/mcp-git-ingest/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-ai-ml-model-ops"></a>
#### 🤖 AI/ML 및 모델 운영 (1)

_모델 허브, 데이터셋 파이프라인, 파인튜닝, 평가 및 추론 API._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Hugging Face MCP Server](mcps/hf-mcp-server) | Hugging Face Hub의 모델, 데이터셋, Spaces, 논문 및 Jobs를 연동하는 공식 MCP 서버. | `MIT` | 326 | [`PASS`](mcps/hf-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-security-compliance-audit"></a>
#### 🛡️ 보안 스캔 및 컴플라이언스 감사 (4)

_정적 보안 분석, 공급망 감사, 시크릿 탐지 및 취약점 점검._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [BLA (Blind LLM Agents) MCP](mcps/bla-mcp) | AI 역공학 에이전트에 대비해 JS, WASM, Python, SQLite, ASAR 및 네이티브 빌드를 감사하고 보호하는 CLI 및 MCP 서버입니다. | `MIT` | 7,460 | [`PASS_WITH_NOTES`](mcps/bla-mcp/AUDIT.md) (2026-12-02) |
| [jshookmcp (JS 리버스 엔지니어링 MCP)](mcps/jshookmcp) | 브라우저 후킹, CDP 디버깅, 난독화 해제 및 WASM 분석 도구를 제공하는 검색 우선형 JavaScript 리버스 엔지니어링 MCP 서버입니다. | `GPL-family` | 2,140 | [`PASS_WITH_NOTES`](mcps/jshookmcp/AUDIT.md) (2026-12-02) |
| [CVE MCP Server](mcps/cve-mcp-server) | NVD, EPSS, CISA KEV, MITRE ATT&CK, Shodan, VirusTotal 등 24개 API로 CVE 분석과 위협 인텔리전스를 제공하는 MCP 서버입니다. | `Apache-2.0` | 1,798 | [`PASS`](mcps/cve-mcp-server/AUDIT.md) (2026-12-02) |
| [SonarQube MCP Server](mcps/sonarqube-mcp-server) | SonarQube Server 및 Cloud와 연동해 AI 에이전트에서 코드 품질 분석, 보안 취약점 점검, 코드 스니펫 검사를 수행하는 공식 MCP 서버입니다. | `PROPRIETARY` | 697 | [`PASS_WITH_NOTES`](mcps/sonarqube-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-finance-research-quant"></a>
#### 📈 금융 리서치 및 시장 분석 (11)

_재무제표 분석, 밸류에이션, 시장 데이터 조회 및 투자 리서치._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [TradingMCP 시장 분석 서버](mcps/tradingmcp) | 시세, 옵션, 스마트머니 분석, 워크포워드 백테스트 및 Marketaux 뉴스 감성 분석 등 13개 도구를 제공하는 Python MCP 서버. | `MIT` | 5,361 | [`PASS_WITH_NOTES`](mcps/tradingmcp/AUDIT.md) (2026-12-02) |
| [Financial Datasets MCP Server](mcps/mcp-server) | Financial Datasets API를 통해 기업 재무제표, 주식 및 암호화폐 시세, SEC 공시, 시장 뉴스를 조회하는 MCP 서버입니다. | `MIT` | 2,332 | [`PASS`](mcps/mcp-server/AUDIT.md) (2026-12-02) |
| [AKTools MCP](mcps/aktools-mcp) | AI 어시스턴트가 AKShare 금융 데이터 인터페이스를 검색·조회하고 시세 및 재무 데이터를 가져오거나 CSV로 저장할 수 있는 MCP 서버입니다. | `MIT` | 1,588 | [`PASS`](mcps/aktools-mcp/AUDIT.md) (2026-12-02) |
| [AI-Trader MCP 서버](mcps/ai-trader-mcp) | Backtrader 기반의 알고리즘 트레이딩 백테스팅 및 다중 시장 데이터 수집용 MCP 서버입니다. | `GPL-family` | 1,146 | [`PASS_WITH_NOTES`](mcps/ai-trader-mcp/AUDIT.md) (2026-12-02) |
| [Alpaca 공식 MCP 서버](mcps/alpaca-mcp-server) | 주식, ETF, 암호화폐, 옵션 거래 및 실시간 시장 데이터를 지원하는 Alpaca 공식 MCP 서버입니다. | `MIT` | 1,140 | [`PASS`](mcps/alpaca-mcp-server/AUDIT.md) (2026-12-02) |
| [FinanceMCP](mcps/financemcp) | Tushare, Binance, Twingly, Qveris를 통합하여 주식, 펀드, 거시경제 지표 및 금융 뉴스를 제공하는 멀티마켓 금융 데이터 MCP 서버입니다. | `MIT` | 876 | [`PASS_WITH_NOTES`](mcps/financemcp/AUDIT.md) (2026-12-02) |
| [MetaTrader 5 MCP 서버](mcps/metatrader-mcp-server) | AI 어시스턴트가 MetaTrader 5에서 시세 조회, 계좌 잔고 확인, 주문 실행 및 포지션 관리를 수행할 수 있는 MCP 서버입니다. | `MIT` | 862 | [`PASS_WITH_NOTES`](mcps/metatrader-mcp-server/AUDIT.md) (2026-12-02) |
| [MaverickMCP](mcps/maverick-mcp) | Yahoo Finance 시세 조회, 기술적 분석, 포트폴리오 추적 및 Python 백테스팅을 지원하는 로컬 주식 분석 MCP 서버입니다. | `MIT` | 737 | [`PASS_WITH_NOTES`](mcps/maverick-mcp/AUDIT.md) (2026-12-02) |
| [SEC EDGAR MCP](mcps/sec-edgar-mcp) | SEC EDGAR 기업 공시, XBRL 재무제표 및 내부자 거래 데이터를 조회하는 MCP 서버. | `GPL-family` | 390 | [`PASS`](mcps/sec-edgar-mcp/AUDIT.md) (2026-12-02) |
| [Kite MCP 서버](mcps/kite-mcp-server) | 인도 증시 시세, 포트폴리오 보유 현황, 증거금 조회 및 주문·GTT 거래 관리를 지원하는 공식 Zerodha Kite Connect MCP 서버입니다. | `MIT` | 338 | [`PASS_WITH_NOTES`](mcps/kite-mcp-server/AUDIT.md) (2026-12-02) |
| [Qanat MCP](mcps/qanat-mcp) | SEC EDGAR 공시 자료를 기반으로 시점 기준(Point-in-Time) 재무 지표를 계산하고 DuckDB/Parquet로 기업을 스크리닝하는 MCP 서버입니다. | `MIT` | 336 | [`PASS_WITH_NOTES`](mcps/qanat-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-agent-workflow-orchestration"></a>
#### 🔁 에이전트 워크플로우 및 오케스트레이션 (9)

_스킬 라우팅 규칙, 멀티 하네스 도구 매핑 및 에이전트 실행 오케스트레이션._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [PAL MCP 서버](mcps/pal-mcp-server) | 코딩 에이전트를 Gemini, OpenAI, Grok, OpenRouter, Ollama 및 외부 AI CLI와 연결하는 멀티 모델 오케스트레이션 MCP 서버입니다. | `Apache-2.0` | 11,869 | [`PASS_WITH_NOTES`](mcps/pal-mcp-server/AUDIT.md) (2026-12-02) |
| [MCPHub](mcps/mcphub) | 시맨틱 스마트 라우팅, 사용자별 암호화 자격 증명, OAuth 2.0, 로깅 및 웹 대시보드를 제공하는 셀프 호스팅 MCP 게이트웨이 및 컨트롤 플레인. | `Apache-2.0` | 2,790 | [`PASS_WITH_NOTES`](mcps/mcphub/AUDIT.md) (2026-12-02) |
| [Gemini MCP Tool](mcps/gemini-mcp-tool) | AI 어시스턴트가 대규모 코드베이스 분석, 파일 검사 및 브레인스토밍을 Google Gemini CLI 또는 Antigravity CLI에 위임할 수 있는 MCP 서버입니다. | `MIT` | 2,316 | [`PASS_WITH_NOTES`](mcps/gemini-mcp-tool/AUDIT.md) (2026-12-02) |
| [n8n MCP 서버](mcps/n8n-mcp-server) | n8n REST API를 통해 워크플로 조회·생성·수정·활성화·실행 관리 및 웹훅 호출을 수행하는 TypeScript stdio MCP 서버입니다. | `MIT` | 1,629 | [`PASS`](mcps/n8n-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP 프록시 서버 (tbxark/mcp-proxy)](mcps/tbxark-mcp-proxy) | 여러 stdio, SSE, Streamable HTTP MCP 서버를 단일 HTTP 엔드포인트로 통합하는 Go 기반 MCP 프록시 서버로, Bearer 인증, OAuth 2.1 토큰 저장, 도구 필터링을 지원합니다. | `MIT` | 749 | [`PASS`](mcps/tbxark-mcp-proxy/AUDIT.md) (2026-12-02) |
| [Codex MCP Server](mcps/codex-mcp-server) | MCP 클라이언트에서 OpenAI Codex CLI의 코드 분석, 리뷰, 웹 검색 기능을 직접 실행할 수 있는 stdio MCP 서버입니다. | `NOASSERTION` | 650 | [`PASS_WITH_NOTES`](mcps/codex-mcp-server/AUDIT.md) (2026-12-02) |
| [Claw Orchestrator MCP Server](mcps/claw-orchestrator-mcp) | Claude Code, Codex, OpenCode 및 ACP 에이전트를 단일 런타임으로 오케스트레이션하고 검증하는 MCP 서버입니다. | `MIT` | 631 | [`PASS_WITH_NOTES`](mcps/claw-orchestrator-mcp/AUDIT.md) (2026-12-02) |
| [MCP Sequential Thinking Tools](mcps/mcp-sequentialthinking-tools) | 세션별 사고 기록, 분기 및 수정 추적, 도구 계획 검증을 제공하는 경량 순차적 사고 MCP 서버입니다. | `MIT` | 587 | [`PASS`](mcps/mcp-sequentialthinking-tools/AUDIT.md) (2026-12-02) |
| [MCP Hub 서버](mcps/mcp-hub) | 여러 stdio 및 원격 MCP 서버를 중앙에서 관리하고 통합 `/mcp` 엔드포인트를 통해 도구, 리소스, 프롬프트를 라우팅하는 MCP 허브입니다. | `MIT` | 528 | [`PASS_WITH_NOTES`](mcps/mcp-hub/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-education-learning-guides"></a>
#### 🎓 교육 및 학습 가이드 (2)

_제품 온보딩, 인터랙티브 튜토리얼 추천, 강의 탐색 및 학습 리소스 안내._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Anki MCP Server](mcps/anki-mcp-server) | AnkiConnect를 통해 Anki 덱, 카드 복습, 노트 편집, 미디어 관리를 지원하는 53개 도구의 MCP 서버입니다. | `MIT` | 587 | [`PASS`](mcps/anki-mcp-server/AUDIT.md) (2026-12-02) |
| [Erick Wendel Contributions MCP Server](mcps/erickwendel-contributions-mcp) | Erick Wendel의 공개 GraphQL API를 조회하여 컨퍼런스 강연, 블로그 글, 영상 및 활동 요약을 제공하는 MCP 서버입니다. | `MIT` | 404 | [`PASS_WITH_NOTES`](mcps/erickwendel-contributions-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-critical-thinking-verification"></a>
#### 🧐 비판적 사고 및 사실 검증 (1)

_사실 확인 질문, 추론 가정 검증, 누락된 맥락 점검 및 AI 응답 비판적 검토._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Vibe Check MCP 서버](mcps/vibe-check-mcp-server) | AI 에이전트의 과잉 설계와 추론 고착을 방지하기 위해 메타인지 피드백과 정렬 점검을 제공하는 MCP 서버입니다. | `MIT` | 507 | [`PASS_WITH_NOTES`](mcps/vibe-check-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-mcp-server-development"></a>
#### 🔌 MCP 서버 개발 (7)

_Model Context Protocol(MCP) 서버 설계, SDK 구현, 스키마 검증 및 평가 하네스 구축을 위한 스킬._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Everything MCP 서버](mcps/everything-mcp) | 도구, 리소스, 프롬프트, 샘플링, 작업 등 모든 MCP 기능을 테스트할 수 있는 공식 레퍼런스 서버(stdio 및 Streamable HTTP 지원). | `MIT` | 92,428 | [`PASS_WITH_NOTES`](mcps/everything-mcp/AUDIT.md) (2026-12-02) |
| [mcp-proxy](mcps/mcp-proxy) | stdio와 SSE 또는 Streamable HTTP MCP 전송 방식 간을 연결하며 Bearer 인증 및 OAuth2를 지원하는 Python 브리지. | `MIT` | 2,850 | [`PASS`](mcps/mcp-proxy/AUDIT.md) (2026-12-02) |
| [Unla MCP Gateway](mcps/unla-mcp) | 코드 수정 없이 YAML 설정만으로 기존 REST API와 MCP 서버를 SSE 및 Streamable HTTP MCP 엔드포인트로 변환하는 경량 Go MCP 게이트웨이입니다. | `MIT` | 2,270 | [`PASS_WITH_NOTES`](mcps/unla-mcp/AUDIT.md) (2026-12-02) |
| [MCP Tools (mcptools)](mcps/mcptools) | MCP 서버 탐색·테스트·스캐폴딩과 함께 stdio 기반 mock·proxy·guard 서버 모드를 제공하는 Go CLI 툴킷입니다. | `MIT` | 1,634 | [`PASS_WITH_NOTES`](mcps/mcptools/AUDIT.md) (2026-12-02) |
| [MCP Server Bash SDK](mcps/mcp-server-bash-sdk) | 무거운 런타임 없이 순수 Bash와 jq만으로 구현된 MCP(2026-07-28 규격) 서버 SDK 및 실행 가능 예제 서버입니다. | `MIT` | 517 | [`PASS_WITH_NOTES`](mcps/mcp-server-bash-sdk/AUDIT.md) (2026-12-02) |
| [Django MCP Server](mcps/django-mcp-server) | Django 모델과 DRF API를 WSGI/ASGI 및 stdio 기반 MCP 도구로 노출하는 확장 모듈. | `MIT` | 392 | [`PASS_WITH_NOTES`](mcps/django-mcp-server/AUDIT.md) (2026-12-02) |
| [Paws-on-MCP](mcps/paws-on-mcp) | MCP 2025-03-26 사양(도구, 리소스, 프롬프트, Roots, Sampling)과 HackerNews/GitHub 연동을 구현한 참조 MCP 서버. | `NOASSERTION` | 327 | [`PASS_WITH_NOTES`](mcps/paws-on-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-mobile-app-development"></a>
#### 📱 모바일 앱 개발 (7)

_iOS, Android, React Native, Expo 등 모바일 앱 개발 및 성능 최적화._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Mobile MCP](mcps/mobile-mcp) | 접근성 트리와 스크린샷을 활용해 iOS 및 Android 시뮬레이터, 에뮬레이터, 실제 기기를 자동화하는 크로스 플랫폼 MCP 서버입니다. | `Apache-2.0` | 11,053 | [`PASS_WITH_NOTES`](mcps/mobile-mcp/AUDIT.md) (2026-12-02) |
| [MobileBuildMCP](mcps/mobilebuildmcp) | iOS 및 macOS Xcode 프로젝트 빌드, 시뮬레이터 관리, 앱 유틸리티 도구를 제공하는 Sentry 공식 MCP 서버 및 CLI. | `MIT` | 6,619 | [`PASS_WITH_NOTES`](mcps/mobilebuildmcp/AUDIT.md) (2026-12-02) |
| [Apple Docs MCP](mcps/apple-docs-mcp) | Apple Developer 문서, Swift/Objective-C API, 프레임워크 및 WWDC 영상을 검색할 수 있는 MCP 서버입니다. | `MIT` | 1,391 | [`PASS`](mcps/apple-docs-mcp/AUDIT.md) (2026-12-02) |
| [Android MCP](mcps/android-mcp) | ADB를 통해 Android 기기나 에뮬레이터의 UI 트리를 검사하고 스크린샷 캡처 및 터치·입력 자동화를 수행하는 MCP 서버입니다. | `MIT` | 941 | [`PASS`](mcps/android-mcp/AUDIT.md) (2026-12-02) |
| [Phone Harness MCP](mcps/phone-harness-mcp) | 클라우드의 실제 iPhone 및 Android 에뮬레이터 화면을 보고 탭, 입력, 앱 실행 등으로 제어하는 MCP 서버입니다. | `MIT` | 854 | [`PASS`](mcps/phone-harness-mcp/AUDIT.md) (2026-12-02) |
| [Android Pilot MCP](mcps/android-mcp-server) | adb를 통해 Android 기기의 UI 요소 참조, 탭, 스와이프, 입력, 스크린샷 및 셸 명령을 수행하는 MCP 서버입니다. | `Apache-2.0` | 817 | [`PASS_WITH_NOTES`](mcps/android-mcp-server/AUDIT.md) (2026-12-02) |
| [Xcode MCP Server](mcps/xcode-mcp-server) | macOS에서 Xcode 프로젝트 관리, 빌드, 테스트, iOS 시뮬레이터 및 SPM/CocoaPods 작업을 지원하는 MCP 서버. | `MIT` | 385 | [`PASS_WITH_NOTES`](mcps/xcode-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-academic-research-papers"></a>
#### 📑 학술 연구 및 논문 (4)

_학술 논문 검색, arXiv·PDF·Markdown 읽기, 인용 메타데이터 조회 및 연구 문헌 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [arXiv MCP Server](mcps/arxiv-mcp-server) | arXiv 논문 검색, 전문 다운로드, 원본 LaTeX 섹션 읽기 및 BibTeX 내보내기를 지원하는 로컬 MCP 서버. | `Apache-2.0` | 3,317 | [`PASS`](mcps/arxiv-mcp-server/AUDIT.md) (2026-12-02) |
| [Zotero MCP](mcps/zotero-mcp) | Streamable HTTP MCP 서버가 내장된 Zotero 7+ 플러그인으로 문헌 검색, PDF 전문 추출, 주석 분석 및 인용 생성을 지원합니다. | `MIT` | 1,302 | [`PASS_WITH_NOTES`](mcps/zotero-mcp/AUDIT.md) (2026-12-02) |
| [Anna's Archive MCP 서버](mcps/annas-mcp) | Anna's Archive에서 도서와 학술 논문을 검색하고 문서를 다운로드하는 Go 기반 MCP 서버 및 CLI 도구입니다. | `NOASSERTION` | 1,153 | [`PASS_WITH_NOTES`](mcps/annas-mcp/AUDIT.md) (2026-12-02) |
| [Google Scholar MCP 서버](mcps/google-scholar-mcp-server) | Google Scholar 논문 검색, 고급 필터 검색 및 저자 프로필 조회를 지원하는 MCP 서버입니다. | `NOASSERTION` | 436 | [`PASS_WITH_NOTES`](mcps/google-scholar-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-monitoring-observability"></a>
#### 📡 모니터링 및 관측성 (2)

_애플리케이션 성능 모니터링, 텔레메트리 계측, 메트릭 조회, 오류 추적 및 분산 트레이싱._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Nightingale (n9e) MCP 서버](mcps/nightingale) | Nightingale(n9e)에 내장된 Streamable HTTP MCP 서버로, 호출자 RBAC 권한 하에 알림 규칙, 이력, 음소거, 메트릭·로그 조회 및 대시보드 관리를 제공합니다. | `Apache-2.0` | 13,546 | [`PASS_WITH_NOTES`](mcps/nightingale/AUDIT.md) (2026-12-06) |
| [Grafana 공식 MCP 서버](mcps/grafana-mcp) | Prometheus·Loki·Tempo·Pyroscope 쿼리, 대시보드 조회·편집, 알림 및 인시던트 관리를 지원하는 Grafana 공식 MCP 서버. | `Apache-2.0` | 3,727 | [`PASS_WITH_NOTES`](mcps/grafana-mcp/AUDIT.md) (2026-12-03) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-payment-ecommerce"></a>
#### 💳 결제 및 전자상거래 (1)

_결제 처리, 청구 및 과금, 체크아웃, 마켓플레이스 정산, KYC 인증 및 전자상거래 수익 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [NorthCinder MCP 쇼핑 에이전트](mcps/northcinder-mcp) | 여러 스토어의 제품 근거를 비교하고 중립적인 순위 산정 및 구매 전 서명된 사용자 승인을 강제하는 로컬 우선 MCP 서버입니다. | `MIT` | 1,149 | [`PASS`](mcps/northcinder-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-seo-search-marketing"></a>
#### 🧭 SEO·AI 검색 및 앱스토어 최적화 (2)

_기술 SEO 감사, 키워드 리서치, 순위 추적, Search Console 분석, AI 검색 가시성(AEO/GEO) 및 앱스토어 최적화._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Google Search Console MCP Server](mcps/mcp-gsc) | Google Search Console을 AI 어시스턴트와 연결하여 검색 실적 분석, URL 검사, 사이트맵 관리를 수행하는 MCP 서버입니다. | `MIT` | 2,320 | [`PASS`](mcps/mcp-gsc/AUDIT.md) (2026-12-02) |
| [SEOMonster MCP 서버](mcps/seo-monster-mcp) | Google Search Console, GA4, PageSpeed, Cloudflare, IndexNow와 연동하여 70개의 SEO 분석 및 진단 도구를 제공하는 로컬 MCP 서버입니다. | `MIT` | 480 | [`PASS`](mcps/seo-monster-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-marketing-analytics"></a>
#### 📈 마케팅 및 프로덕트 분석 (1)

_이벤트 추적 설계, GA4/GTM/PostHog 계측, UTM 거버넌스 및 마케팅 어트리뷰션 모델링._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Google Analytics 공식 MCP 서버](mcps/google-analytics-mcp) | Google Analytics 4 계정 요약, 속성 메타데이터, 표준·실시간·유입경로·전환 보고서 조회 및 선택적 쓰기 관리를 지원하는 공식 MCP 서버입니다. | `Apache-2.0` | 3,950 | [`PASS`](mcps/google-analytics-mcp/AUDIT.md) (2026-12-10) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-marketing-growth"></a>
#### 🚀 마케팅 및 그로스 (1)

_브랜드 포지셔닝, B2B 아웃바운드, 커뮤니티 주도 성장, 경쟁사 분석, 카피라이팅 및 고객 확보 그로스 마케팅 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Reverse Engineer Marketing MCP](mcps/reverse-engineer-marketing-mcp) | 링크 하나로 경쟁사의 유료 광고, 오가닉 소셜, SEO, 퍼널 공개 증거를 수집해 근거 기반 마케팅 플레이북을 작성하는 MCP 서버. | `MIT` | 1,316 | [`PASS_WITH_NOTES`](mcps/reverse-engineer-marketing-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-personal-productivity"></a>
#### ✅ 개인 생산성 및 집중 (1)

_인지 접근성, ADHD 친화적 출력 형식, 집중 보조 및 개인 작업 실행 워크플로입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Todoist MCP 서버](mcps/todoist-mcp-server) | Todoist REST API를 통해 자연어로 할 일을 생성, 조회, 수정, 완료 및 삭제할 수 있는 MCP 서버입니다. | `MIT` | 392 | [`PASS`](mcps/todoist-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-backend-api-development"></a>
#### ⚙️ 백엔드 및 API 개발 (2)

_백엔드 서비스 스캐폴딩, REST/GraphQL API 설계, 라우팅, 유효성 검증 및 서버 측 프레임워크 패턴._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [OpenAPI MCP 서버](mcps/openapi-mcp-server) | openapisearch.com을 통해 OpenAPI 명세를 탐색하고 요약하는 Cloudflare Workers 기반 Streamable HTTP MCP 서버입니다. | `MIT` | 906 | [`PASS_WITH_NOTES`](mcps/openapi-mcp-server/AUDIT.md) (2026-12-02) |
| [Rails MCP Server](mcps/rails-mcp-server) | Ruby on Rails 프로젝트의 라우트, 모델, DB 스키마, 컨트롤러 및 가이드를 분석하는 Ruby gem 기반 MCP 서버입니다. | `MIT` | 574 | [`PASS`](mcps/rails-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-os-system-utilities"></a>
#### 🖥️ OS 및 시스템 유틸리티 (2)

_로컬 OS 진단, 디스크 용량 분석, 캐시 정리 및 데스크톱 유지보수 도구입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [CrossPaste MCP Server](mcps/crosspaste-desktop-mcp) | CrossPaste 데스크톱 클립보드 관리자 내장 로컬 MCP 서버로 HTTP/SSE를 통해 클립보드 기록 검색, 태그 조회, 통계 및 항목 추가를 제공합니다. | `GPL-family` | 2,757 | [`PASS_WITH_NOTES`](mcps/crosspaste-desktop-mcp/AUDIT.md) (2026-12-02) |
| [Linux MCP Server](mcps/linux-mcp-server) | RHEL Lightspeed의 읽기 전용 Linux 시스템 관리, SSH 진단 및 문제 해결용 MCP 서버. | `Apache-2.0` | 330 | [`PASS_WITH_NOTES`](mcps/linux-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-social-media-marketing"></a>
#### 📢 소셜 미디어 및 콘텐츠 배포 (4)

_소셜 미디어 계정 관리, 동영상·게시물 업로드, 예약 발행 및 크리에이터 콘텐츠 배포 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Wenyan(문안) MCP 서버](mcps/wenyan-mcp) | Markdown 문서를 내장 또는 사용자 지정 테마로 서식 지정하여 위챗 공식 계정(微信公众号) 초안에 게시하는 MCP 서버입니다. | `Apache-2.0` | 1,366 | [`PASS`](mcps/wenyan-mcp/AUDIT.md) (2026-12-02) |
| [Reddit MCP Buddy](mcps/reddit-mcp-buddy) | 승인된 Reddit API 자격 증명을 사용해 서브레딧 탐색, 게시물 검색, 사용자 분석 및 선택적 게시 기능을 제공하는 Reddit MCP 서버입니다. | `MIT` | 920 | [`PASS_WITH_NOTES`](mcps/reddit-mcp-buddy/AUDIT.md) (2026-12-02) |
| [YouTube MCP Server](mcps/youtube-mcp-server) | YouTube Data API v3를 통해 동영상 검색, 자막 추출, 채널 및 크리에이터 분석 기능을 제공하는 MCP 서버입니다. | `MIT` | 615 | [`PASS`](mcps/youtube-mcp-server/AUDIT.md) (2026-12-02) |
| [Reddit MCP 서버](mcps/reddit-mcp-server) | RSS 및 Arctic Shift 기반 키리스 조회와 OAuth 인증 검색·스팸 방지 글 작성·봇 표시 기능을 지원하는 Reddit MCP 서버입니다. | `MIT` | 352 | [`PASS_WITH_NOTES`](mcps/reddit-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-systems-programming"></a>
#### ⚡ 시스템 프로그래밍 (1)

_저수준 시스템 프로그래밍, 모던 C/C++ 및 네이티브 코드, 메모리 관리, SIMD, 동시성, 네이티브 빌드 도구를 다룹니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [CPU 성능 엔지니어링 MCP](mcps/cpu-performance-engineering-mcp) | CPU 성능 엔지니어링 1차 문헌, 재현 가능한 C 벤치마크, perf 및 컴파일러 진단 분석을 제공하는 로컬 MCP 서버입니다. | `MIT` | 1,168 | [`PASS`](mcps/cpu-performance-engineering-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-penetration-testing"></a>
#### ⚔️ 모의해킹 및 레드팀 (3)

_인가된 모의해킹, 레드팀 방법론, 공격 보안 도구 가이드 및 적대적 시뮬레이션을 다룹니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [HexStrike AI MCP](mcps/hexstrike-ai-mcp) | 150개 이상의 로컬 침투 테스트, 정찰, 웹, 클라우드 및 CTF 보안 도구에 AI 에이전트를 연결하는 FastMCP 서버입니다. | `MIT` | 14,084 | [`PASS_WITH_NOTES`](mcps/hexstrike-ai-mcp/AUDIT.md) (2026-12-02) |
| [MCP Kali Server](mcps/mcp-kali-server) | 인가된 침투 테스트 및 CTF를 위해 AI 에이전트를 Kali Linux Flask API 서버에 연결하는 FastMCP 브리지입니다. | `MIT` | 889 | [`PASS_WITH_NOTES`](mcps/mcp-kali-server/AUDIT.md) (2026-12-02) |
| [BurpMCP-Ultra](mcps/burpmcp-ultra) | 프록시·스캐너·퍼저·JWT/IDOR·Collaborator 등 149개 도구를 제공하는 Burp Suite Pro용 Kotlin MCP 확장. | `MIT` | 322 | [`PASS_WITH_NOTES`](mcps/burpmcp-ultra/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-digital-marketing-ads"></a>
#### 📣 디지털 마케팅 및 유료 광고 (3)

_Google, Meta 등 퍼포먼스 마케팅 플랫폼을 위한 광고 계정 구조 점검, 광고 문구 변형 생성, 확장 소재 감사 및 A/B 테스트 분석._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Meta Ads MCP 서버](mcps/meta-ads-mcp) | Meta Ads(Facebook 및 Instagram) 캠페인 관리, 크리에이티브 테스트, 타겟팅 및 성과 인사이트 분석을 지원하는 MCP 서버입니다. | `Apache-2.0` | 1,395 | [`PASS_WITH_NOTES`](mcps/meta-ads-mcp/AUDIT.md) (2026-12-02) |
| [Google Ads MCP Server](mcps/mcp-google-ads) | Google Ads API와 연동하여 캠페인 성과, 키워드, 광고 소재 분석 및 GAQL 쿼리 실행을 지원하는 MCP 서버입니다. | `MIT` | 727 | [`PASS_WITH_NOTES`](mcps/mcp-google-ads/AUDIT.md) (2026-12-02) |
| [Facebook Ad Library MCP](mcps/facebook-ads-library-mcp) | API 토큰 없이 Crawl4AI와 헤드리스 Chromium으로 공개 Facebook 광고 라이브러리를 스크래핑해 광고 소재와 랜딩 페이지 정보를 수집하는 MCP 서버입니다. | `MIT` | 311 | [`PASS_WITH_NOTES`](mcps/facebook-ads-library-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-startup-business-validation"></a>
#### 💡 스타트업 전략 및 사업 검증 (1)

_사업 아이디어 검증, 시장 공백 분석, 고객 수요 검증, 포지셔닝, 가격 전략 및 시장 진출(GTM) 계획 수립._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Idea Reality MCP](mcps/idea-reality-mcp) | 구현 전 GitHub, HN, npm, PyPI, Stack Overflow를 스캔해 0~100 현실성 점수와 경쟁 현황을 제공하는 MCP 서버입니다. | `MIT` | 834 | [`PASS_WITH_NOTES`](mcps/idea-reality-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-local-filesystem-ops"></a>
#### 📁 로컬 파일 시스템 작업 (3)

_샌드박스된 로컬 파일 시스템 읽기, 쓰기, 편집, 디렉터리 탐색 및 경로 제한 파일 관리 도구._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Filesystem MCP 서버](mcps/filesystem-mcp) | 허용된 디렉터리 및 읽기 전용 경로로 접근을 제한하여 로컬 파일과 디렉터리를 읽기, 쓰기, 편집, 검색하는 공식 MCP 서버입니다. | `MIT` | 92,428 | [`PASS_WITH_NOTES`](mcps/filesystem-mcp/AUDIT.md) (2026-12-02) |
| [Coding Tools MCP](mcps/coding-tools-mcp) | 단일 워크스페이스로 격리된 파일 검색, 원자적 패치, Git 조회 및 권한 제어 명령 실행을 제공하는 MCP 서버입니다. | `Apache-2.0` | 1,230 | [`PASS_WITH_NOTES`](mcps/coding-tools-mcp/AUDIT.md) (2026-12-02) |
| [MCP Filesystem Server (Go)](mcps/mcp-filesystem-server) | 허용된 디렉터리로 엄격히 제한된 로컬 파일 읽기/쓰기, 검색 및 디렉터리 관리 도구를 제공하는 Go 기반 MCP 서버입니다. | `MIT` | 699 | [`PASS`](mcps/mcp-filesystem-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-agent-memory-context"></a>
#### 🧠 에이전트 메모리 및 지식 그래프 (9)

_지속적인 AI 어시스턴트 메모리, 지식 그래프, 엔티티-관계 저장소 및 세션 간 컨텍스트 유지 도구._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Memory MCP 서버](mcps/memory-mcp) | 엔티티, 관계, 관찰 내용으로 구성된 로컬 JSONL 지식 그래프를 통해 지속적인 어시스턴트 메모리를 제공하는 공식 MCP 서버입니다. | `MIT` | 92,428 | [`PASS_WITH_NOTES`](mcps/memory-mcp/AUDIT.md) (2026-12-02) |
| [Engram MCP Server](mcps/engram-mcp) | SQLite + FTS5 전문 검색을 내장한 단일 Go 바이너리 기반 영구 메모리 MCP 서버로, 세션 요약·토픽 키 관리 및 선택적 Git 동기화를 지원합니다. | `MIT` | 8,512 | [`PASS_WITH_NOTES`](mcps/engram-mcp/AUDIT.md) (2026-12-11) |
| [MCP Sequential Thinking](mcps/mcp-sequential-thinking) | SQLite 저장소를 기반으로 영구 세션, 의사결정, 근거 및 재개 가능한 작업을 기록하는 로컬 MCP 작업 노트 서버입니다. | `MIT` | 961 | [`PASS`](mcps/mcp-sequential-thinking/AUDIT.md) (2026-12-02) |
| [Memory Bank MCP 서버](mcps/memory-bank-mcp) | 경로 탐색 방지 및 구조화된 파일 작업을 지원하는 원격 멀티 프로젝트 메모리 뱅크 MCP 서버. | `MIT` | 926 | [`PASS`](mcps/memory-bank-mcp/AUDIT.md) (2026-12-02) |
| [projectmem MCP](mcps/projectmem-mcp) | 코딩 에이전트를 위해 이슈, 수정 시도, 의사결정을 로컬에 기록하고 실패한 접근의 반복을 사전에 경고하는 MCP 서버입니다. | `MIT` | 886 | [`PASS`](mcps/projectmem-mcp/AUDIT.md) (2026-12-02) |
| [OKF Agent Memory MCP](mcps/okf-agent-memory-mcp) | 서브밀리초 BM25 검색과 Open Knowledge Format(OKF) 영구 메모리를 구현한 Git 네이티브 Go 기반 MCP 서버입니다. | `MIT` | 880 | [`PASS`](mcps/okf-agent-memory-mcp/AUDIT.md) (2026-12-02) |
| [MegaMemory MCP](mcps/megamemory-mcp) | 로컬 SQLite와 시맨틱 임베딩을 활용해 코딩 에이전트에게 영속적인 프로젝트 지식 그래프를 제공하는 MCP 서버입니다. | `MIT` | 853 | [`PASS`](mcps/megamemory-mcp/AUDIT.md) (2026-12-02) |
| [ATLAS MCP 서버](mcps/atlas-mcp-server) | Neo4j 그래프 데이터베이스를 기반으로 프로젝트, 작업, 지식의 3계층 구조로 LLM 에이전트 워크플로우를 관리하는 MCP 서버입니다. | `Apache-2.0` | 481 | [`PASS`](mcps/atlas-mcp-server/AUDIT.md) (2026-12-02) |
| [Graphlit MCP 서버](mcps/graphlit-mcp-server) | Slack, Discord, Notion, Google Drive, 웹, 리포지토리 데이터를 RAG 기반 지식 베이스로 수집·검색하는 공식 Graphlit MCP 서버입니다. | `MIT` | 377 | [`PASS`](mcps/graphlit-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-time-timezone-utilities"></a>
#### 🕒 시간 및 시간대 유틸리티 (1)

_현재 시각 조회, 날짜/시간 계산 및 IANA 시간대 변환 유틸리티입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Time MCP](mcps/time-mcp) | 현재 시각 조회, 경과 시간 계산 및 IANA 시간대 변환을 제공하는 공식 MCP 참조 서버입니다. | `MIT` | 92,428 | [`PASS`](mcps/time-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-reverse-engineering"></a>
#### 🔬 리버스 엔지니어링 및 바이너리 분석 (10)

_네이티브 실행 파일의 디스어셈블리, 디컴파일, 펌웨어 분석, 디버깅 및 리버스 엔지니어링 워크플로입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [IDA Pro MCP](mcps/ida-pro-mcp) | IDA Pro 및 헤드리스 idalib 워커를 AI 에이전트에 연결하여 디스어셈블리, Hex-Rays 디컴파일, 타입 복원, 디버깅을 지원하는 MCP 서버입니다. | `MIT` | 13,664 | [`PASS_WITH_NOTES`](mcps/ida-pro-mcp/AUDIT.md) (2026-12-02) |
| [Ghidra MCP Server](mcps/ghidra-mcp) | 디컴파일, P-code 분석, 디스어셈블리, 디버거 연동 등 200개 이상의 리버스 엔지니어링 도구를 제공하는 Ghidra MCP 서버 및 브리지. | `Apache-2.0` | 6,412 | [`PASS_WITH_NOTES`](mcps/ghidra-mcp/AUDIT.md) (2026-12-02) |
| [JS Reverse MCP 서버](mcps/js-reverse-mcp) | Chrome DevTools 디버깅, 중단점, 네트워크/WebSocket 분석 및 Patchright 안티 디텍션을 제공하는 JS 리버스 엔지니어링 MCP 서버. | `Apache-2.0` | 3,112 | [`PASS_WITH_NOTES`](mcps/js-reverse-mcp/AUDIT.md) (2026-12-02) |
| [x64dbg-MCP Server](mcps/x64dbg-mcp-server) | Streamable HTTP/SSE 및 Bearer 인증을 통해 80개 이상의 디버깅·리버스 엔지니어링 도구를 제공하는 Zig 기반 x64dbg 네이티브 MCP 플러그인. | `MIT` | 2,937 | [`PASS_WITH_NOTES`](mcps/x64dbg-mcp-server/AUDIT.md) (2026-12-02) |
| [Cheat Engine MCP Bridge](mcps/cheatengine-mcp-bridge) | AI 에이전트를 Cheat Engine에 연결해 메모리 분석, 포인터 스캔, 디스어셈블리 및 디버깅을 자동화하는 Windows용 MCP 브리지입니다. | `MIT` | 1,883 | [`PASS_WITH_NOTES`](mcps/cheatengine-mcp-bridge/AUDIT.md) (2026-12-02) |
| [Reverify MCP 서버](mcps/reverify-mcp) | PE/ELF/Mach-O 바이너리의 실제 바이트를 기준으로 구조적 가설을 결정론적으로 검증하고 영구 원장에 기록하는 리버스 엔지니어링 MCP 서버입니다. | `MIT` | 1,358 | [`PASS_WITH_NOTES`](mcps/reverify-mcp/AUDIT.md) (2026-12-02) |
| [ReVa (Ghidra 리버스 엔지니어링 MCP)](mcps/reverse-engineering-assistant-mcp) | AI 기반 바이너리 디컴파일, 상호 참조, 디핑 및 PyGhidra 스크립팅을 지원하는 Ghidra MCP 서버 및 stdio 브리지(ReVa)입니다. | `Apache-2.0` | 990 | [`PASS_WITH_NOTES`](mcps/reverse-engineering-assistant-mcp/AUDIT.md) (2026-12-02) |
| [IDA Pro MCP 서버 (ida-mcp-rs)](mcps/ida-mcp-rs) | Hex-Rays 디컴파일, Apple DSC 지원, 워커 풀 및 IDAPython 스크립팅을 제공하는 Rust 기반 헤드리스 IDA Pro MCP 서버. | `MIT` | 917 | [`PASS`](mcps/ida-mcp-rs/AUDIT.md) (2026-12-02) |
| [JADX MCP 서버](mcps/jadx-mcp-server) | JADX-AI-MCP GUI 플러그인과 연동해 실시간 Android APK 디컴파일, 매니페스트 분석, 리팩토링 및 디버깅을 수행하는 Python MCP 서버입니다. | `Apache-2.0` | 864 | [`PASS_WITH_NOTES`](mcps/jadx-mcp-server/AUDIT.md) (2026-12-02) |
| [GhidrAssistMCP](mcps/ghidrassistmcp) | Ghidra 12+용 네이티브 MCP 서버 확장으로 HTTP/SSE를 통해 103개의 디컴파일 및 바이너리 분석 도구를 제공합니다. | `MIT` | 823 | [`PASS_WITH_NOTES`](mcps/ghidrassistmcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-eda-pcb-design"></a>
#### 🎛️ EDA 및 PCB 설계 (2)

_전자 설계 자동화(EDA), 회로도 작성, PCB 레이아웃, 배선, DRC/ERC 검증 및 하드웨어 CAD 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [KiCAD MCP 서버](mcps/kicad-mcp-server) | KiCad 9/10용 회로도·PCB 설계, 배선, DRC/ERC 검사, JLCPCB 부품 검색 및 제조 파일 내보내기를 지원하는 MCP 서버. | `MIT` | 3,670 | [`PASS_WITH_NOTES`](mcps/kicad-mcp-server/AUDIT.md) (2026-12-02) |
| [EDA Agent MCP 서버](mcps/eda-agent-mcp) | Altium Designer, KiCad, EasyEDA Pro의 라이브 세션을 제어해 회로도·PCB·라이브러리 작업을 수행하는 MCP 서버. | `Apache-2.0` | 427 | [`PASS`](mcps/eda-agent-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-legal-research-law"></a>
#### ⚖️ 법령·판례 리서치 (2)

_법령 조회, 판례 검색, 규제 준수 리서치 및 법률 인용 검증 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [국가법령정보 MCP 서버 (Korean Law MCP)](mcps/korean-law-mcp) | 법제처 42개 Open API로 법령·판례·행정규칙·자치법규·조약을 조회하고 AI 답변의 인용을 원문과 검증하는 MCP 서버. | `MIT` | 2,955 | [`PASS`](mcps/korean-law-mcp/AUDIT.md) (2026-12-02) |
| [Taiwan Legal RAG MCP 서버](mcps/tw-legal-rag-mcp) | 2,285만 건 이상의 대만 판례, 현행 법령, 행정 해석을 검색하고 인용 검증을 제공하는 호스팅 대만 법률 MCP 서버 및 CLI입니다. | `NOASSERTION` | 360 | [`PASS_WITH_NOTES`](mcps/tw-legal-rag-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-travel-transportation"></a>
#### 🚄 여행 및 교통 (3)

_철도·항공·대중교통 시간표, 승차권 조회, 환승 경로 탐색 및 여행 검색 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [12306-mcp](mcps/12306-mcp) | 중국 철도 12306 역 코드, 직통/환승 승차권 및 정차역 시간표를 stdio 또는 HTTP/SSE로 조회하는 MCP 서버. | `MIT` | 2,485 | [`PASS`](mcps/12306-mcp/AUDIT.md) (2026-12-02) |
| [Airbnb 검색 및 숙소 상세 MCP 서버](mcps/mcp-server-airbnb) | robots.txt 준수 하에 Airbnb 숙소 검색 및 상세 정보, 편의시설, 요금을 조회하는 MCP 서버입니다. | `MIT` | 569 | [`PASS`](mcps/mcp-server-airbnb/AUDIT.md) (2026-12-02) |
| [12306 기차표 MCP 서버](mcps/mcp-server-12306) | 중국 철도 12306의 잔여 좌석, 운임, 역 검색, 경유역 및 환승 경로를 조회하는 MCP 서버입니다. | `MIT` | 428 | [`PASS_WITH_NOTES`](mcps/mcp-server-12306/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-game-development"></a>
#### 🎮 게임 개발 및 3D 엔진 (7)

_게임 엔진 연동, 씬 및 에셋 자동화, 셰이더/머티리얼 파이프라인, 인터랙티브 3D 런타임 도구._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [MCP Unity 에디터 서버](mcps/mcp-unity) | AI 코딩 도우미와 Unity 에디터를 연결해 씬, GameObject, 머티리얼, 에셋, 테스트 자동화를 지원하는 MCP 플러그인입니다. | `MIT` | 2,021 | [`PASS_WITH_NOTES`](mcps/mcp-unity/AUDIT.md) (2026-12-02) |
| [Cocos Creator MCP 서버](mcps/cocos-mcp-server) | Cocos Creator 3.8.6+ 에디터 확장 플러그인으로, 씬·노드·컴포넌트·프리팹·에셋·빌드 자동화를 위한 50개의 통합 HTTP MCP 도구를 제공합니다. | `NOASSERTION` | 1,512 | [`PASS_WITH_NOTES`](mcps/cocos-mcp-server/AUDIT.md) (2026-12-02) |
| [Minecraft MCP 서버](mcps/minecraft-mcp-server) | Mineflayer API를 기반으로 AI 어시스턴트가 Minecraft Java Edition 봇의 이동, 건축, 인벤토리, 채팅을 실시간 제어하는 MCP 서버입니다. | `Apache-2.0` | 843 | [`PASS_WITH_NOTES`](mcps/minecraft-mcp-server/AUDIT.md) (2026-12-02) |
| [Godot MCP 서버](mcps/godot-mcp) | 씬 편집, GDScript/C# 검증, 헤드리스 빌드 및 런타임 디버깅을 위한 159개 도구를 제공하는 Godot 4.x MCP 서버입니다. | `MIT` | 549 | [`PASS`](mcps/godot-mcp/AUDIT.md) (2026-12-02) |
| [AnkleBreaker Unity MCP 서버](mcps/unity-mcp-server) | Unity Editor 및 Unity Hub와 연동해 씬 제작, 빌드, 프로파일링, 멀티플레이어 테스트용 340개 이상의 도구를 제공하는 MCP 서버입니다. | `MIT` | 549 | [`PASS`](mcps/unity-mcp-server/AUDIT.md) (2026-12-02) |
| [Godot MCP](mcps/ivanmurzak-godot-mcp) | Godot 4.3+ .NET 에디터용 MCP 애드온 및 CLI로, AI 에이전트가 RQL로 씬과 노드를 조회·편집하고 C# 빌드 및 뷰포트 스크린샷을 수행하도록 지원합니다. | `Apache-2.0` | 395 | [`PASS_WITH_NOTES`](mcps/ivanmurzak-godot-mcp/AUDIT.md) (2026-12-02) |
| [Funplay Unity MCP](mcps/funplay-unity-mcp) | 씬 편집, UI 감사, Play Mode 입력 시뮬레이션, 녹화 및 가드된 C# 실행을 포함한 185개 도구를 제공하는 Unity Editor 내장 HTTP MCP 서버(v0.7.9)입니다. | `MIT` | 339 | [`PASS_WITH_NOTES`](mcps/funplay-unity-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-scientific-engineering-computing"></a>
#### 🧮 과학 및 공학 계산 (1)

_과학 기술 계산, 수치 시뮬레이션, MATLAB/Simulink 자동화 및 공학 연산 도구._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [MATLAB MCP Server](mcps/matlab-mcp-server) | AI 에이전트에서 MATLAB 실행, 코드 평가, 테스트 및 정적 코드 분석을 수행하는 MathWorks 공식 MCP 서버입니다. | `BSD-2-Clause` | 1,901 | [`PASS_WITH_NOTES`](mcps/matlab-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-government-public-data"></a>
#### 🏛️ 정부 및 공공 오픈데이터 (2)

_정부 공공데이터, 입법·사법 정보, 행정 투명성, 통계 및 공공기관 API._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [mcp-brasil](mcps/mcp-brasil) | 경제, 입법, 사법, 선거, 환경, 보건 등 70개 브라질 공공 API(533개 도구)와 로컬 DuckDB 데이터셋을 제공하는 MCP 서버입니다. | `MIT` | 1,881 | [`PASS`](mcps/mcp-brasil/AUDIT.md) (2026-12-02) |
| [Korea Data.go.kr MCP Servers](mcps/data-go-mcp-servers) | 한국 공공데이터포털(data.go.kr)의 사업자 정보, 나라장터 조달, 기업 재무, 대통령 연설문, MSDS 화학물질 API를 제공하는 MCP 서버 모음입니다. | `Apache-2.0` | 402 | [`PASS_WITH_NOTES`](mcps/data-go-mcp-servers/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-multimodal-media-generation"></a>
#### 🎞️ 멀티모달 미디어 생성 (2)

_음성 합성, 보이스 클로닝, 이미지 생성 및 영상 제작을 통합한 멀티모달 미디어 생성 도구입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [ComfyUI MCP 서버](mcps/comfyui-mcp-server) | 로컬 ComfyUI 인스턴스와 연동해 대화형으로 AI 이미지·오디오·비디오를 생성하고 반복 개선하는 MCP 서버. | `Apache-2.0` | 412 | [`PASS_WITH_NOTES`](mcps/comfyui-mcp-server/AUDIT.md) (2026-12-02) |
| [Comfy MCP](mcps/comfy-mcp) | 로컬 및 원격 ComfyUI를 제어해 이미지·비디오·오디오 워크플로를 실행하는 공식 MCP 서버. | `AGPL-family` | 385 | [`PASS_WITH_NOTES`](mcps/comfy-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-smart-home-iot"></a>
#### 🏠 스마트 홈·IoT·네트워크 장비 (3)

_스마트 홈 자동화, IoT 디바이스 허브, 물리 보안 컨트롤러 및 로컬 네트워크 장비 관리._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [UniFi MCP 서버](mcps/unifi-mcp-server) | 역할 기반 안전 제어와 드라이런 기능을 갖춘 UniFi Network, Protect 및 Cloud API용 MCP 서버입니다. | `Apache-2.0` | 401 | [`PASS`](mcps/unifi-mcp-server/AUDIT.md) (2026-12-02) |
| [MikroTik MCP 서버](mcps/mikrotik-mcp) | SSH를 통해 MikroTik RouterOS 장비의 방화벽, VLAN, DNS, DHCP, WireGuard 및 다중 장비 플릿을 관리하는 MCP 서버입니다. | `MIT` | 366 | [`PASS_WITH_NOTES`](mcps/mikrotik-mcp/AUDIT.md) (2026-12-02) |
| [Hass-MCP (Home Assistant MCP)](mcps/hass-mcp) | 기기 상태 조회, 스마트홈 제어, 자동화 문제 해결, 통계 확인 및 Lovelace 대시보드 편집을 지원하는 Home Assistant MCP 서버입니다. | `MIT` | 353 | [`PASS`](mcps/hass-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-osint-global-intelligence"></a>
#### 🛰️ OSINT 및 글로벌 인텔리전스 (2)

_공개 출처 정보(OSINT), 지정학적 리스크 모니터링, 국방·항공·해상 추적, 재난 경보 및 다중 도메인 상황 인식._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [World Intelligence MCP 서버](mcps/world-intel-mcp) | 금융 시장, 지정학, 군용기 동향, 자연재해, 사이버 위협 등 30개 이상 분야의 160개 도구를 제공하는 실시간 OSINT MCP 서버입니다. | `MIT` | 1,094 | [`PASS_WITH_NOTES`](mcps/world-intel-mcp/AUDIT.md) (2026-12-02) |
| [Darknet 위협 인텔리전스 MCP 서버](mcps/darknet-mcp-server) | 유출 데이터, 랜섬웨어 추적, 악성코드 분석, 블록체인 정보 및 Tor .onion 위협 인텔리전스를 통합한 66개 도구 MCP 서버입니다. | `MIT` | 552 | [`PASS_WITH_NOTES`](mcps/darknet-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-cms-website-management"></a>
#### 🧱 CMS 및 웹사이트 빌더 (1)

_WordPress, Elementor, 헤드리스 CMS, 페이지 빌더 및 웹사이트 콘텐츠·플러그인·테마 관리._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [EMCP Tools (Elementor & WordPress MCP)](mcps/elementor-mcp) | Elementor, 페이지 빌더, WooCommerce, 콘텐츠 및 사이트 관리용 249개 이상(Pro 포함 606개)의 MCP 도구를 제공하는 WordPress 플러그인 및 stdio-HTTP 프록시입니다. | `GPL-family` | 774 | [`PASS_WITH_NOTES`](mcps/elementor-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-3d-modeling-cad"></a>
#### 📏 3D 모델링 및 CAD (4)

_2D/3D CAD 설계, 파라메트릭 모델링, AutoCAD/GstarCAD/ZWCAD 자동화 및 기술 도면 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [CAD-MCP 서버](mcps/cad-mcp) | Windows COM 인터페이스로 AutoCAD, GstarCAD, ZWCAD를 자동화하는 FastMCP 서버(v2.0.0)로, 35개의 도면 작성·레이어·블록·조회·스크린샷·명령 전달 도구를 제공합니다. | `MIT` | 753 | [`PASS_WITH_NOTES`](mcps/cad-mcp/AUDIT.md) (2026-12-02) |
| [SolidPilot SolidWorks MCP 서버](mcps/mcp-server-solidworks) | Feature Graph IR을 통해 AI 에이전트와 SolidWorks COM API를 연결하여 CAD 모델링, 어셈블리 및 2D 도면을 자동화하는 MCP 서버입니다. | `GPL-family` | 550 | [`PASS_WITH_NOTES`](mcps/mcp-server-solidworks/AUDIT.md) (2026-12-02) |
| [Autodesk Revit용 MCP 서버](mcps/mcp-servers-for-revit) | WebSocket으로 C# Revit 애드인과 연결되어 Autodesk Revit 프로젝트 요소를 조회, 생성, 수정 및 삭제할 수 있는 MCP 서버입니다. | `MIT` | 480 | [`PASS`](mcps/mcp-servers-for-revit/AUDIT.md) (2026-12-02) |
| [AutoCAD MCP Pro](mcps/autocad-mcp) | 실시간 Windows COM과 헤드리스 ezdxf 듀얼 엔진을 지원하는 AutoCAD DWG/DXF MCP 서버입니다. | `MIT` | 435 | [`PASS_WITH_NOTES`](mcps/autocad-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-crm-sales-ops"></a>
#### 🤝 CRM 및 영업 운영 (2)

_고객 관계 관리(CRM), 영업 파이프라인, 리드, 연락처, 계정, 청구서 발행 및 캠페인 운영 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [NextCRM MCP 서버](mcps/nextcrm-app-mcp) | 셀프 호스팅 가능한 Next.js + PostgreSQL 기반 CRM(v0.49.1)으로, 역할 및 토큰 권한 제어가 적용된 Streamable HTTP MCP 서버(/api/mcp/mcp)를 내장하고 있습니다. | `MIT` | 749 | [`PASS_WITH_NOTES`](mcps/nextcrm-app-mcp/AUDIT.md) (2026-12-02) |
| [Odoo ERP MCP 서버](mcps/mcp-server-odoo) | Odoo ERP와 연동해 레코드 조회·생성·수정·집계 및 비즈니스 워크플로우를 실행하는 MCP 서버. | `MPL-2.0` | 423 | [`PASS`](mcps/mcp-server-odoo/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-health-fitness-tracking"></a>
#### ❤️ 건강·피트니스·생체 데이터 (1)

_개인 건강 지표, Apple Health·웨어러블 내보내기, 수면·운동·영양·생체 데이터 분석 도구._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Apple Health MCP Server](mcps/apple-health-mcp) | 로컬 Apple Health CSV 내보내기를 DuckDB와 SQL로 안전하게 분석하여 수면·운동·심박 데이터를 조회하는 MCP 서버입니다. | `MIT` | 580 | [`PASS`](mcps/apple-health-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-secops-threat-intelligence"></a>
#### 🚨 SecOps 및 위협 인텔리전스 (1)

_보안 운영 센터(SIEM/SOAR), 클라우드 보안 태세 관리, 경보 트리아지 및 사이버 위협 인텔리전스 연동입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Google 보안 MCP 서버 모음](mcps/mcp-security) | Chronicle SecOps, SOAR, Google Threat Intelligence(GTI), Security Command Center용 Google 공식 MCP 서버 모음입니다. | `Apache-2.0` | 551 | [`PASS_WITH_NOTES`](mcps/mcp-security/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-code-search-intelligence"></a>
#### 🔦 코드 검색 및 인텔리전스 (2)

_시맨틱 코드 검색, AST 구조 쿼리, 심볼 의존성 그래프 및 개발자·AI 에이전트용 코드베이스 인텔리전스 도구입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Semble 코드 검색 MCP 서버](mcps/semble) | tree-sitter 및 로컬 CPU Model2Vec 임베딩을 활용해 코드베이스를 빠르게 검색하는 하이브리드 코드 인텔리전스 MCP 서버. | `MIT` | 6,530 | [`PASS_WITH_NOTES`](mcps/semble/AUDIT.md) (2026-12-07) |
| [Ace-Mcp-Node 코드베이스 검색 MCP](mcps/ace-mcp-node) | 증분 인덱싱과 Windows·Unix·WSL 경로 정규화를 지원하며 선택적 웹 관리 UI를 제공하는 시맨틱 코드베이스 검색 MCP 서버입니다. | `NOASSERTION` | 360 | [`PASS_WITH_NOTES`](mcps/ace-mcp-node/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-maps-geospatial"></a>
#### 🗺️ 지도 및 지리공간 (1)

_지오코딩, 장소 검색, 경로 안내, 고도, 시간대, 대기질 및 지리공간 위치 서비스._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Google Maps MCP 서버](mcps/mcp-google-map) | 지오코딩, 장소 검색, 경로 안내, 날씨/대기질 조회, 로컬 SEO 순위 추적 등 18가지 Google Maps 도구를 제공하는 MCP 서버입니다. | `MIT` | 506 | [`PASS`](mcps/mcp-google-map/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-industrial-automation-plc"></a>
#### 🏭 산업 자동화 및 PLC (1)

_산업 자동화, PLC/SCADA 프로그래밍, HMI 엔지니어링 및 필드버스/OPC UA 제어 도구입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [TIA Portal Openness MCP 서버](mcps/tia-portal-openness-mcp) | Siemens TIA Portal V20/V21(STEP 7, WinCC Unified)을 제어하여 PLC/HMI 프로젝트 생성, 컴파일 및 진단을 수행하는 Windows용 MCP 서버입니다. | `MIT` | 465 | [`PASS_WITH_NOTES`](mcps/tia-portal-openness-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-accounting-bookkeeping"></a>
#### 🧾 회계 및 부기 (2)

_회계, 부기, 청구서 발행, 비용 추적, 총계정원장 및 재무 보고 연동을 위한 도구._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [QuickBooks Online MCP 서버](mcps/quickbooks-online-mcp-server) | QuickBooks Online의 29개 엔티티 CRUD, 11개 재무 보고서 및 OAuth 2.0을 지원하는 145개 도구 제공 MCP 서버. | `Apache-2.0` | 463 | [`PASS_WITH_NOTES`](mcps/quickbooks-online-mcp-server/AUDIT.md) (2026-12-02) |
| [Xero MCP 서버](mcps/xero-mcp-server) | OAuth2를 통해 회계 연락처, 계정과목표, 청구서, 결제, 은행 거래 및 급여를 관리하는 공식 Xero MCP 서버입니다. | `MIT` | 398 | [`PASS`](mcps/xero-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-personal-finance-budgeting"></a>
#### 💰 개인 재무 및 예산 관리 (1)

_개인 은행 계좌, 가계부 예산, 지출 추적, 순자산 및 개인 자산 관리 도구입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Monarch Money MCP 서버](mcps/monarch-mcp-server) | 계좌, 거래 내역, 예산, 순자산 관리를 지원하는 Monarch Money 개인 재무 MCP 서버입니다. | `MIT` | 438 | [`PASS_WITH_NOTES`](mcps/monarch-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-sms-phone-verification"></a>
#### 📲 SMS 및 전화번호 인증 (1)

_가상 전화번호 임대, SMS OTP 인증 코드 수신 및 2단계 인증 유틸리티입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [SV Number MCP 서버](mcps/sv-number-mcp-server) | 200개 이상의 국가에서 가상 SMS 인증 번호를 발급받아 인증 코드를 수신하고 로컬 TOTP를 계산하는 MCP 서버입니다. | `MIT` | 428 | [`PASS_WITH_NOTES`](mcps/sv-number-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-desktop-gui-automation"></a>
#### 🖱️ 데스크톱 및 GUI 자동화 (5)

_데스크톱 애플리케이션 전반을 대상으로 하는 OS 수준 컴퓨터 제어, 화면 캡처, 접근성 트리 분석, OCR 및 마우스·키보드 GUI 자동화._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Computer Use MCP 서버](mcps/computer-use-mcp) | 스크린샷, 마우스 및 키보드 자동화를 통해 AI가 로컬 컴퓨터를 직접 제어하도록 지원하는 MCP 서버. | `MIT` | 411 | [`PASS_WITH_NOTES`](mcps/computer-use-mcp/AUDIT.md) (2026-12-02) |
| [Clawd Cursor MCP 서버](mcps/clawdcursor-mcp) | 접근성 트리, OCR, 브라우저, 스크린샷을 활용해 Windows/macOS/Linux 데스크톱을 제어하는 MCP 서버. | `MIT` | 409 | [`PASS_WITH_NOTES`](mcps/clawdcursor-mcp/AUDIT.md) (2026-12-02) |
| [macOS Use MCP 서버](mcps/mcp-server-macos-use) | Apple 손쉬운 사용(Accessibility) API를 통해 macOS 앱 실행, 클릭, 텍스트 입력, 스크롤 및 UI 트리 탐색을 수행하는 Swift MCP 서버입니다. | `NOASSERTION` | 361 | [`PASS_WITH_NOTES`](mcps/mcp-server-macos-use/AUDIT.md) (2026-12-02) |
| [Apple Shortcuts MCP 서버](mcps/mcp-server-apple-shortcuts) | 로컬 shortcuts CLI를 통해 이름과 선택적 입력 매개변수로 Apple Shortcuts 자동화를 조회하고 실행할 수 있는 macOS용 MCP 서버입니다. | `Apache-2.0` | 358 | [`PASS_WITH_NOTES`](mcps/mcp-server-apple-shortcuts/AUDIT.md) (2026-12-02) |
| [Nuphus MCP](mcps/nuphus-mcp) | 화면·창·마우스/키보드 제어(UIA/AX 및 로컬 OCR 지원)와 Chrome CDP 자동화(45개 도구)를 제공하는 Rust 기반 stdio 데스크톱 자동화 MCP 서버입니다. | `MIT` | 338 | [`PASS_WITH_NOTES`](mcps/nuphus-mcp/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-ide-code-editor"></a>
#### 💻 IDE 및 코드 편집기 연동 (2)

_작업 영역 진단, LSP 심볼, 리팩토링 및 편집기 자동화를 제공하는 IDE 확장 및 코드 편집기 연동._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [VS Code MCP 서버](mcps/vscode-mcp-server) | Streamable HTTP MCP를 통해 작업 영역 파일 조작, 코드 편집, 진단, 심볼 검색 및 통합 터미널 명령 실행을 제공하는 VS Code 확장입니다. | `MIT` | 396 | [`PASS_WITH_NOTES`](mcps/vscode-mcp-server/AUDIT.md) (2026-12-02) |
| [Neovim MCP Server](mcps/mcp-neovim-server) | 소켓을 통해 Neovim 세션에 연결하여 버퍼 편집, 검색·치환, Vim 명령 실행을 지원하는 MCP 서버. | `MIT` | 324 | [`PASS_WITH_NOTES`](mcps/mcp-neovim-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-blockchain-web3"></a>
#### ⛓️ 블록체인 & Web3 (1)

_EVM 및 멀티체인 RPC 조회, 스마트 컨트랙트 ABI 상호작용, 토큰/NFT 전송, 온체인 지갑 작업._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [EVM MCP Server](mcps/evm-mcp-server) | 60개 이상의 EVM 네트워크에서 잔액 조회, ENS 해석, ABI 조회, 컨트랙트 실행 및 서명을 지원하는 MCP 서버. | `MIT` | 381 | [`PASS_WITH_NOTES`](mcps/evm-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-api-integration-testing"></a>
#### 🧪 API 통합 및 테스트 (1)

_API 컬렉션 관리, OpenAPI/REST/GraphQL 요청 실행, 계약 검증 및 자동화 API 통합 테스트._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Postman MCP 서버](mcps/postman-mcp-server) | AI 에이전트를 Postman 워크스페이스, 컬렉션, 환경, OpenAPI 사양 및 API 테스트 실행에 연결하는 공식 MCP 서버입니다. | `Apache-2.0` | 336 | [`PASS_WITH_NOTES`](mcps/postman-mcp-server/AUDIT.md) (2026-12-02) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-library-docs-context"></a>
#### 📖 라이브러리 문서 및 코드 컨텍스트 (1)

_코딩 에이전트를 위한 버전별 라이브러리 공식 문서 조회, API 레퍼런스, 업그레이드 가이드 및 소스 컨텍스트 도구._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Context7 MCP](mcps/context7-mcp) | 코딩 에이전트에 최신 버전별 라이브러리 공식 문서, 코드 예제 및 선택적 소스 검색 컨텍스트를 제공하는 Upstash 공식 MCP 서버입니다. | `MIT` | 65,847 | [`PASS`](mcps/context7-mcp/AUDIT.md) (2026-12-04) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-diagramming-technical-visuals"></a>
#### 📐 기술 다이어그램 및 아키텍처 시각화 (1)

_아키텍처 다이어그램, draw.io 및 SVG 기술 도식, UML, ERD, 순서도, 시퀀스 다이어그램 및 인프라 시각화._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [MCP Mermaid 다이어그램 서버](mcps/mcp-mermaid) | mermaid-isomorphic과 Playwright로 Mermaid 다이어그램을 로컬 검증·렌더링하는 MCP 서버로, Base64 PNG, SVG, 손그림 스타일, 파일 저장 및 선택적 mermaid.ink 링크 출력을 지원합니다. | `MIT` | 655 | [`PASS_WITH_NOTES`](mcps/mcp-mermaid/AUDIT.md) (2026-12-09) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-project-scheduling-roadmaps"></a>
#### 📅 프로젝트 일정 및 간트 로드맵 (1)

_간트 차트 타임라인, 주경로법(CPM) 분석, 일정 건전성 감사(DCMA-14), 의존성 캐스케이드 및 프로젝트 로드맵 관리._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Jantt 간트 일정 관리 MCP](mcps/jantt-mcp) | Jantt 공식 결정론적 간트 일정 MCP 서버로, 주경로(CPM) 계산, 의존성 캐스케이드, DCMA-14 일정 건전성 감사, 계획 비교 및 CSV 내보내기를 지원합니다. | `MIT` | 6,236 | [`PASS`](mcps/jantt-mcp/AUDIT.md) (2026-12-08) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-video-analysis-perception"></a>
#### 👁️ 영상 분석 및 멀티모달 인식 (1)

_비디오 프레임 추출, 장면·무음 분석, 자막 파싱 및 AI 에이전트용 멀티모달 영상 이해 도구입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Claude Video Vision 영상 이해](mcps/claude-video-vision) | ffmpeg 프레임 추출, 장면·무음 분석 및 Whisper/Gemini 음성 전사를 통해 AI 에이전트가 로컬 동영상과 YouTube URL을 이해하도록 돕는 MCP 서버입니다. | `MIT` | 1,568 | [`PASS_WITH_NOTES`](mcps/claude-video-vision/AUDIT.md) (2026-12-08) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-3d-graphics-rendering"></a>
#### 🧊 3D 그래픽·DCC 및 렌더링 (1)

_Blender 등 DCC 3D 모델링, PBR 머티리얼, UV 언래핑, 애니메이션 및 포토리얼 렌더링 자동화 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Rust Blender 3D 모델링·렌더링 MCP](mcps/rust-blender-mcp) | Rust 네이티브 브리지 기반 고속 Blender 4.2+ MCP 서버로, 21개 타입화 3D 모델링·셰이딩·UV·렌더링 도구와 트랜잭션 롤백 및 보호된 Python 실행 정책을 제공합니다. | `Apache-2.0` | 1,018 | [`PASS_WITH_NOTES`](mcps/rust-blender-mcp/AUDIT.md) (2026-12-09) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-spatial-3d-robotics"></a>
#### 🦾 공간 3D 복원 및 로보틱스 (1)

_영상 기반 3D SLAM·가우시안 스플래팅 공간 복원, 공간 측정, 경로 계획 및 로보틱스 시뮬레이션·학습 데이터 내보내기(LeRobot, Isaac Sim, MuJoCo)._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 |
| --- | --- | --- | ---: | --- |
| [Open Reality 3D 공간 복원·로보틱스 MCP 서버](mcps/openreality-mcp) | 스마트폰 영상을 AI가 질의할 수 있는 3D 장면으로 복원하여 공간 측정, 경로 계획, 장면 에이전트 및 LeRobot/Isaac/MuJoCo 로보틱스 데이터 내보내기를 제공합니다. | `BSD-2-Clause` | 702 | [`PASS_WITH_NOTES`](mcps/openreality-mcp/AUDIT.md) (2026-12-12) |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<details>
<summary>추가 등록된 세부 카테고리 (13개 대기 중 — 펼쳐서 보기 및 추천)</summary>

새 항목은 보안 감사를 통과하면 해당 세부 카테고리에 자동 반영됩니다. 적합한 분류가 없으면 `catalog/categories.json`에 새 세부 카테고리를 추가하거나 [Issue로 추천](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)해 주세요.

- 🧩 **에이전트 스킬 작성 및 테스트** (`agent-skill-authoring`) — AI 에이전트 스킬 작성, 구조 설계, 검색 최적화 및 동작 테스트 방법론.
- ✨ **프롬프트 엔지니어링 및 평가** (`prompt-engineering-evals`) — AI 에이전트 및 스킬의 작성, 벤치마킹 평가, 프롬프트·트리거 최적화를 위한 도구 모음입니다.
- 🎯 **제품 관리 및 전략** (`product-management`) — 제품 전략, PRD 작성, OKR 수립, JTBD 탐색, 백로그 명세 및 제품 실행 관리.
- ⌨️ **CLI 및 터미널 도구 개발** (`cli-terminal-tooling`) — CLI 프레임워크, 터미널 UI, 인자 파싱, 셸 자동 완성 및 명령줄 애플리케이션 개발.
- 🏷️ **제품 포지셔닝·브랜딩·출시** (`product-marketing-launch`) — 사용자 리뷰 조사, 제품 포지셔닝, 네이밍 및 리브랜딩, 가격 전략, 랜딩 페이지, 앱 스토어 출시 워크플로우.
- 🎒 **진학·커리어 자문** (`career-education-advising`) — 대학 진학, 전공 선택, 대학원 및 실용적 커리어 의사결정 자문.
- ✍️ **창작 및 소설 집필** (`creative-writing-fiction`) — 웹소설 및 창작 픽션 집필, 문체 다듬기, 플롯·인물 추적, 서사 구조 분석을 위한 카테고리입니다.
- 🧭 **프로덕트 관리 및 디스커버리** (`product-management-discovery`) — 프로덕트 디스커버리, Lean UX, 가설 검증, 리스크 평가, 경쟁 배틀카드 및 검증 실험 워크플로.
- 💼 **비즈니스 전략 및 운영** (`business-strategy-ops`) — 사업 계획 수립, 초기 운영 프로세스, SOP, 공급업체 소싱, 가격 전략 및 단위 경제성 종합 분석.
- 🔗 **워크플로 자동화 및 iPaaS** (`workflow-automation`) — 노코드/로우코드 워크플로 자동화 플랫폼, iPaaS 커넥터, 트리거 및 자동화 작업 파이프라인입니다.
- 🔑 **시크릿 및 비밀번호 관리** (`secrets-password-management`) — 비밀번호 관리자, 암호화 볼트, 시크릿 수명 주기 관리, TOTP/자격 증명 조회 및 조직 접근 관리.
- 📖 **도서 및 장문 문서 번역** (`book-document-translation`) — PDF/EPUB/DOCX/Markdown 도서와 장문 문서의 청크 분할 병렬 번역, 용어집 일관성 유지 및 이중언어 전자책 퍼블리싱 워크플로.
- 🪞 **멘탈 모델 및 인지 증류** (`mental-models-perspectives`) — 1차 자료에서 멘탈 모델, 의사결정 휴리스틱, 행동 패턴 및 검증 가능한 사고 관점을 추출하는 스킬 모음입니다.

</details>
<!-- CATALOG:MCPS:END -->

---

<a id="taxonomy"></a>
## 2단계 세부 분류 및 4개 언어 자동 동기화

- 모든 세부 분류는 [`catalog/categories.json`](catalog/categories.json)에서 4개 언어로 관리하며 `other`·`misc` 같은 모호한 분류는 차단됩니다.
- `python -X utf8 scripts/validate_repo.py --sync-index` 실행 시 실시간 카운트 배지, [`catalog/index.json`](catalog/index.json), 4개 언어 README가 일괄 동기화됩니다.

---

<a id="how-to-use"></a>
## 사용 방법

- **Agent Skill**: `skills/<slug>/` 폴더를 `~/.agents/skills/<slug>/` 또는 `.claude/skills/<slug>/`에 복사해 사용하며, 사용 전 `AUDIT.md`를 확인하세요.
- **MCP Server**: `mcps/<slug>/README.md`와 버전 고정 설정 `mcps/<slug>/mcp.json`을 MCP 클라이언트(Antigravity, Claude Desktop, Cursor, VS Code 등)에 복사해 환경 변수를 입력합니다.

---

<a id="contribute"></a>
## 커뮤니티 참여 및 거버넌스

- **추천**: [Recommendation Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)
- **보안 제보**: [Security Report Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=security-report.yml) ([SECURITY.md](SECURITY.md) 참고)
- **Pull Request**: [CONTRIBUTING.md](CONTRIBUTING.md) 참고 (자동 보안 감사 후 `@K-3-LT` / `@aikevan` 승인 병합).
