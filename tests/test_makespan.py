from benchmark.cluster import cluster
from benchmark.dags import dags

from simulator import Simulator
from policy.makespan import MakespanPolicy


def main():

    simulator = Simulator(
        dags=dags,
        cluster=cluster,
        policy=MakespanPolicy(),
    )

    result = simulator.run()

    print("\n==========================")
    print("Makespan Policy")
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
    print("1. 长关键路径应优先推进")
    print("2. B / D / F 等长任务应尽早执行")
    print("3. dag-critical-large 应被重点调度")
    print("4. 所有 DAG 总完成时间应尽量最短")

    print("\nTotal Completion Time:")
    print(result["total_time"])


if __name__ == "__main__":
    main()