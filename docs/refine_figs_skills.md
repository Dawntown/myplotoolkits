# `refine-figs` Skills 索引

本页记录从 `/home/xiaocheng/projects/refine-figs/` 盘点出的 skills。只记录类别、用途和安装方法，不复制 skill 文件。状态以该项目当前文件为准（盘点日期：2026-09-25）。

## 1. 科学绘图与图件审查

| Skill | 用途/触发条件 | 安装方法 |
|---|---|---|
| `figure-style` | 每个科学图或 panel 的数据保真、标签、尺度、颜色语义、最终尺寸和渲染 QA；`refine-figs` 的 ICLR 矩阵图明确使用它。 | 安装 Claude Science skills 包；运行时按需读取 `figure-style/SKILL.md`。纯 skill 模式无需 API key。 |
| `figure-composer` | 根据 claim 和数据设计多 panel 图、预览组合和 panel review；当前 brief 明确认为 native Seaborn/Matplotlib 布局已足够，因此未触发。 | 同上；仅在需要组合/重排多 panel 图时加载。其 helpers 需要 `pip install pillow matplotlib`。 |
| `paper-narrative` | whole-paper figure planning/revision，连接稿件、摘要和 figure deck；当前项目仅做图件级任务，未触发。 | 安装 Claude Science skills 包后按需加载。 |
| `pdf-explore` | 检查参考 PDF/草稿中的页面、图、caption 和局部裁剪；当前 figure brief 未触发。 | 安装 Claude Science skills 包后按需加载。 |
| `visualize:visualize` | 对设计方案、参数变化或机制做交互式比较；静态投稿图仍使用普通绘图工具。 | 安装 Codex bundled `visualize` skill；在支持该 skill 的 agent 中按需调用。 |
| `imagegen` | 只用于概念性 bitmap 插图、封面或 graphical abstract；不能修改定量结果。当前项目未触发。 | 安装 Codex bundled `imagegen` skill；按需调用。 |
| `algorithmic-art` | 生成式艺术或科学主题背景；不是结果图默认路径，当前项目未触发。 | 安装 Claude Science skills 包后按需加载。 |

项目路由证据：`.trellis/spec/frontend/skill-routing.md`；使用记录：`yuyao_2027_iclr/comfort/figure_brief.md`。

## 2. 颜色系统与调色板

| Skill | 用途/触发条件 | 安装方法 |
|---|---|---|
| `better-colors` | 建立颜色系统、色阶、语义 token、格式转换、对比度检查和渐变插值；用于颜色语义审查。 | `npx skills add jakubkrehel/skills --skill better-colors` |
| `color-palette` | 从一个品牌色生成 50--950 色阶、语义 token、dark mode、Tailwind v4 输出和 WCAG 对比度检查。 | `npx skills add jezweb/claude-skills --skill color-palette` |
| `color-palette-extractor` | 从图像、网页或设计稿提取主色，生成互补方案，并导出 HEX/RGB/HSL/Tailwind/CSS variables。 | `npx skills add onewave-ai/claude-skills --skill color-palette-extractor` |

三项外部 skill 的锁定来源和 hash 见 `refine-figs/skills-lock.json`。它们在 `.agents/skills/`、`.claude/skills/` 中均有平台副本；这里不复制这些文件。

## 3. Trellis 工作流与项目规范

这些 skills 是 `refine-figs` 的本地 Trellis 工作流组件，负责任务生命周期和规范注入，不是绘图算法：

