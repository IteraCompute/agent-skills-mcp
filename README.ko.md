# IteraCompute Agent Skills & MCP 허브

🌐 [English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어**

[IteraCompute](https://github.com/IteraCompute)가 매일 선별하고 보안 감사를 수행하는 고평점 **AI Agent Skills** 및 **Model Context Protocol (MCP) 서버** 공개 디렉터리입니다. 누구나 자유롭게 클론, 다운로드, Issue 추천 및 PR 제출을 할 수 있습니다.

<!-- CATALOG:STATS:START -->
**실시간 수록 현황**: 보안 감사 완료 Skills `118`개 · MCP Servers `2`개 · 활성 세부 카테고리 `24`개 (전체 등록 `28`개 · 자동 확장 지원)
<!-- CATALOG:STATS:END -->

> **보안 최우선 원칙**: 모든 Skill과 MCP 서버는 **고정된 업스트림 커밋/버전** 기준으로 정적 보안 스캔(`scripts/security_preflight.py`)과 AI 코드 라인별 감사를 모두 통과하고, 메인테이너의 검토를 거친 뒤에만 `main`에 병합됩니다.

**빠른 이동**: [Agent Skills](#catalog-skills) · [MCP Servers](#catalog-mcps) · [세부 분류 및 자동 동기화](#taxonomy) · [사용 방법](#how-to-use) · [기여하기](#contribute)

---

<a id="catalog-skills"></a>
## 1. Agent Skills (세부 분야별)

허용적 오픈소스 라이선스(`MIT`, `Apache-2.0`, `BSD`, `ISC` 등)의 우수 Skill을 파일 단위로 감사한 뒤 `skills/<slug>/`에 직접 수록합니다(업스트림 `LICENSE`, 파일별 SHA-256 해시, `AUDIT.md` 포함).

<!-- CATALOG:SKILLS:START -->
**세부 분야 바로가기 (클릭하여 이동):**

- [🏗️ 아키텍처 설계 및 기획 (`5`)](#skills-architecture-planning) — 요구사항 정리, 브레인스토밍, 시스템 설계 및 구현 계획 수립.
- [🐛 디버깅 및 테스트 검증 (`5`)](#skills-debugging-testing) — 근본 원인 분석, 테스트 주도 개발, 불안정 테스트 추적 및 품질 검증.
- [🔍 코드 리뷰 및 리팩토링 (`2`)](#skills-code-review-refactoring) — PR 리뷰, 구조 리팩토링, 성능 최적화 및 유지보수성 개선.
- [🎨 프론트엔드 및 UI 엔지니어링 (`10`)](#skills-frontend-ui-design) — 웹/모바일 UI 구축, 디자인 시스템, 접근성 및 인터랙티브 프로토타입.
- [🎬 영상 제작 및 편집 (`14`)](#skills-video-creation) — AI 영상 생성, 스토리보드 작성, FFmpeg 편집, 자막 및 숏폼 제작 워크플로우.
- [🖼️ 이미지 생성 및 비주얼 에셋 (`5`)](#skills-image-generation-design) — AI 이미지 생성, 다이어그램/SVG 렌더링 및 비주얼 에셋 처리.
- [📝 문서 작성 및 퍼블리싱 (`7`)](#skills-document-writing-publishing) — PDF/DOCX/PPTX/XLSX 처리, 기술 문서 작성, 번역 및 콘텐츠 발행.
- [📊 데이터 분석 및 시각화 (`2`)](#skills-data-analysis-visualization) — 탐색적 데이터 분석, BI 대시보드, 통계 리포팅 및 차트 시각화.
- [🗄️ 데이터베이스 및 스토리지 (`2`)](#skills-database-storage) — SQL/NoSQL DB, 벡터 스토어, 오브젝트 스토리지 및 클라우드 드라이브.
- [☁️ DevOps 및 클라우드 인프라 (`8`)](#skills-devops-cloud-infra) — 컨테이너, Kubernetes, 클라우드/엣지 플랫폼, 모니터링 및 배포 도구.
- [🌿 Git 및 프로젝트 관리 (`2`)](#skills-git-project-management) — GitHub/GitLab 워크플로우, 이슈 트래커, 스프린트 및 릴리스 관리.
- [🤖 AI/ML 및 모델 운영 (`13`)](#skills-ai-ml-model-ops) — 모델 허브, 데이터셋 파이프라인, 파인튜닝, 평가 및 추론 API.
- [work 에이전트 워크플로우 및 오케스트레이션 (`1`)](#skills-agent-workflow-orchestration) — 스킬 라우팅 규칙, 멀티 하네스 도구 매핑 및 에이전트 실행 오케스트레이션.
- [🧩 에이전트 스킬 작성 및 테스트 (`1`)](#skills-agent-skill-authoring) — AI 에이전트 스킬 작성, 구조 설계, 검색 최적화 및 동작 테스트 방법론.
- [🎓 교육 및 학습 가이드 (`1`)](#skills-education-learning-guides) — 제품 온보딩, 인터랙티브 튜토리얼 추천, 강의 탐색 및 학습 리소스 안내.
- [🧐 비판적 사고 및 사실 검증 (`1`)](#skills-critical-thinking-verification) — 사실 확인 질문, 추론 가정 검증, 누락된 맥락 점검 및 AI 응답 비판적 검토.
- [plug MCP 서버 개발 (`1`)](#skills-mcp-server-development) — Model Context Protocol(MCP) 서버 설계, SDK 구현, 스키마 검증 및 평가 하네스 구축을 위한 스킬.
- [spar 프롬프트 엔지니어링 및 평가 (`1`)](#skills-prompt-engineering-evals) — AI 에이전트 및 스킬의 작성, 벤치마킹 평가, 프롬프트·트리거 최적화를 위한 도구 모음입니다.
- [smar 모바일 앱 개발 (`19`)](#skills-mobile-app-development) — iOS, Android, React Native, Expo 등 모바일 앱 개발 및 성능 최적화.
- [book 학술 연구 및 논문 (`1`)](#skills-academic-research-papers) — 학술 논문 검색, arXiv·PDF·Markdown 읽기, 인용 메타데이터 조회 및 연구 문헌 워크플로.
- [acti 모니터링 및 관측성 (`1`)](#skills-monitoring-observability) — 애플리케이션 성능 모니터링, 텔레메트리 계측, 메트릭 조회, 오류 추적 및 분산 트레이싱.
- [cred 결제 및 전자상거래 (`16`)](#skills-payment-ecommerce) — 결제 처리, 청구 및 과금, 체크아웃, 마켓플레이스 정산, KYC 인증 및 전자상거래 수익 워크플로.

<a id="skills-architecture-planning"></a>
#### 🏗️ 아키텍처 설계 및 기획 (5)

_요구사항 정리, 브레인스토밍, 시스템 설계 및 구현 계획 수립._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [병렬 에이전트 작업 분배](skills/dispatching-parallel-agents) | 공유 상태나 순차 의존성이 없는 독립 작업들을 격리된 컨텍스트의 병렬 서브에이전트에 위임하는 워크플로 가이드입니다. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/dispatching-parallel-agents` |
| [구현 계획 인라인 실행](skills/executing-plans) | 단일 세션에서 구현 계획을 작업별로 순차 실행하며 TDD 검증, 진행 원장 기록, 최종 리뷰를 수행하는 스킬과 보조 스크립트입니다. | `MIT` | 330,792 | `PASS_WITH_NOTES` (2026-12-02) | `skills/executing-plans` |
| [서브에이전트 기반 개발](skills/subagent-driven-development) | 작업별 독립 구현 서브에이전트, 명세·품질 리뷰 게이트, 수정 루프, 최종 브랜치 리뷰를 통해 구현 계획을 실행하는 스킬입니다. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/subagent-driven-development` |
| [구현 계획 작성 스킬](skills/writing-plans) | 정확한 파일 경로, 인터페이스, TDD 검증 단계, 자체 점검 및 실행 인계를 포함한 체계적인 구현 계획을 작성하는 스킬입니다. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/writing-plans` |
| [Superpowers 브레인스토밍 설계](skills/brainstorming) | 구현 전 요구사항 정리·대안 비교·설계 문서 합의를 구조화하는 워크플로우(로컬 시각 컴패니언 지원). | `MIT` | 330,752 | `PASS_WITH_NOTES` (2026-12-02) | `skills/brainstorming` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-debugging-testing"></a>
#### 🐛 디버깅 및 테스트 검증 (5)

_근본 원인 분석, 테스트 주도 개발, 불안정 테스트 추적 및 품질 검증._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 진단](skills/diagnosing-superpowers) | 세션 기록을 근거 기반으로 분석해 버그 리포트 작성 및 민감 정보 마스킹 진단 번들 내보내기를 지원하는 읽기 전용 스킬입니다. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/diagnosing-superpowers` |
| [테스트 주도 개발 (TDD)](skills/test-driven-development) | 실패하는 테스트 우선 작성, 실제 동작 검증, 변이 점검을 포함한 엄격한 Red-Green-Refactor TDD 워크플로우를 적용하는 스킬입니다. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/test-driven-development` |
| [완료 전 검증 게이트](skills/verification-before-completion) | 작업, 테스트, 빌드 또는 버그 수정 완료를 보고하기 전에 최신 검증 명령 실행과 전체 출력 확인을 요구하는 스킬입니다. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/verification-before-completion` |
| [Superpowers 체계적 디버깅 및 근본 원인 분석](skills/systematic-debugging) | 호출 추적·다층 방어·조건 기반 대기·테스트 오염 이분 탐색을 포함한 4단계 디버깅 방법론. | `MIT` | 330,752 | `PASS` (2026-12-02) | `skills/systematic-debugging` |
| [Playwright 웹 앱 테스팅 툴킷](skills/webapp-testing) | Playwright로 로컬 웹 앱의 서버 수명 주기 관리, DOM 검사, 스크린샷 캡처 및 브라우저 콘솔 로그 수집을 자동화해 테스트·디버깅합니다. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/webapp-testing` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-code-review-refactoring"></a>
#### 🔍 코드 리뷰 및 리팩토링 (2)

_PR 리뷰, 구조 리팩토링, 성능 최적화 및 유지보수성 개선._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [코드 리뷰 수용 및 검증](skills/receiving-code-review) | 코드 리뷰 피드백을 맹목적으로 수용하지 않고 코드베이스 사실 확인과 YAGNI 점검을 거쳐 기술적으로 대응하는 워크플로입니다. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/receiving-code-review` |
| [코드 리뷰 요청 및 템플릿](skills/requesting-code-review) | 작업 완료나 병합 전에 읽기 전용 리뷰어 서브에이전트에게 정확한 Git 범위와 요구사항을 전달해 코드 품질을 검증하는 스킬입니다. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/requesting-code-review` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-frontend-ui-design"></a>
#### 🎨 프론트엔드 및 UI 엔지니어링 (10)

_웹/모바일 UI 구축, 디자인 시스템, 접근성 및 인터랙티브 프로토타입._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [프론트엔드 디자인 가이드](skills/frontend-design) | 천편일률적인 템플릿을 벗어나 의도적인 색상, 타이포그래피, 레이아웃 및 간결한 UX 카피를 설계하도록 돕는 프론트엔드 디자인 지침. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/frontend-design` |
| [Theme Factory 테마 스타일링 툴킷](skills/theme-factory) | 엄선된 10가지 색상 팔레트 및 타이포그래피 테마를 적용하거나 맞춤 테마를 생성해 슬라이드, 문서, HTML 아티팩트를 일관되게 스타일링합니다. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/theme-factory` |
| [Web 아티팩트 빌더 (React + shadcn/ui)](skills/web-artifacts-builder) | React, TypeScript, Tailwind CSS 및 shadcn/ui 기반의 다중 컴포넌트 웹 앱을 스캐폴딩하고 단일 HTML 파일로 번들링합니다. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/web-artifacts-builder` |
| [React 컴포지션 패턴](skills/composition-patterns) | 컴파운드 컴포넌트, 컨텍스트 상태 분리 및 React 19 API를 다루는 확장 가능한 React 컴포넌트 설계 가이드. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/composition-patterns` |
| [Vercel React 모범 사례](skills/react-best-practices) | 워터폴 제거, 번들 최적화, SSR/RSC 및 리렌더링 개선 등 70개 규칙을 담은 React/Next.js 성능 가이드. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/react-best-practices` |
| [React View Transitions 가이드](skills/react-view-transitions) | React의 `<ViewTransition>`, `addTransitionType`, CSS 레시피 및 Next.js 통합을 활용한 View Transition API 애니메이션 구현 가이드. | `NOASSERTION` | 35,322 | `PASS` (2026-12-02) | `skills/react-view-transitions` |
| [웹 디자인 가이드라인 감사](skills/web-design-guidelines) | 번들된 Vercel Web Interface Guidelines를 기준으로 접근성, 포커스, 폼, 모션, 성능 및 i18n 준수 여부를 검토하는 스킬. | `NOASSERTION` | 35,322 | `PASS` (2026-12-02) | `skills/web-design-guidelines` |
| [Hugging Face Gradio UI 개발](skills/huggingface-gradio) | Interface, Blocks, ChatInterface, 커스텀 HTML 컴포넌트, 워크플로 및 MCP 서버를 활용해 Python 웹 UI와 ML 데모를 구축합니다. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-gradio` |
| [Expo 디자인 시스템](skills/expo-design-system) | 시맨틱 토큰, 타이포그래피, 재사용 컴포넌트 규칙 및 네이티브 안티패턴 감사를 통해 Expo 앱 디자인 시스템을 구축하고 관리합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-design-system` |
| [Expo 네이티브 UI](skills/expo-native-ui) | Apple HIG와 Material 3에 맞춰 시맨틱 컬러, SF Symbols, 네이티브 컨트롤, 미디어 및 시각 효과를 갖춘 Expo 화면을 구현합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-native-ui` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-video-creation"></a>
#### 🎬 영상 제작 및 편집 (14)

_AI 영상 생성, 스토리보드 작성, FFmpeg 편집, 자막 및 숏폼 제작 워크플로우._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Remotion 모범 사례](skills/remotion-best-practices) | React 기반 영상 컴포지션 제작, Studio 미리보기, 자막, 지도 애니메이션, 멀티미디어 처리 및 SaaS 렌더링을 아우르는 Remotion 통합 스킬. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-best-practices` |
| [Remotion 자막 및 전사](skills/remotion-captions) | Whisper WebGPU 오디오 전사, SRT 가져오기 및 편집 가능한 자막 표시·애니메이션을 지원하는 공식 Remotion 스킬입니다. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-captions` |
| [Remotion 프로젝트 생성](skills/remotion-create) | create-video로 새 비디오 프로젝트를 스캐폴딩하고 Studio 미리보기 및 컴포지션 구조를 잡는 공식 Remotion 스킬입니다. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-create` |
| [Remotion 문서 검색](skills/remotion-docs) | Algolia 검색 및 Markdown 페이지 조회로 최신 Remotion 공식 문서를 찾아보는 공식 스킬입니다. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-docs` |
| [Remotion Elements 관리](skills/remotion-elements) | 재사용 가능한 비디오 컴포넌트 Element를 검색하고 라이브러리를 등록·설치하는 공식 Remotion 스킬입니다. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-elements` |
| [Remotion 인터랙티브 편집 설계](skills/remotion-interactivity) | Interactive 스키마, 인라인 스타일, 키프레임 및 타임라인 구조로 Remotion Studio에서 편집 가능한 코드를 작성하는 공식 스킬입니다. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-interactivity` |
| [Remotion 라이선스 안내](skills/remotion-license) | 공식 Remotion 라이선스 문서, FAQ, 약관 및 요금제 안내 리소스로 연결하는 공식 스킬입니다. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-license` |
| [Remotion 지도 애니메이션](skills/remotion-maps) | 정적 지도, Mapbox, MapLibre, MapTiler, CesiumJS를 활용해 Remotion 영상에서 결정론적 2D·3D 지도 애니메이션을 구현하기 위한 가이드와 재사용 컴포넌트입니다. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-maps` |
| [Remotion 마크업 및 애니메이션 모범 사례](skills/remotion-markup) | 프레임 기반 애니메이션, 미디어 컴포넌트, 시각 효과, 오디오, 폰트 및 FFmpeg 사용을 포함한 Remotion React 마크업 작성 모범 사례 가이드입니다. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-markup` |
| [Remotion 멀티미디어 (Mediabunny)](skills/remotion-multimedia) | 브라우저, Node.js, Bun 환경의 Remotion 워크플로에서 Mediabunny 라이브러리로 오디오 길이, 비디오 길이 및 해상도를 추출하는 가이드입니다. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-multimedia` |
| [Remotion 렌더링 및 타임라인 내보내기](skills/remotion-render) | Remotion에서 동영상, 정지 이미지, 투명 ProRes/WebM 출력 및 편집기용 OpenTimelineIO(.otio) 타임라인을 내보내는 가이드입니다. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-render` |
| [Remotion SaaS 앱 아키텍처 가이드](skills/remotion-saas) | React 프레임워크, @remotion/player, Node.js SSR 및 AWS Lambda를 활용해 Remotion 기반 웹 앱과 비디오 SaaS를 구축하기 위한 아키텍처 가이드입니다. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-saas` |
| [Remotion Studio 미리보기](skills/remotion-studio) | 브라우저 또는 IDE 내장 브라우저에서 Remotion Studio를 실행하고 포트·로그 CLI 플래그로 영상 미리보기를 검증하는 워크플로 가이드입니다. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-studio` |
| [Remotion 업그레이드](skills/remotion-upgrade) | Remotion 및 @remotion/* 종속성, 호환 보조 패키지, 락파일, 로컬 스킬을 일관되게 업그레이드합니다. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-upgrade` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-image-generation-design"></a>
#### 🖼️ 이미지 생성 및 비주얼 에셋 (5)

_AI 이미지 생성, 다이어그램/SVG 렌더링 및 비주얼 에셋 처리._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [알고리즘 아트 (p5.js)](skills/algorithmic-art) | 시드 기반 p5.js 제너러티브 알고리즘과 미학적 철학을 결합해 파라미터를 실시간 탐색할 수 있는 단일 HTML 인터랙티브 아트를 제작합니다. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/algorithmic-art` |
| [Anthropic 브랜드 가이드라인](skills/brand-guidelines) | 문서와 시각 자료에 Anthropic 공식 색상 팔레트 및 Poppins/Lora 타이포그래피 표준을 적용하는 브랜드 스타일 가이드입니다. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/brand-guidelines` |
| [캔버스 디자인](skills/canvas-design) | 시각 디자인 철학과 번들된 81개 OFL 폰트 에셋을 활용해 고품격 PNG 및 PDF 포스터·아트워크를 제작합니다. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/canvas-design` |
| [Slack 애니메이션 GIF 및 이모지 생성기](skills/slack-gif-creator) | Pillow 프레임 합성, 이징 곡선, 색상 양자화 및 검증기를 활용해 Slack에 최적화된 애니메이션 GIF와 커스텀 이모지를 제작합니다. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/slack-gif-creator` |
| [Expo 마스코트 디자인 및 Rive 애니메이션](skills/expo-mascot) | 콘셉트 시트, 투명 WebP 에셋, Rive 리깅과 의상 바인딩, React Native 화면 연동까지 Expo 앱용 2D 마스코트 제작을 안내합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-mascot` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-document-writing-publishing"></a>
#### 📝 문서 작성 및 퍼블리싱 (7)

_PDF/DOCX/PPTX/XLSX 처리, 기술 문서 작성, 번역 및 콘텐츠 발행._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [문서 공동 작성 워크플로](skills/doc-coauthoring) | 컨텍스트 수집, 반복 초안 작성, 독자 테스트의 3단계를 거쳐 기술 사양서, PRD, 제안서를 공동 작성하는 구조화된 워크플로. | `NOASSERTION` | 203,366 | `PASS_WITH_NOTES` (2026-12-02) | `skills/doc-coauthoring` |
| [DOCX 문서 생성·편집·검증](skills/docx) | OOXML XSD 검증, 변경 내용 추적 검사, 주석 추가, LibreOffice 변환을 지원하는 Word(.docx/.dotx) 작성 및 편집 스킬. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/docx` |
| [사내 커뮤니케이션 작성 지원](skills/internal-comms) | 3P 주간 보고, 사내 뉴스레터, FAQ 답변 및 일반 사내 공지를 일관된 형식으로 작성하기 위한 가이드와 템플릿. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/internal-comms` |
| [PDF 처리 및 양식 작성 도구](skills/pdf) | Python과 CLI 도구를 사용해 PDF 텍스트·표 추출, 병합·분할, OCR, 생성 및 입력/주석 양식 작성을 수행하는 종합 가이드. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/pdf` |
| [PPTX 프레젠테이션 생성 및 편집](skills/pptx) | pptxgenjs, OOXML 스크립트 및 LibreOffice 렌더링을 활용해 PowerPoint(.pptx/.potx) 슬라이드를 생성·편집·검증·추출하는 스킬입니다. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/pptx` |
| [XLSX 스프레드시트 작성 및 편집](skills/xlsx) | openpyxl, pandas 및 LibreOffice 수식 재계산을 사용하여 .xlsx/.xlsm/.csv 스프레드시트를 생성·편집·검증합니다. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/xlsx` |
| [Writing Guidelines 문서 검토](skills/writing-guidelines) | Vercel의 writing-guidelines 저장소에서 규칙을 가져와 문서와 산문의 문체 및 작성 가이드라인 준수 여부를 검토하는 스킬. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/writing-guidelines` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-data-analysis-visualization"></a>
#### 📊 데이터 분석 및 시각화 (2)

_탐색적 데이터 분석, BI 대시보드, 통계 리포팅 및 차트 시각화._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Stripe BFCM 대시보드](skills/stripe-bfcm-dashboard) | Stripe MCP Analytics 및 Query Runs API를 활용해 2026 BFCM 시즌 결제·고객·반복 매출 대시보드를 생성합니다. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-bfcm-dashboard` |
| [Stripe BFCM 분석 대시보드](skills/stripe-stripe-bfcm-dashboard) | 연결된 Stripe MCP 계정에서 결제, 고객 및 MRR/ARR 지표를 조회해 블랙프라이데이·사이버먼데이 분석 대시보드를 생성합니다. | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-stripe-bfcm-dashboard` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-database-storage"></a>
#### 🗄️ 데이터베이스 및 스토리지 (2)

_SQL/NoSQL DB, 벡터 스토어, 오브젝트 스토리지 및 클라우드 드라이브._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Supabase 개발 및 운영 가이드](skills/supabase) | Postgres, Auth, RLS 보안, Edge Functions, Storage, CLI 마이그레이션 및 MCP 연결 문제 해결을 다루는 공식 Supabase 스킬입니다. | `MIT` | 3,178 | `PASS` (2026-12-02) | `skills/supabase` |
| [Supabase Postgres 모범 사례](skills/supabase-postgres-best-practices) | 인덱스 최적화, 커넥션 풀링, RLS, 스키마 설계, 잠금 관리 및 EXPLAIN 분석을 다루는 Supabase 공식 PostgreSQL 가이드입니다. | `MIT` | 3,178 | `PASS` (2026-12-02) | `skills/supabase-postgres-best-practices` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-devops-cloud-infra"></a>
#### ☁️ DevOps 및 클라우드 인프라 (8)

_컨테이너, Kubernetes, 클라우드/엣지 플랫폼, 모니터링 및 배포 도구._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Vercel 배포 가이드](skills/deploy-to-vercel) | Git 연동, Vercel CLI 또는 인증 없는 임시 프리뷰 배포를 통해 애플리케이션을 Vercel에 배포하는 워크플로입니다. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/deploy-to-vercel` |
| [Vercel CLI(토큰 인증)](skills/vercel-cli-with-tokens) | `VERCEL_TOKEN` 기반 토큰 인증으로 Vercel CLI를 통해 프로젝트 배포, 환경 변수, 도메인 및 로그를 관리하는 스킬. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/vercel-cli-with-tokens` |
| [Vercel Optimize(비용 및 성능 감사)](skills/vercel-optimize) | Vercel CLI 메트릭과 정적 스캐너를 활용해 Next.js, SvelteKit, Nuxt, Astro 앱의 비용과 성능을 감사하는 스킬. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/vercel-optimize` |
| [AWS 컨텍스트 탐색(Hugging Face Cloud)](skills/hf-cloud-aws-context-discovery) | AWS 또는 SageMaker 작업 시작 전에 로컬의 활성 AWS 프로필, 리전, 계정 ID, 호출자 ARN 및 SSO 역할 제약을 확인하는 스킬. | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/hf-cloud-aws-context-discovery` |
| [SageMaker용 Python 환경 설정](skills/hf-cloud-python-env-setup) | uv 또는 venv를 사용해 SageMaker/AWS 작업용 격리된 Python 3.10–3.12 가상 환경과 최신 boto3·awscli를 구성합니다. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-python-env-setup` |
| [SageMaker IAM 사전 점검](skills/hf-cloud-sagemaker-iam-preflight) | SageMaker 배포 전에 기존 실행 역할을 탐색·검증하고, 필요한 경우에만 최소 권한 IAM 역할을 생성합니다. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-sagemaker-iam-preflight` |
| [EAS Hosting 배포](skills/eas-hosting) | Expo 웹 앱과 +api.ts 라우트를 EAS Hosting(Cloudflare Workers)에 배포하고 시크릿 및 커스텀 도메인을 관리합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-hosting` |
| [EAS 워크플로우](skills/eas-workflows) | 공식 스키마와 문서를 기반으로 Expo 프로젝트용 EAS CI/CD 워크플로우 YAML 작성, 편집 및 검증을 지원합니다. | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/eas-workflows` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-git-project-management"></a>
#### 🌿 Git 및 프로젝트 관리 (2)

_GitHub/GitLab 워크플로우, 이슈 트래커, 스프린트 및 릴리스 관리._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [개발 브랜치 마무리](skills/finishing-a-development-branch) | 전체 테스트 통과를 검증한 뒤 로컬 병합, PR 생성, 브랜치 유지 중 선택을 받아 안전하게 워크트리를 정리하는 Git 워크플로입니다. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/finishing-a-development-branch` |
| [Git Worktree 격리 워크스페이스](skills/using-git-worktrees) | 기존 worktree와 서브모듈을 감지하고 네이티브 도구나 git worktree로 작업 공간을 격리한 뒤 기본 테스트를 검증하는 스킬입니다. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/using-git-worktrees` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-ai-ml-model-ops"></a>
#### 🤖 AI/ML 및 모델 운영 (13)

_모델 허브, 데이터셋 파이프라인, 파인튜닝, 평가 및 추론 API._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [SageMaker 배포 플래너](skills/hf-cloud-sagemaker-deployment-planner) | 실시간, 스케일 투 제로, 비동기 등 Amazon SageMaker 모델 배포 경로를 선택하고 GPU 할당량을 확인해 배포를 계획합니다. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-sagemaker-deployment-planner` |
| [SageMaker 프로덕션 기본 배포](skills/hf-cloud-sagemaker-production-defaults) | 오토스케일링과 CloudWatch 경보가 기본 포함된 실시간·스케일 투 제로·비동기 SageMaker 엔드포인트를 배포·테스트·정리합니다. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-sagemaker-production-defaults` |
| [SageMaker 서빙 컨테이너 이미지 선택](skills/hf-cloud-serving-image-selection) | LLM, 임베딩, 리랭커, 확산 모델 배포를 위한 최적의 AWS DLC 이미지 URI, CUDA AMI, 환경 설정을 선택하고 미러링합니다. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-serving-image-selection` |
| [Hugging Face 모델 VRAM 추정 (hf-mem)](skills/hf-mem) | 가중치를 다운로드하지 않고 Safetensors, GGUF, ONNX 형식의 Hugging Face 모델에 필요한 GPU VRAM과 다중 GPU 적합성을 추정합니다. | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/hf-mem` |
| [Hugging Face 최적 모델 탐색기](skills/huggingface-best) | 공식 벤치마크 리더보드, 파라미터 크기, 라이선스 및 로컬 기기 메모리 예산을 기준으로 작업에 가장 적합한 Hugging Face 모델을 찾고 비교합니다. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-best` |
| [Hugging Face 데이터셋 뷰어](skills/huggingface-datasets) | Dataset Viewer API로 Hugging Face 데이터셋을 탐색·검색·필터링·페이지네이션하고 Parquet 샤드를 조회하며 데이터셋 및 에이전트 트레이스를 업로드합니다. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-datasets` |
| [Hugging Face LoRA Space 빌더](skills/huggingface-lora-space-builder) | 이미지 및 비디오 디퓨전 파이프라인용 Hugging Face LoRA 모델에 맞춘 ZeroGPU Gradio Space를 설계·작성·배포하고 스모크 테스트합니다. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-lora-space-builder` |
| [Hugging Face Spaces 구축 및 운영](skills/huggingface-spaces) | ZeroGPU, 영구 버킷, Inference Providers를 활용해 Hugging Face Spaces의 Gradio, Docker, Static 앱을 생성·설정·배포·디버깅합니다. | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/huggingface-spaces` |
| [Hugging Face Trackio 실험 추적](skills/huggingface-trackio) | Trackio Python API와 CLI로 ML 학습 메트릭을 기록·시각화하고, 진단 알림 발송 및 Hugging Face Spaces 대시보드 동기화를 지원하는 스킬. | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/huggingface-trackio` |
| [Hugging Face 비전 모델 학습](skills/huggingface-vision-trainer) | Transformers와 Hugging Face Jobs 클라우드 GPU를 사용해 객체 탐지, 이미지 분류, SAM/SAM2 세그멘테이션 모델을 학습 및 파인튜닝합니다. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-vision-trainer` |
| [Hugging Face ZeroGPU 개발 가이드](skills/huggingface-zerogpu) | Hugging Face Spaces ZeroGPU 기반 Gradio ML 데모를 위한 @spaces.GPU, 할당량, Pickle 프로세스 격리, 동시성 및 CUDA 휠 제약을 안내합니다. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-zerogpu` |
| [Transformers.js ML 추론 가이드](skills/transformers-js) | Transformers.js로 브라우저 및 Node.js/Bun/Deno 환경에서 WebGPU 또는 WASM 기반 NLP·비전·오디오·멀티모달 ML 모델을 실행하는 스킬. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/transformers-js` |
| [TRL LLM 사후 학습](skills/trl-training) | Hugging Face TRL Python API 및 CLI로 SFT, DPO, GRPO, KTO, 보상 모델 학습과 vLLM 연동 LLM 사후 학습을 수행하는 스킬. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/trl-training` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-agent-workflow-orchestration"></a>
#### work 에이전트 워크플로우 및 오케스트레이션 (1)

_스킬 라우팅 규칙, 멀티 하네스 도구 매핑 및 에이전트 실행 오케스트레이션._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 스킬 라우팅 규칙](skills/using-superpowers) | 응답 전 적용 가능한 스킬 호출과 우선순위를 규정하고 Claude Code·Codex·Gemini CLI·Antigravity 등 하네스별 도구 매핑을 제공하는 스킬입니다. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/using-superpowers` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-agent-skill-authoring"></a>
#### 🧩 에이전트 스킬 작성 및 테스트 (1)

_AI 에이전트 스킬 작성, 구조 설계, 검색 최적화 및 동작 테스트 방법론._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 스킬 작성 가이드](skills/writing-skills) | 테스트 주도 방식(TDD)으로 AI 에이전트 스킬을 작성, 구조화, 검색 최적화 및 서브에이전트 검증하는 방법론(선택적 Graphviz 렌더러 포함). | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/writing-skills` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-education-learning-guides"></a>
#### 🎓 교육 및 학습 가이드 (1)

_제품 온보딩, 인터랙티브 튜토리얼 추천, 강의 탐색 및 학습 리소스 안내._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Claude Academy 가이드](skills/academy-guide) | 사용자가 Claude 및 관련 제품 학습 방법을 질문할 때 Anthropic 공식 카탈로그에서 강좌·튜토리얼·활용 사례를 추천하는 스킬입니다. | `Apache-2.0` | 203,366 | `PASS_WITH_NOTES` (2026-12-02) | `skills/academy-guide` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-critical-thinking-verification"></a>
#### 🧐 비판적 사고 및 사실 검증 (1)

_사실 확인 질문, 추론 가정 검증, 누락된 맥락 점검 및 AI 응답 비판적 검토._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [비판적 검토 넛지 (Discernment Nudge)](skills/discernment-nudge) | 실질적인 조언이나 분석 끝에 2~3개의 구체적 후속 질문을 덧붙여 사용자가 사실 확인, 가정 점검 및 누락된 맥락을 파악하도록 돕습니다. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/discernment-nudge` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-mcp-server-development"></a>
#### plug MCP 서버 개발 (1)

_Model Context Protocol(MCP) 서버 설계, SDK 구현, 스키마 검증 및 평가 하네스 구축을 위한 스킬._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [MCP 서버 개발 및 평가 가이드](skills/mcp-builder) | TypeScript(v1/v2) 및 Python(FastMCP)으로 고품질 MCP 서버를 설계·구현·테스트하기 위한 개발 가이드와 평가 도구. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/mcp-builder` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-prompt-engineering-evals"></a>
#### spar 프롬프트 엔지니어링 및 평가 (1)

_AI 에이전트 및 스킬의 작성, 벤치마킹 평가, 프롬프트·트리거 최적화를 위한 도구 모음입니다._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Agent Skill 제작 및 평가 최적화 도구](skills/skill-creator) | 구조화된 평가, 블라인드 비교, HTML 리뷰 뷰어 및 트리거 설명 최적화를 통해 Agent Skill을 작성·벤치마킹·반복 개선하는 스킬입니다. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/skill-creator` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-mobile-app-development"></a>
#### smar 모바일 앱 개발 (19)

_iOS, Android, React Native, Expo 등 모바일 앱 개발 및 성능 최적화._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [React Native & Expo 모범 사례](skills/react-native-skills) | FlashList 가상화, Reanimated 애니메이션, 네이티브 내비게이션 및 모바일 UI 최적화를 다루는 React Native/Expo 가이드. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/react-native-skills` |
| [EAS 앱 스토어 배포](skills/eas-app-stores) | EAS를 사용해 iOS 및 Android 앱을 빌드하고 TestFlight, App Store, Google Play에 제출합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-app-stores` |
| [Expo Simulators (EAS Simulator)](skills/eas-simulator) | 클라우드 원격 iOS/Android 시뮬레이터에서 앱을 실행·제어하며 브라우저 미리보기와 실시간 Fast Refresh를 지원합니다. | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/eas-simulator` |
| [EAS Update (OTA 업데이트)](skills/eas-update) | expo-updates와 EAS CLI로 OTA JavaScript 및 에셋 업데이트를 구성·배포·테스트·디버깅합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-update` |
| [EAS Update 인사이트](skills/eas-update-insights) | 배포된 EAS Update의 상태(충돌률, 설치 수, 고유 사용자, 페이로드 크기, 임베디드 대비 OTA 비율)를 조회합니다. | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/eas-update-insights` |
| [Expo 애니메이션](skills/expo-animation) | Reanimated, Gesture Handler, Expo Router, expo-haptics를 활용해 부드러운 React Native 및 Expo 모바일 애니메이션을 구현합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-animation` |
| [Expo App Clip](skills/expo-app-clip) | Expo 앱에 iOS App Clip 타깃을 추가하고 AASA, 연결 도메인, 스마트 앱 배너 및 TestFlight 배포를 구성합니다. | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/expo-app-clip` |
| [Expo 브라운필드 통합](skills/expo-brownfield) | 기존 iOS/Android 네이티브 앱에 Expo 및 React Native를 통합하는 가이드를 제공합니다(분리형 AAR/XCFramework 및 통합형 지원). | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-brownfield` |
| [Expo 데이터 페칭](skills/expo-data-fetching) | Expo 앱의 fetch, React Query, 인증 토큰 관리, 오프라인 지원, 요청 취소 및 Expo Router 데이터 로더 구현과 디버깅을 지원합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-data-fetching` |
| [Expo 개발 클라이언트](skills/expo-dev-client) | 실기기 네이티브 코드 테스트를 위해 로컬 또는 EAS Build 및 TestFlight를 통해 Expo 개발 클라이언트를 빌드하고 배포합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-dev-client` |
| [Expo DOM 컴포넌트](skills/expo-dom) | Expo의 'use dom' 지시문을 사용해 네이티브 WebView와 웹에서 React 웹 코드를 동일하게 실행합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-dom` |
| [Expo 예제 모음](skills/expo-examples) | 공식 expo/examples 통합 템플릿을 검색해 기존 앱에 안전하게 적용하거나 @expo/agent-cli로 새 프로젝트를 스캐폴딩합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-examples` |
| [Expo 네이티브 모듈](skills/expo-module) | Swift, Kotlin, TypeScript 기반 Expo Modules API로 네이티브 모듈, 뷰, 라이프사이클 훅 및 Config Plugin을 작성합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-module` |
| [Expo 개요 및 작업 라우터](skills/expo-overview) | Expo 및 EAS 작업의 진입점 스킬입니다. 프로젝트 SDK 버전 확인, 공통 설정 규칙 적용, 적합한 세부 스킬 라우팅을 안내합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-overview` |
| [Expo 프로젝트 구조](skills/expo-project-structure) | 신규 Expo Router 앱을 위한 권장 폴더 구조 가이드입니다. 라우트 전용 src/app, screens, components, 서버 코드 분리를 다룹니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-project-structure` |
| [Expo Router 내비게이션](skills/expo-router) | Expo Router의 파일 기반 라우팅, NativeTabs, 네이티브 Stack, 모달, 폼 시트, 헤더 및 검색 바 구성 가이드입니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-router` |
| [Expo UI (@expo/ui)](skills/expo-ui) | @expo/ui로 SwiftUI 및 Jetpack Compose 기반 네이티브 UI를 구현하는 가이드입니다. 범용 컴포넌트와 로컬 타입 조회 스크립트를 제공합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-ui` |
| [Expo SDK 업그레이드](skills/expo-upgrade) | Expo SDK 업그레이드, 의존성 충돌 해결, React 19 및 React Compiler 적용, 지원 중단 패키지 마이그레이션 가이드입니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-upgrade` |
| [웹에서 Expo 네이티브로 마이그레이션](skills/expo-web-to-native) | Next.js·Vite 등 웹 React 앱을 단계적으로 Expo 네이티브 iOS/Android 앱으로 전환·재설계하는 마이그레이션 가이드입니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-web-to-native` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-academic-research-papers"></a>
#### book 학술 연구 및 논문 (1)

_학술 논문 검색, arXiv·PDF·Markdown 읽기, 인용 메타데이터 조회 및 연구 문헌 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Hugging Face 논문 페이지 연동](skills/huggingface-papers) | Hugging Face Paper Pages와 arXiv 논문을 Markdown으로 조회하고 구조화된 메타데이터 및 연결된 모델·데이터셋·Space를 검색합니다. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-papers` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-monitoring-observability"></a>
#### acti 모니터링 및 관측성 (1)

_애플리케이션 성능 모니터링, 텔레메트리 계측, 메트릭 조회, 오류 추적 및 분산 트레이싱._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [EAS Observe 모니터링](skills/eas-observe) | expo-observe를 설정하고 EAS CLI로 앱 시작, 라우트, 커스텀 이벤트, 오류 및 네트워크 트레이스를 조회합니다. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-observe` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<a id="skills-payment-ecommerce"></a>
#### cred 결제 및 전자상거래 (16)

_결제 처리, 청구 및 과금, 체크아웃, 마켓플레이스 정산, KYC 인증 및 전자상거래 수익 워크플로._

| 이름 | 요약 | 라이선스 | Stars | 보안 감사 | 경로 |
| --- | --- | --- | ---: | --- | --- |
| [Stripe Connect 구성 추천](skills/connect-recommend) | 비즈니스 모델과 코드베이스를 분석해 Stripe Connect 계정 구성, 결제 패턴, 손실 책임 및 임베디드 컴포넌트를 추천합니다. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/connect-recommend` |
| [Stripe Connect 인증 요구사항 조회](skills/connect-required-verification-information) | 플랫폼 국가, 계정 국가, 사업자 유형 및 기능별로 Stripe Connect 온보딩과 KYC 필수 검증 항목을 조회합니다. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/connect-required-verification-information` |
| [Metronome 사용량 기반 과금 가이드](skills/metronome) | 이벤트 수집, 과금 지표, 계약 및 요율표, 크레딧 관리, Stripe 인보이스 연동까지 Metronome 사용량 기반 빌링 통합을 안내합니다. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/metronome` |
| [Stripe Apps 개발 가이드](skills/stripe-apps) | Stripe Apps, 대시보드 UI 확장, 스크립트 확장, 백엔드, 웹훅 및 Secret Store 통합 구축과 검토를 지원합니다. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-apps` |
| [Stripe 연동 모범 사례](skills/stripe-best-practices) | Checkout, PaymentIntents, Connect v2, Billing, Metronome, Stripe Tax 및 Treasury를 다루는 공식 통합·보안 가이드. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-best-practices` |
| [Stripe Connect 구성 추천](skills/stripe-connect-recommend) | 비즈니스 URL, 설명 또는 코드베이스를 분석해 적합한 Stripe Connect v2 구성, 결제 패턴, 수수료 주체 및 임베디드 컴포넌트를 추천합니다. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-connect-recommend` |
| [Stripe Connect 인증 요건 조회](skills/stripe-connect-required-verification-information) | Stripe 공식 문서 엔드포인트를 조회하여 국가, 사업자 유형 및 기능별 Connect 계정 KYC/KYB 검증 요건을 안내합니다. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-connect-required-verification-information` |
| [Stripe 문서 조회](skills/stripe-docs) | Stripe CLI를 통해 제한된 문서를 포함한 Stripe 공식 문서와 API 레퍼런스를 터미널에서 검색하고 조회합니다. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-docs` |
| [Stripe 구현 플래너](skills/stripe-implementation-planner) | 비즈니스 및 결제 모델에 맞춰 `stripe tools plan` CLI 또는 MCP로 Stripe 제품 선택과 연동 아키텍처를 설계합니다. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-implementation-planner` |
| [Stripe & Metronome 사용량 기반 과금 가이드](skills/stripe-metronome) | Metronome 사용량 기반 과금 연동, 이벤트 수집, 계약 및 요율표 설계, 크레딧 관리와 Stripe 청구서 동기화를 안내합니다. | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-metronome` |
| [Stripe Pay B2B 송금](skills/stripe-pay) | `stripe pay` 및 Stripe Directory를 사용해 사전 확인과 드라이런 안전장치 하에 다른 Stripe 비즈니스로 송금하거나 결제 링크를 조회합니다. | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-pay` |
| [Stripe Apps 및 확장 기능 개발](skills/stripe-stripe-apps) | Stripe Apps, 대시보드 UI 확장, 스크립트 확장, 커스텀 워크플로우 액션 및 Secret Store 인증 구현과 배포를 안내합니다. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-apps` |
| [Stripe 통합 모범 사례](skills/stripe-stripe-best-practices) | Checkout Sessions, PaymentIntents, Connect v2, Billing, Tax, Treasury 및 API 키·웹훅 보안 모범 사례를 안내합니다. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-best-practices` |
| [Stripe 문서 조회](skills/stripe-stripe-docs) | 공식 Stripe CLI를 통해 터미널에서 Stripe 문서, API 레퍼런스 및 권한 제한 문서를 검색·열람하는 스킬입니다. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-docs` |
| [Stripe 구현 플래너](skills/stripe-stripe-implementation-planner) | 비즈니스 모델과 결제 요구사항에 맞춰 `stripe tools plan` CLI로 Stripe 제품 선택 및 연동 아키텍처를 설계하는 스킬입니다. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-implementation-planner` |
| [Stripe Pay 송금 워크플로우](skills/stripe-stripe-pay) | 공식 Stripe CLI(`stripe directory` / `stripe pay`)로 수신자를 확인하고 드라이런 및 사용자 승인 후 다른 Stripe 비즈니스에 송금하는 스킬입니다. | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-stripe-pay` |

[↑ Agent Skills 분류 목차로 돌아가기](#catalog-skills)

<details>
<summary>추가 등록된 세부 카테고리 (6개 대기 중 — 펼쳐서 보기 및 추천)</summary>

새 항목은 보안 감사를 통과하면 해당 세부 카테고리에 자동 반영됩니다. 적합한 분류가 없으면 `catalog/categories.json`에 새 세부 카테고리를 추가하거나 [Issue로 추천](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)해 주세요.

- 🌐 **브라우저 자동화** (`browser-automation`) — 브라우저 제어, DOM 탐색, 폼 자동화 및 E2E 워크플로우.
- 🔎 **웹 검색 및 스크래핑** (`web-search-scraping`) — 웹 검색, 마크다운 추출, 사이트 크롤링 및 구조화 데이터 수집.
- 🎙️ **오디오·음성 및 음악** (`audio-speech-music`) — 음성 인식(STT), 음성 합성(TTS), 팟캐스트 편집 및 오디오 처리.
- 📚 **지식 베이스 및 협업** (`knowledge-base-notes`) — 위키, 노트, 캘린더, 이메일, 메신저 등 팀 협업 도구 연동.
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
<summary>추가 등록된 세부 카테고리 (26개 대기 중 — 펼쳐서 보기 및 추천)</summary>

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
- work **에이전트 워크플로우 및 오케스트레이션** (`agent-workflow-orchestration`) — 스킬 라우팅 규칙, 멀티 하네스 도구 매핑 및 에이전트 실행 오케스트레이션.
- 🧩 **에이전트 스킬 작성 및 테스트** (`agent-skill-authoring`) — AI 에이전트 스킬 작성, 구조 설계, 검색 최적화 및 동작 테스트 방법론.
- 🎓 **교육 및 학습 가이드** (`education-learning-guides`) — 제품 온보딩, 인터랙티브 튜토리얼 추천, 강의 탐색 및 학습 리소스 안내.
- 🧐 **비판적 사고 및 사실 검증** (`critical-thinking-verification`) — 사실 확인 질문, 추론 가정 검증, 누락된 맥락 점검 및 AI 응답 비판적 검토.
- plug **MCP 서버 개발** (`mcp-server-development`) — Model Context Protocol(MCP) 서버 설계, SDK 구현, 스키마 검증 및 평가 하네스 구축을 위한 스킬.
- spar **프롬프트 엔지니어링 및 평가** (`prompt-engineering-evals`) — AI 에이전트 및 스킬의 작성, 벤치마킹 평가, 프롬프트·트리거 최적화를 위한 도구 모음입니다.
- smar **모바일 앱 개발** (`mobile-app-development`) — iOS, Android, React Native, Expo 등 모바일 앱 개발 및 성능 최적화.
- book **학술 연구 및 논문** (`academic-research-papers`) — 학술 논문 검색, arXiv·PDF·Markdown 읽기, 인용 메타데이터 조회 및 연구 문헌 워크플로.
- acti **모니터링 및 관측성** (`monitoring-observability`) — 애플리케이션 성능 모니터링, 텔레메트리 계측, 메트릭 조회, 오류 추적 및 분산 트레이싱.
- cred **결제 및 전자상거래** (`payment-ecommerce`) — 결제 처리, 청구 및 과금, 체크아웃, 마켓플레이스 정산, KYC 인증 및 전자상거래 수익 워크플로.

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
