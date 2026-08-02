# 00 · 项目上下文 〔本项目活记忆 · AI 维护〕

> **作用**:这是项目的"身份档案"。AI 接管项目时先读这里,了解项目目标、技术栈、目录、部署取值。
> **更新时机**:架构、技术栈、目录结构、端口、部署目录、重要约束变化时更新。

---

## 1. 项目是什么

- **项目名称**:`banksys_sy_chenhao`
- **一句话目标**:基于银行电话营销历史数据,提供交互式数据分析看板与在线定期存款认购预测系统。
- **使用者/受益者**:银行业务分析师、营销团队;通过数据洞察优化营销策略,通过预测模型识别高意向客户。
- **核心功能**:
  - **数据分析交互页面**:对银行营销数据进行多维度探索性分析(EDA),支持筛选、可视化与统计摘要。
  - **在线预测系统**:基于历史数据离线训练分类模型,提供点选式表单让用户输入客户特征,实时返回「是否会认购定期存款」的预测结果与置信度。
- **输入/数据**:
  - `data/train.csv` — 训练数据(22,500 条 × 21 列),含目标列 `subscribe`(yes/no)
  - `data/test.csv` — 预测数据(不含目标列),用于演示批量预测
  - 数据来源:UCI Bank Marketing Dataset(葡萄牙银行电话营销)
  - 数据不敏感,可进 Git;模型产物(`.pkl`/`.joblib`)不进 Git,由训练脚本在部署时生成或本地预训练后打包进镜像。

## 2. 技术栈

| 层 | 选型 | 理由 |
|---|---|---|
| 语言/运行时 | Python 3.11 | 课程统一版本,生态丰富(数据科学+Web) |
| Web/应用框架 | Streamlit | 专为数据应用设计,纯 Python 快速构建交互式看板与表单 |
| 数据处理 | pandas, numpy | 数据清洗、特征工程 |
| 可视化 | plotly / altair | 交互式图表,Streamlit 原生支持 |
| 机器学习 | scikit-learn | 经典分类模型(逻辑回归/随机森林/XGBoost),离线训练+在线推理 |
| 测试 | pytest | 课程统一测试框架 |
| 格式/静态检查 | ruff(format + check) | 快速、一站式替代 flake8+isort+black |
| 打包/运行 | Docker | 统一运行环境,便于 CI 构建与 CD 部署 |
| CI/CD | GitHub Actions | 通用、可视化、适合教学与团队协作 |

## 3. 目录地图

```text
banksys_sy_chenhao/
├── standards/                     # AI 项目记忆与通用规范
│   ├── README.md
│   ├── 00-project-context.md
│   ├── 01-requirements.md
│   ├── PROGRESS.md
│   ├── 02-coding-standards.md
│   ├── 03-testing-standards.md
│   ├── 04-git-workflow.md
│   ├── 05-cicd-standards.md
│   ├── 06-ai-collab-protocol.md
│   └── templates/
├── data/                          # 原始数据(可进 Git)
│   ├── train.csv
│   └── test.csv
├── src/                           # 源代码
│   ├── __init__.py
│   ├── data_loader.py             # 数据加载与预处理
│   ├── eda.py                     # EDA 分析与可视化组件
│   ├── model_trainer.py           # 离线模型训练
│   ├── predictor.py               # 在线推理(predict 函数)
│   ├── ui_analysis.py             # 数据分析页面(Streamlit)
│   └── ui_prediction.py           # 预测系统页面(Streamlit)
├── app.py                         # Streamlit 入口(多页面)
├── tests/                         # 测试目录
│   ├── __init__.py
│   ├── test_data_loader.py
│   ├── test_eda.py
│   ├── test_model_trainer.py
│   └── test_predictor.py
├── requirements.txt               # 生产运行依赖
├── requirements-dev.txt           # 本地/CI 检查依赖
├── Dockerfile                     # 容器构建
├── .github/workflows/
│   ├── ci.yml
│   └── cd.yml
├── .gitignore
└── README.md
```

> 新增目录前先更新本节,避免项目越做越散。

## 4. 质量门槛

| 类型 | 本项目标准 |
|---|---|
| 格式检查 | `ruff format --check .` |
| 静态检查 | `ruff check .` |
| 单元测试 | `pytest` |
| 覆盖率 | >=80% |
| 构建 | `docker build` 成功 |
| 业务/模型指标 | AUC >= 0.75(模型训练质量门禁);预测接口响应时间 < 2s |

## 5. 不变约束

- 密钥、密码、私钥、Token **绝不写进代码或文档**,只进 GitHub Secrets / 环境变量。
- 大文件(模型 .pkl/.joblib)默认不进 Git,由 Docker 构建时或运行时生成。
- `main` 分支受保护,日常开发必须走 feature 分支 + PR。
- CI 红灯不合并。

## 6. 部署/CI 占位符取值

> `guides/` 和 workflow 里的通用占位符,在本项目里的真实值只写这里。

| 占位符 | 本项目取值 | 说明 |
|---|---|---|
| `<APP>` | `banksys_sy_chenhao` | 应用名/镜像名/容器名 |
| `<DEPLOY_DIR>` | `/opt/banksys_sy_chenhao` | 服务器部署目录 |
| `<PORT>` | `8888` | 服务端口 |
| `<PORT_MAX>` | `8895` | 端口回退区间上限(8888-8895) |
| `<PYVER>` | `3.11` | Python 版本 |
| `<HEALTHCHECK>` | `_stcore/health` | 健康检查地址(Streamlit 内置端点) |
| `<SSH_USER>` | `root` 或 `deploy` | 部署用户 |
| `<SSH_HOST>` | `<服务器公网 IP 或域名>` | 不写敏感信息 |
