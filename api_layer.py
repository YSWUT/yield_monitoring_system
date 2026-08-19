from data_layer import get_all_yield_data, get_yield_by_machine
from logic_layer import find_anomalies, rank_machines_by_yield


def api_get_anomalies_by_machine(machine, threshold):   #threshold 不給預設值
    """組合 get_yield_by_machine + find_anomalies"""
    data = get_yield_by_machine(machine)
    anomalies = find_anomalies(data, threshold)
    return anomalies


def yield_rank_report(threshold): #threshold 不給預設值
    """組合 get_all_yield_data + rank_machines_by_yield，
    並標註每台機台是否曾出現異常批次"""
    data = get_all_yield_data()
    ranked = rank_machines_by_yield(data)

    anomaly_machines = set()
    for row in find_anomalies(data, threshold):
        anomaly_machines.add(row[1])     #因應data 格式調整

    report = []
    for machine, avg_yield in ranked:
        report.append({
            "machine": machine,
            "avg_yield": avg_yield,
            "has_anomaly": machine in anomaly_machines
        })

    return report
