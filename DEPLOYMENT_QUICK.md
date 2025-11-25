# 빠른 배포 가이드 (Quick Deploy Guide)

## 1단계: GitHub에 푸시
```bash
git add .
git commit -m "Ready for MCP Cloud deployment"
git push origin main
```

## 2단계: MCP Cloud에서 연결
1. MCP Cloud → New Project → Connect GitHub
2. `acorn025/mcp-server` 선택
3. 배포 설정:
   - Build: `npm run build`
   - Start: `npm start`
   - Node.js: 20.x
4. Deploy 클릭!

## 완료! 🚀

