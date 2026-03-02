import matplotlib.pyplot as plt # type: ignore

class LinkParameters:
    WAN_CAPACITY_Mbps = 50.0
    WAN_DELAY_ms = 10.0

    INTER_BRANCH_CAPACITY_Mbps = 20.0
    INTER_BRANCH_DELAY_ms = 5.0

    LAN_CAPACITY_Mbps = 1000.0
    LAN_DELAY_ms = 0.5


NETWORK_PATHS = {
    "KHI PC to Cloud Server": {
        "description": "KHI LAN -> WAN Link -> Cloud LAN",
        "hops": [
            {"type": "LAN", "capacity": LinkParameters.LAN_CAPACITY_Mbps, "delay": LinkParameters.LAN_DELAY_ms},
            {"type": "WAN", "capacity": LinkParameters.WAN_CAPACITY_Mbps, "delay": LinkParameters.WAN_DELAY_ms},
            {"type": "LAN", "capacity": LinkParameters.LAN_CAPACITY_Mbps, "delay": LinkParameters.LAN_DELAY_ms},
        ]
    },
    "KHI PC to ISB PC": {
        "description": "KHI LAN -> Inter-Branch Link -> ISB LAN",
        "hops": [
            {"type": "LAN", "capacity": LinkParameters.LAN_CAPACITY_Mbps, "delay": LinkParameters.LAN_DELAY_ms},
            {"type": "INTER_BRANCH", "capacity": LinkParameters.INTER_BRANCH_CAPACITY_Mbps, "delay": LinkParameters.INTER_BRANCH_DELAY_ms},
            {"type": "LAN", "capacity": LinkParameters.LAN_CAPACITY_Mbps, "delay": LinkParameters.LAN_DELAY_ms},
        ]
    },
    "KHI PC to LHR PC": {
        "description": "KHI LAN -> KHI-ISB -> ISB-LHR -> LHR LAN",
        "hops": [
            {"type": "LAN", "capacity": LinkParameters.LAN_CAPACITY_Mbps, "delay": LinkParameters.LAN_DELAY_ms},
            {"type": "INTER_BRANCH", "capacity": LinkParameters.INTER_BRANCH_CAPACITY_Mbps, "delay": LinkParameters.INTER_BRANCH_DELAY_ms},
            {"type": "INTER_BRANCH", "capacity": LinkParameters.INTER_BRANCH_CAPACITY_Mbps, "delay": LinkParameters.INTER_BRANCH_DELAY_ms},
            {"type": "LAN", "capacity": LinkParameters.LAN_CAPACITY_Mbps, "delay": LinkParameters.LAN_DELAY_ms},
        ]
    },
    "LHR PC to Cloud Server": {
        "description": "LHR LAN -> LHR-ISB -> ISB-KHI -> WAN Link -> Cloud LAN",
        "hops": [
            {"type": "LAN", "capacity": LinkParameters.LAN_CAPACITY_Mbps, "delay": LinkParameters.LAN_DELAY_ms},
            {"type": "INTER_BRANCH", "capacity": LinkParameters.INTER_BRANCH_CAPACITY_Mbps, "delay": LinkParameters.INTER_BRANCH_DELAY_ms},
            {"type": "INTER_BRANCH", "capacity": LinkParameters.INTER_BRANCH_CAPACITY_Mbps, "delay": LinkParameters.INTER_BRANCH_DELAY_ms},
            {"type": "WAN", "capacity": LinkParameters.WAN_CAPACITY_Mbps, "delay": LinkParameters.WAN_DELAY_ms},
            {"type": "LAN", "capacity": LinkParameters.LAN_CAPACITY_Mbps, "delay": LinkParameters.LAN_DELAY_ms},
        ]
    },
}


def calculate_performance(paths):
    results = {}
    for name, path_data in paths.items():
        total_latency = 0.0
        min_throughput = float('inf')

        for hop in path_data["hops"]:
            total_latency += hop["delay"]
            min_throughput = min(min_throughput, hop["capacity"])

        results[name] = {
            "latency": total_latency,
            "throughput": min_throughput,
            "description": path_data["description"]
        }
    return results

def create_visualization(results):
    paths = list(results.keys())
    latencies = [results[p]["latency"] for p in paths]
    throughputs = [results[p]["throughput"] for p in paths]
    
    labels = [p.replace(" ", "\n").replace("to", "->") for p in paths]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    fig.suptitle('NexusCloud Network Performance Analysis (Latency vs. Throughput)', fontsize=16)

    bars1 = ax1.bar(labels, latencies, color='#3b82f6', width=0.6)
    ax1.set_title('End-to-End Latency', fontsize=14, color='#1e3a8a')
    ax1.set_ylabel('Latency (ms)', fontsize=12)
    ax1.set_xlabel('Network Path', fontsize=12)
    ax1.grid(axis='y', linestyle='--', alpha=0.7)
    
    for bar in bars1:
        yval = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, yval + 0.5, f'{yval:.1f}', ha='center', va='bottom', fontsize=10)
        
    bars2 = ax2.bar(labels, throughputs, color='#10b981', width=0.6)
    ax2.set_title('Maximum Theoretical Throughput (Bottleneck)', fontsize=14, color='#065f46')
    ax2.set_ylabel('Throughput (Mbps)', fontsize=12)
    ax2.set_xlabel('Network Path', fontsize=12)
    ax2.grid(axis='y', linestyle='--', alpha=0.7)

    for bar in bars2:
        yval = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2, yval + 1, f'{yval:.1f}', ha='center', va='bottom', fontsize=10)
    
    print("--- Network Performance Calculation Results ---")
    print(f"{'Path':<30} | {'Description':<50} | {'Latency (ms)':<15} | {'Throughput (Mbps)':<20}")
    print("-" * 120)
    for path, data in results.items():
        print(f"{path:<30} | {data['description']:<50} | {data['latency']:<15.1f} | {data['throughput']:<20.1f}")
        
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.show()


if __name__ == "__main__":
    performance_results = calculate_performance(NETWORK_PATHS)
    create_visualization(performance_results)
    
    print("\n*Visualization generated using matplotlib. Close the plot window to finish execution.*")