| Skill | 用途/触发条件 | 安装方法 |
|---|---|---|
| `trellis-start` | 开始/恢复会话，读取 workflow、规范、活动任务并分类请求。 | 通过 Trellis 初始化/更新项目：`trellis init` 或 `trellis update`；由项目 `.agents/skills/` 等目录提供。 |
| `trellis-before-dev` | 编码前发现并注入 `.trellis/spec/` 指南。 | 同上。 |
| `trellis-brainstorm` | 需求不清或任务复杂时创建 PRD、研究技术选择并收敛 MVP。 | 同上。 |
| `trellis-check` | 代码/规范/测试质量检查；可自修复机械问题。 | 同上；在 Codex 中也配置为 `.codex/agents/trellis-check.toml`。 |
| `trellis-implement` agent | 按 PRD、design、implement 和 spec 实现任务；禁止自行 spawn 同类 agent。 | 由 Trellis 的 agent 模板安装；不是可单独调用的 skill。 |
| `trellis-research` agent | 检索代码/技术方案，并把研究结果写到当前任务 `research/`。 | 由 Trellis 的 agent 模板安装；不是可单独调用的 skill。 |
| `trellis-channel` | 多 agent 协作、进度检查、review 和 channel 日志。 | 同上。 |
| `trellis-continue` / `trellis-finish-work` | 恢复当前任务；完成质量门禁、归档和 session journal。 | 同上。 |
| `trellis-update-spec` / `trellis-break-loop` | 将新约定或 bug 根因沉淀到 spec，避免重复问题。 | 同上。 |
| `trellis-meta` / `trellis-spec-bootstrap` / `trellis-session-insight` | 定制 Trellis、生成/刷新 spec，以及检索历史会话。 | 同上。 |

agent 配置证据：`refine-figs/.codex/agents/`、`.claude/agents/`；本地 skill 证据：`refine-figs/.agents/skills/`。

## 4. 已安装但本次图件未直接触发的支持包

`refine-figs/.codex/skills/` 还包含以下包。它们属于环境中已安装的能力，不能从 figure brief 或 agent 配置推断为本次图件实际使用，因此单独列出：

| 包/类别 | 用途 | 安装方法 |
|---|---|---|
| `claude-science` | 一组纯 skill 科研工具；包括上面的绘图、PDF、论文叙事，以及蛋白结构/模型、文献研究等条目。纯 skill 模式不需要 `host`、API key 或专用运行时；有 helper 时按该 skill 的 `kernel.py` 加载。 | 安装 Claude Science skill bundle；具体单项按 bundle 的 manifest/registry 安装。 |
| `air.research-manager` | 任务结束时记录研究 provenance、决策、实验、死路和取舍到 `ara/`。 | 安装本地 Codex skill bundle；仅作为 session epilogue 使用。 |
| `cs.compute-env-setup` | 配置远程 SSH、Slurm、容器、Modal/GCP/RunPod 等计算环境。 | 安装本地 Codex skill bundle；按 provider 需要额外配置。 |
| `cs.learn` | 教学/学习模式，根据用户困惑逐步解释。 | 安装本地 Codex skill bundle。 |
| `ns.nature-experiment-log` | 将实验图像、语音和文字整理为带 YAML frontmatter 的实验日志；可选 Feishu/Obsidian。 | 安装本地 Codex skill bundle；外部集成另需相应 CLI/权限。 |
| `ns.nature-shared` | Nature 系列 skills 的共享依赖，不是独立工作流。 | 随 Nature skills bundle 安装；不能单独作为用户 workflow 触发。 |
| `qiushi-skill` | 一组通用思考/工作流 skills；当前图件任务没有证据表明实际调用。 | 安装对应本地 Codex bundle。 |

## 安装与使用约定

1. 外部第三方 skill 优先使用 `npx skills add <owner>/<repo> --skill <name>`，并把版本/hash 锁在项目的 `skills-lock.json`。
2. Trellis 和本地 Codex bundle 通过项目初始化/更新或 bundle 安装获得；不要手工复制单个 `SKILL.md` 到本项目。
3. 使用 Claude Science 的纯 skill 时，先读取目标 skill，再按需执行其 `kernel.py`；普通本地绘图通常只需 Python 环境和项目自身的 `myplotoolkits`。
4. `figure-style` 是科学结果图的默认入口；是否追加 `figure-composer`、`paper-narrative`、`pdf-explore` 等，按任务范围决定，并在 figure brief 记录。

## References

- `/home/xiaocheng/projects/refine-figs/skills-lock.json`
- `/home/xiaocheng/projects/refine-figs/AGENTS.md`
- `/home/xiaocheng/projects/refine-figs/.trellis/spec/frontend/skill-routing.md`
- `/home/xiaocheng/projects/refine-figs/yuyao_2027_iclr/comfort/figure_brief.md`
- `/home/xiaocheng/projects/refine-figs/.codex/skills/claude-science/PORTABILITY.md`
