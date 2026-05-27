from benchmark.cluster import cluster
from benchmark.dags import dags

from simulator import Simulator
from policy.gpu_util import GPUUtilizationPolicy


def main():

    simulator = Simulator(
        dags=dags,
        cluster=cluster,
        policy=GPUUtilizationPolicy(),
    )

    result = simulator.run()

    print("\n==========================")
    print("GPU Utilization Policy")
    print("==========================")

    for dag_id, dag_result in result["dags"].items():

        print(f"\n[{dag_id}]")

        for node_id, node_result in dag_result.items():

            print(
                f"{node_id} | "
                f"start={node_result['start_time']} | "
                f"end={node_result['end_time']} | "
                f"duration={node_result['duration']} | "
                f"gpu={node_result['gpu']}"
            )

    print("\nExpected:")
    print("1. 大 GPU 节点优先")
    print("2. O / B / D 等节点应更早执行")
    print("3. GPU 应尽量持续占满")
    print("4. 小 GPU 短任务可能被延后")
    print("5. GPU 利用率优先于总完成时间")

    print("\nTotal Completion Time:")
    print(result["total_time"])


if __name__ == "__main__":
    main()