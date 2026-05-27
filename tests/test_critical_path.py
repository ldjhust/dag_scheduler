from benchmark.cluster import cluster
from benchmark.dags import dags

from simulator import Simulator
from policy.critical_path import CriticalPathPolicy


def main():

    simulator = Simulator(
        dags=dags,
        cluster=cluster,
        policy=CriticalPathPolicy(),
    )

    result = simulator.run()

    print("\n==========================")
    print("Critical Path Policy")
    print("==========================")

    for dag_id, dag_result in result["dags"].items():

        print(f"\n[{dag_id}]")

        for node_id, node_result in dag_result.items():

            print(
                f"{node_id} | "
                f"start={node_result['start_time']} | "
                f"end={node_result['end_time']}"
            )

    print("\nExpected:")
    print("1. A -> B -> D -> F 主路径应优先推进")
    print("2. 非关键路径节点可能等待")
    print("3. dag-critical-large 应更早完成")

    print("\nTotal Completion Time:")
    print(result["total_time"])


if __name__ == "__main__":
    main()