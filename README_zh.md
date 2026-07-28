# slime-ecommerce-agent-r1

这是一个面向企业电商 Agent RL 后训练的脱敏教学示例。

它遵循 slime 的 Search-R1 改造范式：

- 自定义多轮 rollout / generate
- 自定义 reward 计算
- 使用合成工具调用和 mock 环境状态
- 通过 `loss_mask` 区分可训练 token 和工具观察 token

本仓库不代表任何内部 Hermes Agent 实现。所有业务数据、任务与工具返回值都经过了合成与脱敏处理。

## 仓库结构

- `ecommerce_agent_r1/` — 仓库本地示例包
- `data/` — 合成数据与 mock 业务状态
- `scripts/` — rollout / 调试 / 训练脚本
- `configs/` — 配置模板
- `third_party/slime/` — 上游 slime 子模块

## 快速开始

先跑离线调试路径：

```bash
bash scripts/rollout_only_debug.sh
```

这会在本地执行一条合成轨迹，并打印 reward 与轨迹摘要。

## 与 slime 的集成点

训练入口是：

- `ecommerce_agent_r1.generate.generate`
- `ecommerce_agent_r1.reward.reward_func`

它们会通过 slime 的 `--custom-generate-function-path` 和 `--custom-rm-path` 接入。

## 训练模板

训练脚本模板在：

- `scripts/run_hermes_agent_r1.sh`

它沿用了 Search-R1 的脚本组织方式，但业务逻辑保持在本仓库本地实现。

## 安全边界

本项目只使用虚构 SKU、虚构采购单和 mock 工具输出。请参阅 `docs/synthetic-data-policy.md`。
