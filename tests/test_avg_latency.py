from benchmark.cluster import cluster
from benchmark.dags import dags

from simulator import Simulator
from policy.avg_latency import AvgLatencyPolicy


def main():

    simulator = Simulator(
        dags=dags,
        cluster=cluster,
        policy=AvgLatencyPolicy(),
    )

    result = simulator.run()

    print("\n==========================")
    print("Avg Latency Policy")
    print("==========================")

    for dag_id, dag_result in result["dags"].items():

        print(f"\n[{dag_id}]")

        for node_id, node_result in dag_result.items():

            print(
                f"{node_id} | "
                f"start={node_result['start_time']} | "
                f"end={node_result['end_time']} | "
                f"duration={node_result['duration']}"
            )

    print("\nExpected:")
    print("1. J/K/L/M/N 等短任务应优先完成")
    print("2. 平均等待时间应更低")
    print("3. 长任务可能被明显推迟")

    print("\nTotal Completion Time:")
    print(result["total_time"])


if __name__ == "__main__":
    main()