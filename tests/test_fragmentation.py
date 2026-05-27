from benchmark.cluster import cluster
from benchmark.dags import dags

from simulator import Simulator
from policy.fragmentation import FragmentationPolicy


def main():

    simulator = Simulator(
        dags=dags,
        cluster=cluster,
        policy=FragmentationPolicy(),
    )

    result = simulator.run()

    print("\n==========================")
    print("Fragmentation Policy")
    print("==========================")

    for dag_id, dag_result in result["dags"].items():

        print(f"\n[{dag_id}]")

        for node_id, node_result in dag_result.items():

            print(
                f"{node_id} | "
                f"start={node_result['start_time']} | "
                f"end={node_result['end_time']} | "
                f"gpu={node_result['gpu']}"
            )

    print("\nExpected:")
    print("1. 大 GPU 节点应更容易获得连续资源")
    print("2. GPU 资源碎片应减少")
    print("3. 小 GPU 任务可能被延后")

    print("\nTotal Completion Time:")
    print(result["total_time"])


if __name__ == "__main__":
    main()