# Funplay MCP for Unity Setup

1. Install the Unity UPM package (`v0.7.9`) in **Window > Package Manager > + > Add package from git URL** using `https://github.com/FunplayAI/funplay-unity-mcp.git#v0.7.9`, or via OpenUPM:
   ```bash
   openupm add com.gamebooom.unity.mcp@0.7.9
   ```
2. In Unity Editor, open **Funplay > MCP Server** to start the local Streamable HTTP server and copy your project-scoped URL (`http://127.0.0.1:<port>/mcp/project/<project-id>/`).
3. Use the built-in **Configure** button or paste the copied URL into your MCP client config. (Optionally, the separately packaged NuGet stdio bridge `funplay.unity.mcp` v`0.7.9` can bridge stdio-only clients.)
