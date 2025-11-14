def merge_interval(interval:list)->list:
    if len(interval) == 0:
        return[]
    merged:list = []
    interval.sort()
    merged.append(interval[0])
    for i in range(0,len(interval)):
        current_interval:list = interval[i]
        last_interval:list = merged[-1]
        if(current_interval[0] > last_interval[1]):
            merged.append(current_interval)
        else:
            last_interval[1] = max(last_interval[1],current_interval[1])
    return merged   

interval = [[1,3],[2,6],[8,10],[15,18]]
print(merge_interval(interval))

