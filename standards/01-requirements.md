# 01 · 需求 / 活 PRD 〔本项目活记忆 · AI 维护〕

> **作用**:这是本项目唯一的需求文档。所有新功能、缺陷、技术债都追加到这里,不要另起多个 PRD 文件。
> **更新时机**:每次有新需求、需求变更、验收标准变化时更新。

---

## 1. 需求来源

| 类型 | 来源 | 进入方式 |
|---|---|---|
| 功能需求 Feature | 用户 / 课程需求 | 写成用户故事 |
| 缺陷 Bug | 测试 / 线上日志 / 用户反馈 | 写复现步骤和期望结果 |
| 技术债 Tech Debt | 开发 / Review / CI/CD 故障 | 写影响和修复目标 |

---

## 2. Issue 生命周期

| 阶段 | 状态 | 动作 |
|---|---|---|
| 提出 | Open | 写清场景、目标、验收标准 |
| 排期 | Backlog / Todo | 决定优先级和负责人 |
| 开发 | In Progress | 从 main 开 feature 分支 |
| 评审 | In Review | 提 PR,等待 CI 和 Review |
| 合并 | Done | PR 合并 main,自动关闭 Issue |
| 验收 | Verified | 按验收标准确认 |

**追踪规则**:分支名带 Issue 号,PR 描述写 `closes #<编号>`。

---

## 3. 用户故事模板

```text
### US-<编号> <一句话标题> · 状态: Backlog
作为 <角色>,
我想要 <能力>,
以便 <价值>。

验收标准:
- AC1: Given <前提>,When <动作>,Then <可验证结果>。
- AC2: <补充标准>

技术备注:
- <可选:约束、边界、风险>
```

---

## 4. 需求清单

### US-1 初始化项目工程化与 CI/CD 管线 · 状态: Backlog

作为 **项目开发者**,
我想要 项目具备基础工程结构、测试门禁、CI 与 CD 管线,
以便 后续每次开发都能自动检查代码质量并自动部署到服务器。

验收标准:
- AC1: Given 空仓库,When AI 完成初始化,Then 项目目录结构符合 `00-project-context.md` 第 3 节目录地图,包含 `src/`、`tests/`、`app.py`、`requirements.txt`、`requirements-dev.txt`、`Dockerfile`、`.github/workflows/ci.yml`、`.github/workflows/cd.yml`。
- AC2: Given 代码提交到 feature 分支,When 创建 PR,Then CI 自动运行 ruff format --check、ruff check、pytest --cov --cov-fail-under=80,全部通过。
- AC3: Given CI 全绿且 PR 被人工合并到 main,When 合并事件触发,Then CD 自动执行: SSH → docker build → docker run → 健康检查 `/healthz` 返回 200。
- AC4: Given 服务已部署,When 访问 `http://<SSH_HOST>:8888/healthz`,Then 返回 `{"status":"ok"}` 且 HTTP 状态码 200。
- AC5: Given 任何 CI/CD 失败,When AI 修复后,Then 同步更新 `PROGRESS.md` 记录根因与修复。

技术备注:
- 初始化阶段只包含最小可启动的 Streamlit 应用(app.py 含 `/healthz` 端点)。
- 不包含数据分析或预测业务代码,仅验证工程管线通畅。
- 数据文件 `data/` 不进 Docker 镜像,通过 volume 或直接 COPY 处理。

---

### US-2 数据分析交互页面 · 状态: Backlog

作为 **银行业务分析师**,
我想要 在 Web 页面中交互式地探索银行营销数据,
以便 快速了解客户特征分布、认购率影响因素,为营销策略提供数据支撑。

验收标准:
- AC1: Given 应用已启动并加载 `data/train.csv`,When 用户打开数据分析页面,Then 页面显示数据集基本概览:总行数、总列数、认购率(yes/no 占比)、缺失值统计。
- AC2: Given 数据分析页面,When 用户在侧边栏选择分类特征(如 job、marital、education),Then 页面显示该特征各水平的认购率对比柱状图。
- AC3: Given 数据分析页面,When 用户在侧边栏选择数值特征(如 age、duration、campaign),Then 页面显示该特征的分布直方图,并可按 subscribe 分层着色。
- AC4: Given 数据分析页面,When 用户选择两个数值特征,Then 页面显示散点图,颜色按 subscribe 区分,支持分析特征间关系。
- AC5: Given 数据分析页面,When 用户应用筛选条件(如 age 范围、job 类型),Then 所有图表与统计数据实时联动更新。
- AC6: Given 数据分析页面,When 用户点击"导出报告",Then 当前筛选后的统计摘要以 CSV 格式下载。

技术备注:
- 使用 Streamlit 构建,可视化推荐 plotly(交互性强,与 Streamlit 集成好)。
- 页面按 `ui_analysis.py` 模块组织,与预测页面(`ui_prediction.py`)隔离。
- 数据加载模块 `data_loader.py` 负责统一的数据读取与预处理,两个页面共用。

---

### US-3 离线模型训练 · 状态: Backlog

作为 **数据科学家**,
我想要 基于历史营销数据离线训练一个分类模型,
以便 该模型后续可用于在线预测客户是否会认购定期存款。

