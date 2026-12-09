# my-agent-skills

可复用的 Agent Skills。每个技能以 `SKILL.md` 为入口，配有按需读取的参考资料和可复跑的测试任务。

| 技能 | 用途 | 入口 |
| --- | --- | --- |
| motivated-ui | 基于用户任务、真实状态与项目设计系统，设计、审查和改进 UI，减少无目的的视觉噪音 | [SKILL.md](skills/motivated-ui/SKILL.md) |

## motivated-ui

适用于新页面设计、现有界面审查、前端局部改进，以及“减少 AI 感”的请求。支持代码、运行中的界面、截图和设计简报；结论强度随证据调整。

核心流程：确认用户任务 → 检查项目约束与证据 → 决定保留、修改、移除或待验证 → 按请求设计或审查 → 验证并交付。

它保留有目的的品牌表达与必要信息，不把紫色、卡片、动画、图标或状态标签本身判为错误。明确区分仅审查与实施修改，也不会把截图观察包装成实际浏览器测试。

## 安装

将 `skills/motivated-ui` 整个目录复制到目标项目的技能目录中，保持参考资料的相对路径不变。例如，已使用 `.agents/skills` 的项目：

```sh
git clone https://github.com/sungithubid/my-agent-skills.git
mkdir -p /path/to/project/.agents/skills
cp -R my-agent-skills/skills/motivated-ui /path/to/project/.agents/skills/
```

如果宿主使用其他技能目录，请按其约定放置；也可以直接让 Agent 读取本仓库的 `SKILL.md`。技能不需要额外运行时依赖。执行界面验证时，使用目标项目已有的构建、测试和浏览器工具。

## 使用示例

```text
使用 motivated-ui 审查订单管理页，只输出有证据的发现，不修改代码。

使用 motivated-ui 改进上传表单。沿用现有设计系统，验证上传失败后可以重试。

使用 motivated-ui 设计音乐节购票页，保留品牌紫色渐变和活泼插画。

使用 motivated-ui 分析这张截图；区分可见问题和需要运行环境才能确认的内容。
```

## 验证

```sh
python3 scripts/validate_skills.py
```

该命令只检查仓库结构、文档链接与测试数据，不评价 UI 美观程度。行为评估任务见 [evals.json](skills/motivated-ui/evals/evals.json)，方法与结果见 [评估说明](docs/evaluation.md)。

## 设计依据与许可

可行性与取舍见 [feasibility.md](docs/feasibility.md)。技能受 birep 的 [LLM UI Smells & How to Avoid Them](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) 启发；本项目独立编写执行流程，未收录原文或私人聊天。归属与适用边界见 [sources.md](skills/motivated-ui/references/sources.md)。本仓库原创内容使用 [MIT License](LICENSE)。
