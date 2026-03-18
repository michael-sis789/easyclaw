# EasyClaw Netlify Deployment Guide

## 快速部署步骤

### 方法1: 手动部署 (推荐测试)

1. **压缩网站文件**
   ```bash
   cd /Users/chai/.openclaw/workspace/easyclaw_web
   zip -r easyclaw-deploy.zip index.html css/ js/ templates/ skills/ database/ backend/ netlify.toml install.sh
   ```

2. **登录 Netlify**
   - 访问 https://app.netlify.com
   - 使用 mic78ai@gmail.com 登录

3. **创建新站点**
   - 点击 "Add new site" → "Deploy manually"
   - 拖放 easyclaw-deploy.zip 文件
   - 等待部署完成

4. **设置域名**
   - Site settings → Domain management
   - Add custom domain: easyclaw.it.com
   - 按照提示配置 DNS

### 方法2: GitHub 自动部署 (推荐生产)

1. **创建 GitHub 仓库**
   ```bash
   cd /Users/chai/.openclaw/workspace/easyclaw_web
   git remote add origin https://github.com/yourusername/easyclaw.git
   git push -u origin main
   ```

2. **Netlify 连接 GitHub**
   - Netlify dashboard → "Add new site" → "Import an existing project"
   - 选择 GitHub → 授权 → 选择 easyclaw 仓库
   - Build settings:
     - Build command: (留空，静态网站)
     - Publish directory: .
   - 点击 "Deploy site"

3. **启用自动部署**
   - 每次 push 到 main 分支会自动重新部署
   - Pull Request 会生成预览链接

### 方法3: Netlify CLI (需要 Node.js)

如果您安装了 Node.js:

```bash
# 安装 Netlify CLI
npm install -g netlify-cli

# 登录
netlify login

# 初始化并部署
cd /Users/chai/.openclaw/workspace/easyclaw_web
netlify init
netlify deploy --prod
```

---

## 部署后配置

### 1. 设置环境变量
在 Netlify Dashboard → Site settings → Environment variables:

```
BASE_URL=https://easyclaw.it.com
EMAIL_PROVIDER=console
```

### 2. 配置自定义域名
1. Domain management → Add custom domain
2. 输入: easyclaw.it.com
3. 按提示配置 DNS (在 Namecheap 或您的域名注册商)

### 3. 启用 HTTPS
- 自动启用 Let's Encrypt SSL
- 强制 HTTPS: Site settings → HTTPS → Force HTTPS

---

## 目录结构说明

```
easyclaw_web/                 ← 这是网站根目录
├── index.html                ← 主页面
├── css/                      ← 样式文件
├── js/                       ← JavaScript
├── templates/                ← HTML模板
├── database/                 ← 数据库schema
├── backend/                  ← Python后端 (需要serverless适配)
├── skills/                   ← 技能文档
├── install.sh                ← 安装脚本
└── netlify.toml              ← Netlify配置
```

**注意:** 当前版本是纯静态前端演示。
完整后端功能需要:
- 升级到 Netlify Functions (serverless)
- 或使用外部服务器/VPS

---

## 部署清单

- [ ] 上传文件到 Netlify
- [ ] 配置自定义域名 easyclaw.it.com
- [ ] 设置环境变量
- [ ] 启用 HTTPS
- [ ] 测试所有页面
- [ ] 配置 DNS (在域名注册商)

---

## 测试链接

部署后访问:
- https://easyclaw.it.com (首页)
- https://easyclaw.it.com/login (登录页)
- https://easyclaw.it.com/dashboard (仪表板)

---

## 故障排除

**问题: 页面显示 404**
- 检查 publish 目录设置正确
- 确认 index.html 在根目录

**问题: CSS/JS 不加载**
- 检查文件路径是相对路径 (./css/...)
- 清除浏览器缓存

**问题: API 调用失败**
- 当前静态部署不支持后端 API
- 需要额外配置 Netlify Functions