验收标准:
- AC1: Given `data/train.csv`,When 执行模型训练脚本,Then 训练完成并输出模型文件(如 `model.joblib`),且训练过程日志包含:数据划分比例(如 80/20)、特征列表、模型超参数。
- AC2: Given 训练完成,When 在测试集上评估模型,Then AUC(ROC) >= 0.75,并输出分类报告(precision/recall/f1-score)。
- AC3: Given 训练完成,When 执行 `pytest tests/test_model_trainer.py`,Then 单元测试验证:模型文件可正确加载、predict 输出格式正确、predict_proba 返回两列概率。
- AC4: Given 训练脚本,When CI 运行 `python -m src.model_trainer --check-auc`,Then 若 AUC < 0.75 则 CI 失败,确保模型质量不过关不进主干。
- AC5: Given 原始数据含非数值特征,When 训练前执行特征工程,Then 分类变量被正确编码(如 One-Hot / Ordinal),缺失值被合理填充,数值特征被标准化。

技术备注:
- 推荐使用 scikit-learn Pipeline(ColumnTransformer + Classifier),便于在线推理时复现完全相同的预处理。
- 模型文件不进 Git(加入 `.gitignore`),在 Docker 构建时运行训练脚本生成,或作为 CI artifact 传递。
- 训练脚本支持 CLI 参数:`--data-path`、`--model-output`、`--check-auc`。

---

### US-4 在线预测系统 · 状态: Backlog

作为 **银行客户经理**,
我想要 通过点选表单输入客户特征信息,即可获得该客户是否会认购定期存款的预测结果,
以便 在日常营销中快速识别高意向客户,提高电话营销效率。

验收标准:
- AC1: Given 预测页面已加载训练好的模型,When 用户打开在线预测页面,Then 页面展示一个表单,每个输入字段对应模型所需特征,分类特征为下拉选择框,数值特征为数字输入框或滑块。
- AC2: Given 用户已填写所有必填字段,When 点击「预测」按钮,Then 页面显示预测结果:「会认购」或「不会认购」,并附带预测概率(置信度,如 78.5%)。
- AC3: Given 用户填写表单,When 某字段值超出合理范围(如 age=500),Then 前端即时提示验证错误,阻止提交无效输入。
- AC4: Given 预测结果已显示,When 用户点击「重置」按钮,Then 表单恢复初始默认值,结果清空。
- AC5: Given 模型文件缺失或加载失败,When 用户访问预测页面,Then 页面显示友好的错误提示"模型尚未训练,请先执行训练",而非程序崩溃。
- AC6: Given 用户在预测页面,When 用户点击「批量预测」并上传 CSV 文件,Then 系统返回逐行预测结果与概率,并支持下载为 CSV。

技术备注:
- 预测页面 `ui_prediction.py` 与数据分析页面导航切换通过 Streamlit 的 `st.navigation` / `st.Page` 实现。
- 输入表单字段:
  - 数值型(滑块/数字框):age(18-95)、duration(0-5000)、campaign(1-50)、pdays(0-1000)、previous(0-50)、emp_var_rate(-5~5)、cons_price_index(85~100)、cons_conf_index(-60~-20)、lending_rate3m(0~10)、nr_employed(4500~6000)
  - 分类型(下拉框):job(12 种)、marital(4 种)、education(8 种)、default(3 种)、housing(3 种)、loan(3 种)、contact(2 种)、month(10 种)、day_of_week(5 种)、poutcome(3 种)
  - 默认值取训练集 mode(分类型)/median(数值型)。

---

### US-5 Docker 容器化与部署 · 状态: Backlog

作为 **运维人员**,
我想要 应用以 Docker 容器方式运行,并通过 GitHub Actions CD 自动部署,
以便 实现环境一致性,避免"在我机器上能跑"的问题,且每次合并 main 后自动上线。

验收标准:
- AC1: Given Dockerfile,When 执行 `docker build -t banksys_sy_chenhao .`,Then 镜像构建成功,大小 < 1.5GB。
- AC2: Given 镜像已构建,When 执行 `docker run -d -p 8888:8888 banksys_sy_chenhao`,Then 容器启动成功,`curl http://localhost:8888/healthz` 返回 `{"status":"ok"}`。
- AC3: Given 镜像已构建,When 容器运行中,Then Streamlit 应用可通过 `http://localhost:8888` 访问,包含数据分析和预测两个页面。
- AC4: Given CD 触发(合并 main),When GitHub Actions runner 执行部署,Then 使用 SSH 连接服务器 → docker build → docker run 替换旧容器 → 健康检查通过 → 输出最终访问地址。
- AC5: Given 旧容器已运行,When CD 重新部署,Then 旧容器被 `docker rm -f` 停删,新容器以相同端口启动,实现零停机或秒级中断。
- AC6: Given 服务器端口 8888 已被占用,When CD 部署,Then 自动在 8888-8895 区间寻找空闲端口,最终部署端口写入 CD 日志。

技术备注:
- Dockerfile 构建时运行 `python -m src.model_trainer` 训练模型,确保镜像自带已训练模型。
- 容器内 Streamlit 监听 8888 端口。
- `.dockerignore` 排除 `__pycache__`、`.git`、`tests/`、`standards/` 等无关文件。

---

## 5. 非功能需求

- **安全**:密钥只进 Secrets,不进 Git;Streamlit 无需外部认证(内部工具场景)。
- **可维护**:一需求一小 PR,US-1 到 US-5 建议拆为 3~5 个 PR 逐步交付。
- **可测试**:核心逻辑(`data_loader`、`model_trainer`、`predictor`、`eda`)必须有单元测试,覆盖率 >= 80%。
- **可部署**:部署后必须有 `/healthz` 健康检查;CD 脚本幂等可重复执行。
- **性能**:预测接口单次响应 < 2s;数据分析页面首次加载 < 5s。
- **数据隐私**:数据为公开学术数据集,无隐私风险;但合规起见不在日志中打印完整客户记录。
