# Cross-Platform System Health Monitor

A lightweight, cross-platform Python script that monitors real-time CPU utilization, virtual memory consumption, and disk space usage across all mounted storage drives. It automatically evaluates system health thresholds and provides clear `HEALTHY`, `WARNING`, or `CRITICAL` status alerts.

## Features

- **Cross-Platform Compatibility:** Dynamic path detection works out-of-the-box on Windows, macOS, and Linux systems.
- **Multi-Drive Scanning:** Automatically discovers all connected hard drives and partitions (e.g., `C:\` and `D:\` on Windows) without hardcoding paths.
- **Smart System Fail-Safes:** Includes robust error handling to safely skip protected system directories or empty physical disc drives (like unmounted CD-ROMs) that typically crash system monitoring utilities.
- **Cascading Alert Logic:** Evaluates statuses from highest threat level to lowest using optimal logical routing.

## System Health Thresholds

The monitor evaluates hardware usage across CPU, RAM, and *all* active disk partitions using the following rule system:

| Status | Trigger Condition |
| :--- | :--- |
| 🔴 **CRITICAL** | If **any** single resource (CPU, RAM, or any Disk) exceeds **90%** utilization. |
| 🟡 **WARNING** | If **any** single resource is between **75% and 90%** utilization, and no resource is Critical. |
| 🟢 **HEALTHY** | If **all** resources stay safely below or equal to **75%** utilization. |

## Prerequisites

This script requires Python 3.6+ and the `psutil` library.

### Installation

Install the required cross-platform process and system utilities library via pip:

```bash
pip install psutil
```

## Usage

Simply run the script using your Python interpreter:

```bash
python monitor.py
```

### Example Terminal Output

```text
============================================================
SYSTEM HEALTH MONITOR
============================================================


CPU USAGE    : 14.2 %
MEMORY USAGE : 68.5 %
DISK USAGE   : {'C:\\': 78.3, 'D:\\': 42.1}


STATUS       : WARNING
============================================================
```

## How It Works

1. **`cpu_usage()`**: Samples CPU utilization over a 1-second interval to ensure accuracy.
2. **`memory_usage()`**: Inspects system virtual memory blocks and targets the `.percent` attribute.
3. **`disk_usage()`**: Loops through `psutil.disk_partitions()`, clears out dead Windows mount flags, and stores active drive paths alongside their respective storage utilization inside a data dictionary.
4. **`main()`**: Extracts values from the disk data dictionary, aggregates metrics, and routes data through an `if/elif/else` cascade to calculate system status.
