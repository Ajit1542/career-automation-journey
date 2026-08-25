import psutil

def cpu_usage(interval=1):
    c_usage = psutil.cpu_percent(interval)
    return c_usage

def memory_usage():
    m_usage = psutil.virtual_memory()
    return m_usage.percent

def disk_usage():
    drives = ['C:\\','D:\\']
    result = {}
    for drive in drives:
        try :
            d_usage =  psutil.disk_usage(drive)
            result[drive] = d_usage.percent
        except FileNotFoundError:
            result[drive] = "NOT FOUND"

    return result

def status():
    cpu = cpu_usage()
    memory = memory_usage()
    staus = ""

    if cpu > 75 and memory > 75 :
        staus = "CRITICAL"
    else:
        staus = "HEALTHY"

    return staus

def main():
    print("="*60)
    print("SYSTEM HEALTH MONITOR")
    print("="*60)
    print("\n")
    print(f"CPU USAGE : {cpu_usage()} %")
    print(f"MEMORY USAGE : {memory_usage()} %")
    print(f"DISK USAGE : {disk_usage()} %")
    print("\n")
    print(f"OVERALL STATUS : {status()} ")

if __name__ == "__main__":
    main()
