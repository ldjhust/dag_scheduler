# Benchmark Expected Behavior

统一资源：

- GPU = 8
- CPU = 64
- Memory = 256

---

# 1. Makespan Policy

目标：

- 所有 DAG 总完成时间最短

预期：

- 长关键路径优先
- 大 GPU 长任务优先
- dag-critical-large 会被重点推进

特点：

- 总完成时间最短
- GPU 利用率较高
- 小短任务可能等待

---

# 2. GPU Utilization Policy

目标：

- GPU 利用率最高

预期：

- 大 GPU 节点优先
- GPU 尽量持续占满
- O / B / D 等节点优先

特点：

- GPU 利用率最高
- 小任务等待增加
- 总完成时间不一定最优

---

# 3. Priority Policy

目标：

- 高优先级 DAG 更早完成

预期：

- dag-high-priority 优先调度
- G / H / I 更快完成

特点：

- 高优 DAG 延迟最低
- 低优 DAG 可能被延后

---

# 4. Avg Latency Policy

目标：

- 所有任务节点平均耗时最短

预期：

- 小短任务优先
- J/K/L/M/N 优先完成

特点：

- 平均等待时间最低
- 长任务可能被推迟

---

# 5. Critical Path Policy

目标：

- 关键路径尽快完成

预期：

- A -> B -> D -> F
  主路径被重点推进

特点：

- 长 DAG 不容易拖尾
- 非关键节点可能等待

与 Makespan 的区别：

- Makespan 更关注全局吞吐
- CriticalPath 更关注 DAG 主干推进

---

# 6. Fragmentation Policy

目标：

- 减少资源碎片

预期：

- 尽量保持大块 GPU 可用
- 避免 1 GPU 小任务打散资源
- O / R 更容易获得连续 GPU

特点：

- 大任务调度成功率更高
- GPU 利用率不一定最高