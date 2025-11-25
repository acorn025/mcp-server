#!/usr/bin/env node

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
  ListResourcesRequestSchema,
  ReadResourceRequestSchema,
} from "@modelcontextprotocol/sdk/types.js";
import { exec } from "child_process";
import { promisify } from "util";
import * as path from "path";
import * as fs from "fs";

const execAsync = promisify(exec);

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
 * Python 스크립트 실행 헬퍼 함수
 */
async function runPythonScript(
  scriptPath: string,
  args: Record<string, any>
): Promise<string> {
  // 임시 Python 스크립트 생성 (mcp 디렉토리에 생성)
  const mcpDir = path.join(process.cwd(), "mcp");
  const tempScript = path.join(mcpDir, ".temp_nickname_call.py");
  const argsClean = { ...args };
  if (argsClean.keyword4 === null || argsClean.keyword4 === undefined) {
    delete argsClean.keyword4;
  }
  const argsStr = JSON.stringify(argsClean).replace(/\\/g, "\\\\").replace(/"/g, '\\"');
  
  const pythonCode = `import sys
import json
import os

# mcp 디렉토리를 Python 경로에 추가
mcp_dir = r"${mcpDir.replace(/\\/g, "/")}"
sys.path.insert(0, mcp_dir)

from modules.nickname import generate_nickname

args = json.loads('${argsStr}')
keyword4 = args.get('keyword4') if 'keyword4' in args else None
result = generate_nickname(
    args['keyword1'],
    args['keyword2'],
    args['keyword3'],
    args['style'],
    keyword4
)
print(json.dumps(result))
`;

  try {
    fs.writeFileSync(tempScript, pythonCode, "utf-8");
    
    const { stdout, stderr } = await execAsync(`python "${tempScript}"`);

    if (stderr && !stderr.includes("Warning") && stderr.trim()) {
      throw new Error(`Python 실행 오류: ${stderr}`);
    }

    return stdout.trim();
  } finally {
    // 임시 파일 정리
    if (fs.existsSync(tempScript)) {
      try {
        fs.unlinkSync(tempScript);
      } catch (e) {
        // 파일 삭제 실패는 무시
      }
    }
  }
}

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
      {
        name: "generate_nickname",
        description: "키워드 3-4개와 스타일을 조합하여 닉네임을 생성합니다",
        inputSchema: {
          type: "object",
          properties: {
            keyword1: {
              type: "string",
              description: "첫 번째 키워드 (필수 포함)",
            },
            keyword2: {
              type: "string",
              description: "두 번째 키워드",
            },
            keyword3: {
              type: "string",
              description: "세 번째 키워드",
            },
            style: {
              type: "string",
              description: "닉네임 스타일 (aesthetic, cute, game, professional 등)",
              enum: ["aesthetic", "cute", "game", "professional"],
            },
            keyword4: {
              type: "string",
              description: "네 번째 키워드 (선택사항)",
            },
          },
          required: ["keyword1", "keyword2", "keyword3", "style"],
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

    case "generate_nickname": {
      try {
        const keyword1 = (args as any)?.keyword1 || "";
        const keyword2 = (args as any)?.keyword2 || "";
        const keyword3 = (args as any)?.keyword3 || "";
        const style = (args as any)?.style || "default";
        const keyword4 = (args as any)?.keyword4 || null;

        const modulePath = path.join(process.cwd(), "mcp", "modules", "nickname.py");
        
        // Python 스크립트 실행
        const result = await runPythonScript(modulePath, {
          keyword1,
          keyword2,
          keyword3,
          style,
          keyword4,
        });

        const nicknameData = JSON.parse(result);

        return {
          content: [
            {
              type: "text",
              text: JSON.stringify(nicknameData, null, 2),
            },
          ],
        };
      } catch (error: any) {
        return {
          content: [
            {
              type: "text",
              text: `닉네임 생성 오류: ${error.message}`,
            },
          ],
          isError: true,
        };
      }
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

