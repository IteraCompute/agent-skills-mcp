# Korean Law MCP (korean-law-mcp v4.15.39)

MCP server and CLI querying Korea's official Ministry of Government Legislation (법제처) Open API across statutes, precedents, administrative rules, ordinances, treaties, and tax interpretations, including citation verification.

## Prerequisites
- Node.js `>= 20.19.0`
- Free `OC` API key from [open.law.go.kr](https://open.law.go.kr/LSO/openApi/guideList.do)

## Setup

Run locally via `npx` over `stdio` (queries `open.law.go.kr` directly without using the hosted proxy):

```bash
LAW_OC=your-law-go-kr-oc-key npx -y --ignore-scripts --omit=optional korean-law-mcp@4.15.39
```

### Environment Variables
- `LAW_OC` (or `KOREAN_LAW_API_KEY`): Your 법제처 Open API `OC` key (required for local mode).
- `LAW_RESPONSE_TYPE`: Optional response format (`XML` default, or `JSON`).
