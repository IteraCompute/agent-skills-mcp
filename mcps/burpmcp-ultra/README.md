# BurpMCP-Ultra Setup

Native Kotlin Burp Suite Professional extension (`2.3.2`) exposing 149+ web security testing tools over a token-secured localhost SSE MCP server.

## Build & Load into Burp Suite Pro

Requires JDK 17–21 to build:

```bash
git clone https://github.com/Cy-S3c/BurpMCP-Ultra.git
cd BurpMCP-Ultra
git checkout 0f1b9afdc079a5b853c2671fe655c0886d74df71
./gradlew shadowJar
```

1. In Burp Suite Professional, open **Extensions** -> **Add** and select `build/libs/burpmcp-ultra-2.3.2.jar`.
2. Open the **BurpMCP-Ultra > Server** tab and copy the generated Bearer token.
3. Configure your MCP client with `http://127.0.0.1:9876/` (root `/`, not `/sse`) and `Authorization: Bearer <TOKEN>`.
4. Only run against authorized targets; configure target scope enforcement (`mcp_scope_mode`) in the extension UI.
