#!/usr/bin/env node

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
  ListResourcesRequestSchema,
  ReadResourceRequestSchema,
} from "@modelcontextprotocol/sdk/types.js";

/**
 * MCP 서버 인스턴스 생성
 */
const server = new Server(
  {
    name: "mcp-server",
    version: "1.0.0",
  },
  {
    capabilities: {
      tools: {},
      resources: {},
    },
  }
);

/**
 * 사용 가능한 도구 목록 제공
 */
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: "echo",
        description: "입력된 텍스트를 그대로 반환합니다",
        inputSchema: {
          type: "object",
          properties: {
            message: {
              type: "string",
              description: "반환할 메시지",
            },
          },
          required: ["message"],
        },
      },
      {
        name: "add",
        description: "두 숫자를 더합니다",
        inputSchema: {
          type: "object",
          properties: {
            a: {
              type: "number",
              description: "첫 번째 숫자",
            },
            b: {
              type: "number",
              description: "두 번째 숫자",
            },
          },
          required: ["a", "b"],
        },
      },
    ],
  };
});

/**
 * 도구 실행 핸들러
 */
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  switch (name) {
    case "echo": {
      return {
        content: [
          {
            type: "text",
            text: `에코: ${args?.message || ""}`,
          },
        ],
      };
    }

    case "add": {
      const a = (args as any)?.a || 0;
      const b = (args as any)?.b || 0;
      const result = a + b;
      return {
        content: [
          {
            type: "text",
            text: `${a} + ${b} = ${result}`,
          },
        ],
      };
    }

    default:
      throw new Error(`알 수 없는 도구: ${name}`);
  }
});

/**
 * 리소스 목록 제공
 */
server.setRequestHandler(ListResourcesRequestSchema, async () => {
  return {
    resources: [
      {
        uri: "example://resource1",
        name: "예제 리소스 1",
        description: "첫 번째 예제 리소스",
        mimeType: "text/plain",
      },
      {
        uri: "example://resource2",
        name: "예제 리소스 2",
        description: "두 번째 예제 리소스",
        mimeType: "application/json",
      },
    ],
  };
});

/**
 * 리소스 읽기 핸들러
 */
server.setRequestHandler(ReadResourceRequestSchema, async (request) => {
  const { uri } = request.params;

  switch (uri) {
    case "example://resource1":
      return {
        contents: [
          {
            uri,
            mimeType: "text/plain",
            text: "이것은 예제 리소스 1의 내용입니다.",
          },
        ],
      };

    case "example://resource2":
      return {
        contents: [
          {
            uri,
            mimeType: "application/json",
            text: JSON.stringify({ message: "예제 리소스 2", data: [1, 2, 3] }, null, 2),
          },
        ],
      };

    default:
      throw new Error(`알 수 없는 리소스: ${uri}`);
  }
});

/**
 * 서버 시작
 */
async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error("MCP 서버가 시작되었습니다");
}

main().catch((error) => {
  console.error("서버 오류:", error);
  process.exit(1);
});

