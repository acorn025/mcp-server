#!/usr/bin/env python3
"""
FastMCP 서버
nickname 모듈의 generate_nickname 함수를 FastMCP 도구로 등록합니다.
"""
from fastmcp import FastMCP
import sys
import os

# mcp 디렉토리를 Python 경로에 추가
current_dir = os.path.dirname(os.path.abspath(__file__))
mcp_dir = os.path.join(current_dir, "mcp")
sys.path.insert(0, mcp_dir)

from modules.nickname import generate_nickname

# FastMCP 서버 인스턴스 생성
mcp = FastMCP("Nickname Generator Server")

@mcp.tool()
def generate_nickname_tool(
    keyword1: str,
    keyword2: str,
    keyword3: str,
    style: str,
    keyword4: str = None
) -> dict:
    """
    키워드 3-4개와 스타일을 조합하여 자연스러운 영어 닉네임을 생성합니다.
    
    Args:
        keyword1: 첫 번째 키워드 (필수 포함)
        keyword2: 두 번째 키워드
        keyword3: 세 번째 키워드
        style: 닉네임 스타일 ("aesthetic", "cute", "game", "professional" 등)
        keyword4: 네 번째 키워드 (선택사항)
    
    Returns:
        {"nickname": "<생성된 닉네임>"} 형식의 딕셔너리 (7~12자, 영어)
    """
    return generate_nickname(keyword1, keyword2, keyword3, style, keyword4)

if __name__ == "__main__":
    mcp.run()

