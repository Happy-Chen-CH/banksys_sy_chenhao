# PROGRESS · banksys_sy_chenhao 〔本项目活记忆 · 状态机〕

> **作用**:这是项目的"存档点"。任意 AI、任意重启会话,读它即可知道当前做到哪、下一步做什么、踩过什么坑。
> **更新时机**:每完成一个有意义步骤、每次会话结束前。
> **格式要求**:时间倒序,最新在上;短、准、可接力。

---

## 当前状态 (最后更新: 2026-08-02 · by AI)

- **阶段**:`初始化 — 六步流程第①步待确认`
- **上一步完成**:已填写 `00-project-context.md`、`01-requirements.md`,已初始化本 PROGRESS.md。
- **下一步 (TODO 第一条)**:将 `standards-template/` 复制为 `standards/`,然后确认需求文档与项目上下文无误。
- **阻塞项**:无

---

## 待办清单 (TODO,按优先级)

### 第一批:项目初始化(对应 US-1,走通六步流程)

- [ ] **Step ① 建仓**:将 `standards-template/` 复制为 `standards/`;用 `gh` 创建 GitHub 仓库 `banksys_sy_chenhao`(开源);推送 `main` 最小引导提交(.gitignore/README)。**✋ 提示人类配置 GitHub Secrets(SSH_PRIVATE_KEY/SSH_HOST/SSH_USER)**。
- [ ] **Step ② 开分支**:从 `main` 切出 `feature/1-project-init`,初始化项目工程骨架。
- [ ] **Step ③ 模块 1 — 项目骨架**:创建 `src/`、`tests/`、`app.py`(含 `/healthz`)、`requirements.txt`、`requirements-dev.txt`、`Dockerfile`、`.github/workflows/ci.yml`、`.github/workflows/cd.yml`、`.gitignore`。每模块完成后更新本文件并汇报。
- [ ] **Step ③ 模块 2 — CI/CD 配置**:编写 `.github/workflows/ci.yml`(ruff+pytest+cov+docker build) 与 `.github/workflows/cd.yml`(SSH→deploy→health check)。
- [ ] **Step ④ 本地 CI 自检**:AI 执行 `ruff format --check .` + `ruff check .` + `pytest --cov --cov-fail-under=80`,全绿。
- [ ] **Step ⑤ 创建 PR**:push 分支 → `gh pr create` → 报 PR 链接 + CI 状态。**✋ AI 停,等人审核合并**。
- [ ] **Step ⑥ 验证 CD**:人类合并 main 后,AI 盯 CD 流水线,汇报端口 + 健康检查结果。

### 第二批:数据分析页面(对应 US-2)

- [ ] 从 `main` 切 `feature/2-analysis-page`
- [ ] 模块:实现 `src/data_loader.py` + `tests/test_data_loader.py`
- [ ] 模块:实现 `src/eda.py` + `tests/test_eda.py`
- [ ] 模块:实现 `src/ui_analysis.py`(Streamlit 数据分析页面)
- [ ] 模块:集成到 `app.py` 多页面导航
- [ ] 本地自检 → PR → 等人合并

### 第三批:模型训练 + 在线预测(对应 US-3 + US-4)

- [ ] 从 `main` 切 `feature/3-model-and-predict`
- [ ] 模块:实现 `src/model_trainer.py` + `tests/test_model_trainer.py`
- [ ] 模块:实现 `src/predictor.py` + `tests/test_predictor.py`
- [ ] 模块:实现 `src/ui_prediction.py`(Streamlit 预测页面)
- [ ] 模块:更新 `Dockerfile`(构建时训练模型)
- [ ] 本地自检(含模型 AUC 门禁) → PR → 等人合并

### 第四批:收尾与完整验证(对应 US-5)

- [ ] 从 `main` 切 `feature/5-docker-deploy`
- [ ] 模块:完善 Dockerfile + `.dockerignore`
- [ ] 模块:端到端验证(本地 docker build + docker run → 两个页面 + 预测功能)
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
| 2026-08-02 | 选用 Streamlit 而非 Flask/FastAPI | 两个核心功能都是数据交互与表单预测,Streamlit 纯 Python 即可快速构建,无需前后端分离 |
| 2026-08-02 | 模型文件不进 Git,在 Docker build 时训练 | 避免大文件污染仓库,pipeline 保证了预处理一致性 |
| 2026-08-02 | 数据文件 `data/` 进 Git | 公开学术数据集 ~3.6MB,可接受;无需额外下载脚本 |
| 2026-08-02 | AUC 门禁设为 0.75 | 银行营销数据基线 ~0.7,0.75 为合理目标;后续可调高 |
| 2026-08-02 | 容器端口 8888,主机端口回退 8888-8895 | 遵循标准模板设计的端口自愈机制 |

---

## 已知坑 (GOTCHAS)

- 暂无。将在首次 CI/CD 实际运行后记录。

---

## 里程碑 (DONE)

- [ ] 暂无已完成里程碑。

> 反臃肿:里程碑超过 15 条时,把更早内容合并成一行摘要,保持本文件可快速阅读。
