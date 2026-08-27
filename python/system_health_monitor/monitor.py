import psutil

def cpu_usage(interval=1):
    c_usage = psutil.cpu_percent(interval=interval)
    return c_usage

def memory_usage():
    m_usage = psutil.virtual_memory()
    # m_usage = 90
    # return m_usage
    return m_usage.percent

def disk_usage():
    
    result = {}
    for partition in psutil.disk_partitions():
        try :
            usage =  psutil.disk_usage(partition.mountpoint)
            result[partition.mountpoint] = usage.percent
        except (PermissionError,FileNotFoundError):
            continue

    return result



def main():
    c_usage = cpu_usage()
    m_usage = memory_usage()
    d_usage = disk_usage()
    d_usage_percentage = d_usage.values() 
    status = ""
    # 1. CRITICAL: Check if ANY metric breaks the 90% threshold (Evaluated first)
    if c_usage > 90 or m_usage > 90 or any(pct > 90 for pct in d_usage_percentage):
        status = "CRITICAL"
        
    # 2. WARNING: Check if ANY metric is between 75% and 90%
    elif (75 < c_usage <= 90) or (75 < m_usage <= 90) or any(75 < pct <= 90 for pct in d_usage_percentage):
        status = "WARNING"
        
    # 3. HEALTHY: If nothing is elevated, the system is clear
    else:
        status = "HEALTHY"

    print("="*60)
    print("SYSTEM HEALTH MONITOR")
    print("="*60)
    print("\n")
    print(f"CPU USAGE : {c_usage} %")
    print(f"MEMORY USAGE : {m_usage} %")
    print(f"DISK USAGE : {d_usage} ")
    print("\n")
    print(f"STATUS : {status}")
    

    

if __name__ == "__main__":
    main()
