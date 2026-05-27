## 项目介绍

此项目是一个基于 Python3 实现的 DAG Workflow 调度器模拟框架。

**项目背景：**

假设 Kubernetes 集群拥有：

- M 张 GPU
- N 颗 CPU
- P Memory

现在有 K 个 DAG Pipeline 一次性提交。

已知：

- 每个 DAG 节点的资源需求
  - GPU
  - CPU
  - Memory
- 每个节点的执行耗时
- DAG 节点之间的依赖关系
- DAG 优先级

**项目目标：**

在相同集群资源、相同 DAG 集合下，设计不同的最优化调度策略，对比不同调度目标下的资源调度行为。

## 最优化调度目标

此项目总结以下六个最优化调度目标，分别设计实现对应的最优调度策略（[点击查看详细方案设计](DAG任务最优化调度方案.md)）。

| 调度策略             | 调度目标                | 核心诉求             | 适合业务场景               |
| -------------------- | ----------------------- | -------------------- | -------------------------- |
| MakespanPolicy       | 所有 DAG 总完成时间最短 | 最大化整体吞吐       | 离线批处理、大规模数据计算 |
| GPUUtilizationPolicy | GPU 利用率最大          | GPU 尽量持续占满     | GPU 成本昂贵场景           |
| PriorityPolicy       | 高优 DAG 最先完成       | 高优任务优先抢占资源 | 在线推理、紧急任务         |
| AvgLatencyPolicy     | 平均节点耗时最短        | 小任务快速完成       | 高频短任务场景             |
| CriticalPathPolicy   | DAG 关键路径最快完成    | 优先推进 DAG 主干    | 长链路 Pipeline            |
| FragmentationPolicy  | 资源碎片最少            | 保持连续资源可用     | 大 GPU 训练任务            |

## 项目关键目录结构

* benchmark 目录存放统一的基准测试集，所有的测试用例同基于这一套基准测试集进行评测，确保最终评测报告只有 **调度策略** 一个变量
* policy 目录存放各个最优调度策略的代码实现
* tests 目录存放各个调度策略的测试代码

## 运行环境

推荐：

Python >= 3.10

无需第三方依赖。

## 运行测试代码

1. 克隆仓库到本地，进入项目根目录
2. 按需执行 `test` 目录下的各个测试文件

***备注:*** 需要确保当前项目根目录在 `PYTHONPATH` 环境变量中，这样才能正常执行测试代码，参考如下：

* Windows (CMD)
```cmd
set PYTHONPATH=. & python tests\test_makespan.py
```

* Linux / macOS
```bash
export PYTHONPATH=. && python tests/test_makespan.py
```

## Benchmark 评测报告

[点击查看 Benchmark 评测报告](评测报告.md)
