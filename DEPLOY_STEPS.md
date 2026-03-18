# EasyClaw GitHub + Netlify 部署步骤

## 快速部署指南

### 步骤 1: 创建 GitHub 仓库 (2分钟)

1. **访问** https://github.com/new
2. **填写信息:**
   - Repository name: `easyclaw`
   - Description: `Malaysian SME Automation Suite`
   - 选择 **Public** (或 Private)
   - ❌ **不要勾选** "Add a README file" (我们已经有 README 了)
   - ❌ **不要勾选** "Add .gitignore" 或 "Choose a license"
3. **点击** "Create repository"

**创建完成后，会显示以下命令:**
```bash
git remote add origin https://github.com/mic78ai/easyclaw.git
git branch -M main
git push -u origin main
```

---

### 步骤 2: 推送代码到 GitHub (1分钟)

**在终端运行:**
```bash
cd /Users/chai/.openclaw/workspace/easyclaw_web
./deploy_to_netlify.sh
```

**或手动执行:**
```bash
cd /Users/chai/.openclaw/workspace/easyclaw_web
git config user.email "mic78ai@gmail.com"
git config user.name "EasyClaw"
git remote add origin https://github.com/mic78ai/easyclaw.git
git branch -M main
git push -u origin main
```

**看到类似输出即成功:**
```
Enumerating objects: 50, done.
Counting objects: 100% (50/50), done.
Delta compression using up to 8 threads
Compressing objects: 100% (45/45), done.
Writing objects: 100% (50/50), 1.2 MiB | 2.5 MiB/s, done.
Total 50 (delta 5), reused 0 (delta 0)
To https://github.com/mic78ai/easyclaw.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

---

### 步骤 3: Netlify 连接 GitHub (3分钟)

1. **访问** https://app.netlify.com
2. **登录** mic78ai@gmail.com
3. **点击** "Add new site" → "Import an existing project"
4. **选择** "GitHub"
5. **授权** Netlify 访问 GitHub
6. **搜索并选择** `easyclaw` 仓库

**配置构建设置:**
- **Branch to deploy:** `main`
- **Base directory:** (留空)
- **Build command:** (留空)
- **Publish directory:** `.` (输入点号)

**点击** "Deploy site"

---

### 步骤 4: 配置自定义域名 (2分钟)

1. **Netlify Dashboard** → 点击您的站点
2. **Domain management** → "Add custom domain"
3. **输入:** `easyclaw.it.com`
4. **点击** "Verify" → "Add domain"

**配置 DNS (在 Namecheap):**
1. 登录 Namecheap
2. 找到 easyclaw.it.com 域名
3. 进入 Advanced DNS
4. 添加记录:
   - Type: CNAME Record
   - Host: @
   - Value: [Netlify 提供的域名，如 xxx.netlify.app]
   - TTL: Automatic

**等待 DNS 生效** (通常 5-30 分钟)

---

### 步骤 5: 测试部署 ✅

**访问以下链接测试:**

| 页面 | 预期结果 |
|------|----------|
| https://easyclaw.it.com | 显示首页，20个行业选择 |
| https://easyclaw.it.com/login | 显示登录页面 |
| https://easyclaw.it.com/dashboard | 显示仪表板 (需要登录) |

---

## 自动部署

连接成功后，**每次推送代码会自动重新部署:**

```bash
cd /Users/chai/.openclaw/workspace/easyclaw_web
# 修改代码后
git add -A
git commit -m "更新内容"
git push origin main
# Netlify 会自动重新部署!
```

---

## 故障排除

### 问题: "fatal: repository not found"
**解决:** 确保 GitHub 仓库已创建，且用户名正确

### 问题: "Permission denied"
**解决:** 需要登录 GitHub 账号，或配置 SSH key

### 问题: Netlify 显示 "Page not found"
**解决:** 
1. 检查 Publish directory 是否为 `.`
2. 确认 index.html 在仓库根目录
3. 重新部署

### 问题: 域名无法访问
**解决:**
1. 等待 DNS 生效 (最长48小时)
2. 检查 Namecheap DNS 设置
3. Netlify 中检查 HTTPS 证书状态

---

## 下一步

部署完成后:
- ✅ 分享网站给朋友测试
- ✅ 收集反馈改进
- ⚠️ 注意: 当前是纯静态演示，无后端功能
- 💡 如需完整功能，需要添加后端服务器

---

**需要帮助?** 随时问我！
