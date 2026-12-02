# IteraCompute Agent Skills & MCP 허브

🌐 [English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어**

[IteraCompute](https://github.com/IteraCompute)가 매일 선별하고 보안 감사를 수행하는 고평점 **AI Agent Skills** 및 **Model Context Protocol (MCP) 서버** 공개 디렉터리입니다. 누구나 자유롭게 클론, 다운로드, Issue 추천 및 PR 제출을 할 수 있습니다.

<!-- CATALOG:STATS:START -->
**실시간 수록 현황**: 보안 감사 완료 Skills `2`개 · MCP Servers `2`개 · 활성 세부 카테고리 `4`개 (전체 등록 `18`개 · 자동 확장 지원)
<!-- CATALOG:STATS:END -->

> **보안 최우선 원칙**: 모든 Skill과 MCP 서버는 **고정된 업스트림 커밋/버전** 기준으로 정적 보안 스캔(`scripts/security_preflight.py`)과 AI 코드 라인별 감사를 모두 통과하고, 메인테이너의 검토를 거친 뒤에만 `main`에 병합됩니다.

**빠른 이동**: [Agent Skills](#catalog-skills) · [MCP Servers](#catalog-mcps) · [세부 분류 및 자동 동기화](#taxonomy) · [사용 방법](#how-to-use) · [기여하기](#contribute)

---

<a id="catalog-skills"></a>
## 1. Agent Skills (세부 분야별)

허용적 오픈소스 라이선스(`MIT`, `Apache-2.0`, `BSD`, `ISC` 등)의 우수 Skill을 파일 단위로 감사한 뒤 `skills/<slug>/`에 직접 수록합니다(업스트림 `LICENSE`, 파일별 SHA-256 해시, `AUDIT.md` 포함).

<!-- CATALOG:SKILLS:START -->
**세부 분야 바로가기 (클릭하여 이동):**

- [🏗️ 아키텍처 설계 및 기획 (`1`)](#skills-architecture-planning) — 요구사항 정리, 브레인스토밍, 시스템 설계 및 구현 계획 수립.
- [🐛 디버깅 및 테스트 검증 (`1`)](#skills-debugging-testing) — 근본 원인 분석, 테스트 주도 개발, 불안정 테스트 추적 및 품질 검증.

<a id="skills-architecture-planning"></a>
#### 🏗️ 아키텍처 설계 및 기획 (1)

_요구사항 정리, 브레인스토밍, 시스템 설계 및 구현 계획 수립._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 브레인스토밍 설계](skills/brainstorming) | 구현 전 요구사항 정리·대안 비교·설계 문서 합의를 구조화하는 워크플로우(로컬 시각 컴패니언 지원). | `MIT` | 330,752 | `PASS_WITH_NOTES` (2026-12-02) | `skills/brainstorming` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-debugging-testing"></a>
#### 🐛 디버깅 및 테스트 검증 (1)

_근본 원인 분석, 테스트 주도 개발, 불안정 테스트 추적 및 품질 검증._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 체계적 디버깅 및 근본 원인 분석](skills/systematic-debugging) | 호출 추적·다층 방어·조건 기반 대기·테스트 오염 이분 탐색을 포함한 4단계 디버깅 방법론. | `MIT` | 330,752 | `PASS` (2026-12-02) | `skills/systematic-debugging` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<details>
<summary>추가 등록된 세부 카테고리 (16개 대기 중 — 펼쳐서 보기 및 추천)</summary>

새 항목은 보안 감사를 통과하면 해당 세부 카테고리에 자동 반영됩니다. 적합한 분류가 없으면 `catalog/categories.json`에 새 세부 카테고리를 추가하거나 [Issue로 추천](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)해 주세요.

- 🔍 **코드 리뷰 및 리팩토링** (`code-review-refactoring`) — PR 리뷰, 구조 리팩토링, 성능 최적화 및 유지보수성 개선.
- 🎨 **프론트엔드 및 UI 엔지니어링** (`frontend-ui-design`) — 웹/모바일 UI 구축, 디자인 시스템, 접근성 및 인터랙티브 프로토타입.
- 🌐 **브라우저 자동화** (`browser-automation`) — 브라우저 제어, DOM 탐색, 폼 자동화 및 E2E 워크플로우.
- 🔎 **웹 검색 및 스크래핑** (`web-search-scraping`) — 웹 검색, 마크다운 추출, 사이트 크롤링 및 구조화 데이터 수집.
- 🎬 **영상 제작 및 편집** (`video-creation`) — AI 영상 생성, 스토리보드 작성, FFmpeg 편집, 자막 및 숏폼 제작 워크플로우.
- 🖼️ **이미지 생성 및 비주얼 에셋** (`image-generation-design`) — AI 이미지 생성, 다이어그램/SVG 렌더링 및 비주얼 에셋 처리.
- 🎙️ **오디오·음성 및 음악** (`audio-speech-music`) — 음성 인식(STT), 음성 합성(TTS), 팟캐스트 편집 및 오디오 처리.
- 📝 **문서 작성 및 퍼블리싱** (`document-writing-publishing`) — PDF/DOCX/PPTX/XLSX 처리, 기술 문서 작성, 번역 및 콘텐츠 발행.
- 📚 **지식 베이스 및 협업** (`knowledge-base-notes`) — 위키, 노트, 캘린더, 이메일, 메신저 등 팀 협업 도구 연동.
- 📊 **데이터 분석 및 시각화** (`data-analysis-visualization`) — 탐색적 데이터 분석, BI 대시보드, 통계 리포팅 및 차트 시각화.
- 🗄️ **데이터베이스 및 스토리지** (`database-storage`) — SQL/NoSQL DB, 벡터 스토어, 오브젝트 스토리지 및 클라우드 드라이브.
- ☁️ **DevOps 및 클라우드 인프라** (`devops-cloud-infra`) — 컨테이너, Kubernetes, 클라우드/엣지 플랫폼, 모니터링 및 배포 도구.
- 🌿 **Git 및 프로젝트 관리** (`git-project-management`) — GitHub/GitLab 워크플로우, 이슈 트래커, 스프린트 및 릴리스 관리.
- 🤖 **AI/ML 및 모델 운영** (`ai-ml-model-ops`) — 모델 허브, 데이터셋 파이프라인, 파인튜닝, 평가 및 추론 API.
- 🛡️ **보안 스캔 및 컴플라이언스 감사** (`security-compliance-audit`) — 정적 보안 분석, 공급망 감사, 시크릿 탐지 및 취약점 점검.
- 📈 **금융 리서치 및 시장 분석** (`finance-research-quant`) — 재무제표 분석, 밸류에이션, 시장 데이터 조회 및 투자 리서치.

</details>
<!-- CATALOG:SKILLS:END -->

---

<a id="catalog-mcps"></a>
## 2. MCP Servers (세부 분야별)

고평점·활발히 유지보수되는 MCP 서버의 고정 버전 소스를 감사한 뒤, `mcps/<slug>/`에 **버전이 고정된 설정 패키지**(`mcp.json`, `README.md`, `SOURCE.json`, `AUDIT.md`)로 제공합니다.

<!-- CATALOG:MCPS:START -->
**세부 분야 바로가기 (클릭하여 이동):**

- [🌐 브라우저 자동화 (`1`)](#mcps-browser-automation) — 브라우저 제어, DOM 탐색, 폼 자동화 및 E2E 워크플로우.
- [🔎 웹 검색 및 스크래핑 (`1`)](#mcps-web-search-scraping) — 웹 검색, 마크다운 추출, 사이트 크롤링 및 구조화 데이터 수집.

<a id="mcps-browser-automation"></a>
#### 🌐 브라우저 자동화 (1)

_브라우저 제어, DOM 탐색, 폼 자동화 및 E2E 워크플로우._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Playwright MCP (Microsoft 공식)](mcps/playwright-mcp) | 구조화된 접근성 스냅샷 기반으로 브라우저 자동화를 지원하는 Microsoft 공식 Playwright MCP 서버. | `Apache-2.0` | 40,401 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/playwright-mcp` |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<a id="mcps-web-search-scraping"></a>
#### 🔎 웹 검색 및 스크래핑 (1)

_웹 검색, 마크다운 추출, 사이트 크롤링 및 구조화 데이터 수집._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Firecrawl MCP 서버](mcps/firecrawl-mcp) | 웹 검색·마크다운 스크래핑·크롤링·문서 파싱을 제공하는 Firecrawl 공식 MCP 서버. | `MIT` | 7,972 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/firecrawl-mcp` |

[↑ MCP Servers 분류 목차로 돌아가기](#catalog-mcps)

<details>
<summary>추가 등록된 세부 카테고리 (16개 대기 중 — 펼쳐서 보기 및 추천)</summary>

새 항목은 보안 감사를 통과하면 해당 세부 카테고리에 자동 반영됩니다. 적합한 분류가 없으면 `catalog/categories.json`에 새 세부 카테고리를 추가하거나 [Issue로 추천](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)해 주세요.

- 🏗️ **아키텍처 설계 및 기획** (`architecture-planning`) — 요구사항 정리, 브레인스토밍, 시스템 설계 및 구현 계획 수립.
- 🐛 **디버깅 및 테스트 검증** (`debugging-testing`) — 근본 원인 분석, 테스트 주도 개발, 불안정 테스트 추적 및 품질 검증.
- 🔍 **코드 리뷰 및 리팩토링** (`code-review-refactoring`) — PR 리뷰, 구조 리팩토링, 성능 최적화 및 유지보수성 개선.
- 🎨 **프론트엔드 및 UI 엔지니어링** (`frontend-ui-design`) — 웹/모바일 UI 구축, 디자인 시스템, 접근성 및 인터랙티브 프로토타입.
- 🎬 **영상 제작 및 편집** (`video-creation`) — AI 영상 생성, 스토리보드 작성, FFmpeg 편집, 자막 및 숏폼 제작 워크플로우.
- 🖼️ **이미지 생성 및 비주얼 에셋** (`image-generation-design`) — AI 이미지 생성, 다이어그램/SVG 렌더링 및 비주얼 에셋 처리.
- 🎙️ **오디오·음성 및 음악** (`audio-speech-music`) — 음성 인식(STT), 음성 합성(TTS), 팟캐스트 편집 및 오디오 처리.
- 📝 **문서 작성 및 퍼블리싱** (`document-writing-publishing`) — PDF/DOCX/PPTX/XLSX 처리, 기술 문서 작성, 번역 및 콘텐츠 발행.
- 📚 **지식 베이스 및 협업** (`knowledge-base-notes`) — 위키, 노트, 캘린더, 이메일, 메신저 등 팀 협업 도구 연동.
- 📊 **데이터 분석 및 시각화** (`data-analysis-visualization`) — 탐색적 데이터 분석, BI 대시보드, 통계 리포팅 및 차트 시각화.
- 🗄️ **데이터베이스 및 스토리지** (`database-storage`) — SQL/NoSQL DB, 벡터 스토어, 오브젝트 스토리지 및 클라우드 드라이브.
- ☁️ **DevOps 및 클라우드 인프라** (`devops-cloud-infra`) — 컨테이너, Kubernetes, 클라우드/엣지 플랫폼, 모니터링 및 배포 도구.
- 🌿 **Git 및 프로젝트 관리** (`git-project-management`) — GitHub/GitLab 워크플로우, 이슈 트래커, 스프린트 및 릴리스 관리.
- 🤖 **AI/ML 및 모델 운영** (`ai-ml-model-ops`) — 모델 허브, 데이터셋 파이프라인, 파인튜닝, 평가 및 추론 API.
- 🛡️ **보안 스캔 및 컴플라이언스 감사** (`security-compliance-audit`) — 정적 보안 분석, 공급망 감사, 시크릿 탐지 및 취약점 점검.
- 📈 **금융 리서치 및 시장 분석** (`finance-research-quant`) — 재무제표 분석, 밸류에이션, 시장 데이터 조회 및 투자 리서치.

</details>
<!-- CATALOG:MCPS:END -->

---

<a id="taxonomy"></a>
## 2단계 세부 분류 및 다국어 자동 동기화

모든 항목은 **대분류(Agent Skills / MCP Servers) → 세부 도메인**의 2단계 구조로 관리됩니다:
- 세부 카테고리는 [`catalog/categories.json`](catalog/categories.json)에서 4개 언어(`en`, `zh-CN`, `ja`, `ko`)로 중앙 관리하며, `other`·`misc` 같은 모호한 분류는 검증 스크립트가 차단합니다.
- 새 Skill 또는 MCP가 기존 세부 분류에 딱 맞지 않으면 `catalog/categories.json`에 더 세밀한 신규 카테고리를 추가하고 `python -X utf8 scripts/validate_repo.py --sync-index`를 실행하여 `catalog/index.json`과 4개 언어 README를 즉시 동기화합니다.

---

<a id="how-to-use"></a>
## 사용 방법

### Agent Skill 설치

`skills/<slug>/` 디렉터리를 에이전트 스킬 폴더(예: `~/.agents/skills/<slug>/` 또는 `.claude/skills/<slug>/`)에 복사하세요. 사용 전 `AUDIT.md`의 권한 및 주의사항을 확인하세요.

### MCP Server 연결

`mcps/<slug>/README.md`를 참고해 `mcps/<slug>/mcp.json`의 버전 고정 설정을 MCP 클라이언트(Antigravity, Claude Desktop, Cursor, VS Code 등)에 복사하고 환경 변수를 입력합니다.

---

<a id="contribute"></a>
## 커뮤니티 참여 및 거버넌스

- **Skill / MCP 추천**: [Recommendation Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)를 통해 추천해 주세요.
- **보안 제보**: [Security Report Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=security-report.yml) (정책은 [SECURITY.md](SECURITY.md) 참고).
- **Pull Request**: [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요. 모든 PR은 자동 보안 감사 후 `@K-3-LT` / `@aikevan`의 승인을 거쳐 병합됩니다.

## 로컬 검증 도구

```bash
python -X utf8 scripts/validate_repo.py --sync-index
python -X utf8 scripts/validate_repo.py
python -X utf8 scripts/security_preflight.py /path/to/candidate
python -X utf8 scripts/discover_candidates.py --limit 10
```
