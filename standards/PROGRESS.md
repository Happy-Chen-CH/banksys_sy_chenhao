# PROGRESS · banksys_sy_chenhao 〔本项目活记忆 · 状态机〕

> **作用**:这是项目的"存档点"。任意 AI、任意重启会话,读它即可知道当前做到哪、下一步做什么、踩过什么坑。
> **更新时机**:每完成一个有意义步骤、每次会话结束前。
> **格式要求**:时间倒序,最新在上;短、准、可接力。

---

## 当前状态 (最后更新: 2026-08-02 · by AI)

- **阶段**:`初始化 — 六步流程第⑤步(准备创建 PR)`
- **上一步完成**:Step ④ 本地 CI 自检全绿 — ruff format ✅ / ruff check ✅ / pytest 3 passed ✅ / coverage 100% ✅
- **下一步 (TODO 第一条)**:Step ⑤ 提交代码并推送 feature 分支,创建 PR。
- **阻塞项**:无

---

## 待办清单 (TODO,按优先级)

### 第一批:项目初始化(对应 US-1,走通六步流程)

- [x] **Step ① 建仓**:将 `standards-template/` 复制为 `standards/`;用 `gh` 创建 GitHub 仓库 `banksys_sy_chenhao`(开源);推送 `main`。**✋ 人类已配置 Secrets(SSH_PRIVATE_KEY/SSH_HOST/SSH_USER)**。
- [x] **Step ② 开分支**:从 `main` 切出 `feature/1-project-init`。
- [x] **Step ③ 模块 1 — 项目骨架**:创建 `src/`(ui_analysis, ui_prediction)、`tests/`(test_app, test_health)、`app.py`(Streamlit 入口)、`requirements.txt`、`requirements-dev.txt`、`Dockerfile`、`.dockerignore`、`pyproject.toml`。
- [x] **Step ③ 模块 2 — CI/CD 配置**:编写 `.github/workflows/ci.yml`(ruff format + ruff check + pytest --cov + docker build) 与 `.github/workflows/cd.yml`(SSH → docker build → docker run → 健康检查,含端口回退)。
- [x] **Step ④ 本地 CI 自检**:ruff format --check ✅ / ruff check ✅ / pytest -m "not integration" 3 passed ✅ / coverage 100% ✅。
- [ ] **Step ⑤ 创建 PR**:push 分支 → `gh pr create` → 报 PR 链接 + CI 状态。**✋ AI 停,等人审核合并**。
- [ ] **Step ⑥ 验证 CD**:人类合并 main 后,AI 盯 CD 流水线,汇报端口 + 健康检查结果。

### 第二批:数据分析页面(对应 US-2)

- [ ] 从 `main` 切 `feature/2-analysis-page`
- [ ] 模块:实现 `src/data_loader.py` + `tests/test_data_loader.py`
- [ ] 模块:实现 `src/eda.py` + `tests/test_eda.py`
- [ ] 模块:实现 `src/ui_analysis.py`(Streamlit 数据分析页面)
- [ ] 本地自检 → PR → 等人合并

### 第三批:模型训练 + 在线预测(对应 US-3 + US-4)

- [ ] 从 `main` 切 `feature/3-model-and-predict`
- [ ] 模块:实现 `src/model_trainer.py` + `tests/test_model_trainer.py`
- [ ] 模块:实现 `src/predictor.py` + `tests/test_predictor.py`
- [ ] 模块:实现 `src/ui_prediction.py`(Streamlit 预测页面)
- [ ] 更新 `Dockerfile`(构建时训练模型)
- [ ] 本地自检(含模型 AUC 门禁) → PR → 等人合并

### 第四批:收尾与完整验证(对应 US-5)

- [ ] 从 `main` 切 `feature/5-docker-deploy`
- [ ] 端到端验证(本地 docker build + docker run → 两个页面 + 预测功能)
- [ ] 本地自检 → PR → 等人合并
- [ ] 最终 CD 验证:线上访问完整应用

### 持续事项

- [ ] 每次会话结束前更新本文件
- [ ] 每次 CI/CD 故障后将根因与修复写回本文件 GOTCHAS 区
- [ ] 新增目录前更新 `00-project-context.md` 目录地图

---

## 关键决策记录 (ADR)

| 日期 | 决策 | 理由 |
|---|---|---|
| 2026-08-02 | 选用 Streamlit 而非 Flask/FastAPI | 两个核心功能都是数据交互与表单预测,Streamlit 纯 Python 可快速构建 |
| 2026-08-02 | 模型文件不进 Git,在 Docker build 时训练 | 避免大文件污染仓库,pipeline 保证了预处理一致性 |
| 2026-08-02 | 数据文件 `data/` 进 Git | 公开学术数据集 ~3.6MB,可接受;无需额外下载脚本 |
| 2026-08-02 | AUC 门禁设为 0.75 | 银行营销数据基线 ~0.7,0.75 为合理目标 |
| 2026-08-02 | 容器端口 8888,主机端口回退 8888-8895 | 遵循标准模板设计的端口自愈机制 |
| 2026-08-02 | 健康检查使用 Streamlit 内置 `_stcore/health` | 与主服务同端口,无需单独维护 health server,简化 Dockerfile 与 CD 脚本 |

---

## 已知坑 (GOTCHAS)

- 暂无。将在首次 CI/CD 实际运行后记录。

---

## 里程碑 (DONE)

- [x] 2026-08-02:项目上下文 + 需求文档填写完成
- [x] 2026-08-02:仓库创建、Secrets 配置、feature 分支建立
- [x] 2026-08-02:模块 1(项目骨架)+ 模块 2(CI/CD)开发完成并本地 CI 全绿

> 反臃肿:里程碑超过 15 条时,把更早内容合并成一行摘要,保持本文件可快速阅读。
