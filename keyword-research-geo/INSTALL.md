# Installation Guide - Keyword Research & GEO Analytics Skill

本指南帮助你在 Claude Code、Cursor、Windsurf 等 AI Coding 工具中安装和使用本 Skill。

---

## 方式 1: 直接解压使用（推荐）

### Step 1: 解压文件

```bash
unzip keyword-research-geo.zip -d ~/skills/
cd ~/skills/keyword-research-geo
```

### Step 2: 安装依赖

```bash
pip install -r requirements.txt
```

### Step 3: 配置 API Key

在 `.env` 文件中配置（或直接 export）：

```bash
export GEMINI_API_KEY="your_gemini_api_key_here"
```

获取 Gemini API Key: https://aistudio.google.com/apikey

### Step 4: 运行测试

```bash
python scripts/generate_geo_queries.py \
  --brand "Your Brand" \
  --audience "Your target audience" \
  --output test_output.json
```

---

## 方式 2: 在 Claude Code / Cursor 中使用

### Step 1: 打开项目

在 Claude Code 或 Cursor 中打开解压后的 `keyword-research-geo` 目录。

### Step 2: 安装依赖

在终端中运行：

```bash
pip install -r requirements.txt
```

### Step 3: 配置环境变量

在项目根目录创建 `.env` 文件：

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### Step 4: 使用 AI 助手

在 Claude Code 或 Cursor 中，向 AI 助手发送指令：

```
请使用 scripts/generate_geo_queries.py 为品牌 "DHL" 生成 GEO 查询，
目标人群是 "中国出海跨境电商企业"
```

AI 助手会自动执行脚本并返回结果。

---

## 方式 3: 集成到现有项目

### Step 1: 复制 scripts 目录

```bash
cp -r keyword-research-geo/scripts /path/to/your/project/
```

### Step 2: 安装依赖

```bash
pip install google-genai requests
```

### Step 3: 在代码中调用

```python
from scripts.generate_geo_queries import GEOQueryGenerator

generator = GEOQueryGenerator()
report = generator.generate_report(
    brand="Your Brand",
    audience="Your target audience",
    output_file="output.json"
)
```

---

## 验证安装

运行以下命令验证安装是否成功：

```bash
python -c "from google import genai; print('✅ Installation successful!')"
```

如果看到 `✅ Installation successful!`，说明安装成功。

---

## 常见问题

### Q1: 如何在 Windows 上安装？

**A**: 使用 PowerShell 或 CMD：

```powershell
pip install -r requirements.txt
$env:GEMINI_API_KEY="your_key_here"
python scripts/generate_geo_queries.py --brand "Test" --audience "Test audience" --output test.json
```

### Q2: 如何在 macOS 上安装？

**A**: 使用 Terminal：

```bash
pip3 install -r requirements.txt
export GEMINI_API_KEY="your_key_here"
python3 scripts/generate_geo_queries.py --brand "Test" --audience "Test audience" --output test.json
```

### Q3: 如何在 Docker 中使用？

**A**: 创建 Dockerfile：

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
ENV GEMINI_API_KEY=""
CMD ["python", "scripts/generate_geo_queries.py", "--brand", "Test", "--audience", "Test", "--output", "output.json"]
```

构建并运行：

```bash
docker build -t geo-skill .
docker run -e GEMINI_API_KEY="your_key" geo-skill
```

---

## 下一步

安装完成后，查看以下文档：

1. **README.md** - 完整功能说明
2. **SKILL.md** - 详细使用文档
3. **examples/** - 示例输出

---

**需要帮助？** 联系 gary@blue-dot.io
