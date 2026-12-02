# Godot-MCP Setup

1. Install Godot 4.3+ (.NET build), the .NET 10 (or 8) SDK, and Node.js 22.14+.
2. Install the addon into your Godot project using the pinned CLI:
   `npx -y godot-cli@0.45.1 install-plugin ./MyGodotProject`
3. For fully local offline operation (recommended over the default `ai-game.dev` cloud relay), launch the editor with Custom mode and a bearer token:
   `npx -y godot-cli@0.45.1 open ./MyGodotProject --mode Custom --auth Required --token your_godot_mcp_token_here`
4. Start the server in the **AI Game Developer** dock, note the assigned `http://localhost:<port>/mcp` URL, and configure your MCP client (or run `npx -y godot-cli@0.45.1 setup-mcp <client> ./MyGodotProject --url http://localhost:<port> --token your_godot_mcp_token_here`).
