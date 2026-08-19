'''
def calc_average_yield(data):
    """data: list of (machine, date, yield_rate) tuples"""
    if not data:
        return None
    total = sum(row[2] for row in data)
    return total / len(data)
'''


def calc_average_yield(data):
    """data: list of (lot_id, machine, yield_rate, date) tuples"""  ###更改
    if not data:
        return None
    #total = sum(row[2] for row in data)
    total=0
    count=0
    abnormal_list=[]
    for row in data:
        if row[2] is not None:    #if row[2]: (提示：0、""、[]、None 在 Python 的布林判斷裡都算「falsy」)
            total+=row[2]
            count+=1
    if count==0:
        return None                #'no data is normal'
    else:
        return total/count   # ,abnormal_list #不確定可不可以return 兩個 type 不同的

def find_anomalies(data, threshold):    #threshold之後再定義, 而且是% 數值
    """回傳良率低於 threshold 的批次"""
    anomalies = []
    for row in data:
        lot_id, machine, yield_rate, date = row  #修改data格式, 加入lot_id
        if yield_rate is not None and yield_rate < threshold:   #考慮yield_rate 不是None
            anomalies.append(row)
    return anomalies


def group_and_sort_by_machine(data):
    """依機台分組，並依日期排序"""
    grouped = {}
    for row in data:
        lot_id, machine, yield_rate, date = row  #修改data格式, 加入lot_id
        if machine not in grouped:
            grouped[machine] = []
        grouped[machine].append(row)

    for machine in grouped:
        grouped[machine].sort(key=lambda r: r[3])  # 依date排序 ## 更改date 位置:r[3]

    return grouped


def rank_machines_by_yield(data):
    """依機台平均良率排名，回傳 [(machine, avg_yield), ...] 由高到低"""
    grouped = {}
    for row in data:
        machine = row[1]  #更改data 格式
        if machine not in grouped:
            grouped[machine] = []
        grouped[machine].append(row)

    machine_avgs = {}
    for machine, rows in grouped.items():
        machine_avgs[machine] = calc_average_yield(rows)

    ranked = sorted(machine_avgs.items(), key=lambda item: item[1], reverse=True)
    return ranked


def calc_moving_average(data, window=3):
    """依機台分組後，計算各機台良率的移動平均"""
    grouped = group_and_sort_by_machine(data)
    result = {}

    for machine, rows in grouped.items():
        yields = [r[2] for r in rows]
        moving_avgs = []
        for i in range(len(yields)):
            if i < window - 1:
                moving_avgs.append(None)
            else:
                window_slice = yields[i - window + 1: i + 1]
                moving_avgs.append(sum(window_slice) / window)
        result[machine] = moving_avgs

    return result

def find_missing_data(data):  #這邊data 是 (lot_id, machine, yield_rate, date) 的list
    missing_item=[] # 回傳 lotid
    for raw in data:
        if raw[2] is None:
            missing_item.append((raw[0]))
    return missing_item
            
            
         