# SonarQube MCP Server Setup

Official SonarSource MCP server for code quality and security analysis with SonarQube Server or SonarQube Cloud.

## Prerequisites
- Docker (or OCI-compatible runtime such as Podman)
- A SonarQube user token (`SONARQUBE_TOKEN`)
- Either a SonarQube Cloud organization key (`SONARQUBE_ORG`) or a self-hosted SonarQube Server URL (`SONARQUBE_URL`, or `https://sonarqube.us` for SonarQube Cloud US)

## Configuration (Pinned Docker Image)

Add the following to your MCP client configuration:

```json
{
  "mcpServers": {
    "sonarqube": {
      "command": "docker",
      "args": [
        "run",
        "--init",
        "-i",
        "--rm",
        "-e",
        "SONARQUBE_TOKEN",
        "-e",
        "SONARQUBE_ORG",
        "-e",
        "SONARQUBE_URL",
        "sonarsource/sonarqube-mcp:1.33.0.5260"
      ],
      "env": {
        "SONARQUBE_TOKEN": "<YOUR_SONARQUBE_TOKEN>",
        "SONARQUBE_ORG": "<YOUR_SONARQUBE_ORG>",
        "SONARQUBE_URL": "<OPTIONAL_SONARQUBE_SERVER_URL>"
      }
    }
  }
}
```

Pull the pinned container image before first use with `docker pull sonarsource/sonarqube-mcp:1.33.0.5260`.
