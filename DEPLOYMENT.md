# MCP Cloud 배포 가이드

이 문서는 GitHub 리포지토리를 MCP Cloud에 연결하고 배포하는 방법을 설명합니다.

## 사전 준비

✅ **완료된 사항:**
- GitHub 리포지토리 설정 완료
- 필요한 파일들이 Git에 추가됨
- 배포 가능한 상태

## 배포 단계

### 1. GitHub에 푸시

먼저 변경사항을 GitHub에 푸시합니다:

```bash
git add .
git commit -m "Add nickname generation feature for MCP Cloud"
git push origin main
```

### 2. MCP Cloud에서 GitHub 연결

1. **MCP Cloud 접속**
   - MCP Cloud 플랫폼에 로그인
   - 대시보드로 이동

2. **새 프로젝트 생성**
   - "New Project" 또는 "Deploy" 버튼 클릭
   - "Connect GitHub Repository" 선택

3. **GitHub 인증**
   - GitHub 계정으로 인증
   - 필요한 권한 부여 (리포지토리 읽기 권한)

4. **리포지토리 선택**
   - `acorn025/mcp-server` 리포지토리 선택
   - `main` 브랜치 선택

### 3. 배포 설정

MCP Cloud에서 다음 설정을 구성합니다:

#### 빌드 설정
- **Build Command**: `npm run build`
- **Start Command**: `npm start`
- **Root Directory**: `/` (루트 디렉토리)

#### 환경 설정
- **Node.js Version**: 20.x 이상
- **Python Version**: 3.x (nickname.py 모듈 사용)

#### 패키지 설치
- **Install Command**: `npm install`

### 4. 배포 실행

설정이 완료되면:
1. "Deploy" 버튼 클릭
2. 배포 진행 상황 모니터링
3. 배포 완료 후 서버 URL 확인

## 프로젝트 정보

### 리포지토리 정보
- **GitHub URL**: `https://github.com/acorn025/mcp-server`
- **브랜치**: `main`
- **Entry Point**: `dist/index.js`

### 주요 기능
- **generate_nickname**: 키워드를 조합하여 영어 닉네임 생성
- **echo**: 메시지 에코
- **add**: 숫자 덧셈

### 기술 스택
- **Runtime**: Node.js
- **Language**: TypeScript
- **Python**: Python 3.x (nickname 모듈)

## 문제 해결

### 배포 실패 시

1. **빌드 오류**
   ```bash
   npm run build
   ```
   로컬에서 빌드가 성공하는지 확인

2. **의존성 오류**
   ```bash
   npm install
   ```
   package.json의 의존성이 올바른지 확인

3. **Python 모듈 오류**
   - Python이 설치되어 있는지 확인
   - requirements.txt 파일 확인

### 로그 확인

MCP Cloud 대시보드에서 배포 로그를 확인하여 오류 메시지를 확인하세요.

## 참고 자료

- [MCP 공식 문서](https://modelcontextprotocol.io/)
- [MCP SDK GitHub](https://github.com/modelcontextprotocol/typescript-sdk)

