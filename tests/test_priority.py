from benchmark.cluster import cluster
from benchmark.dags import dags

from simulator import Simulator
from policy.priority import PriorityPolicy


def main():

    simulator = Simulator(
        dags=dags,
        cluster=cluster,
        policy=PriorityPolicy(),
    )

    result = simulator.run()

    print("\n==========================")
    print("Priority Policy")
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
    print("1. dag-high-priority 应明显更早完成")
    print("2. 高优 DAG 应优先获取 GPU")
    print("3. 低优 DAG 可能被延后")

    print("\nTotal Completion Time:")
    print(result["total_time"])


if __name__ == "__main__":
    main()