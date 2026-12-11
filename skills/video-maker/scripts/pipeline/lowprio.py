"""Cross-platform helpers for running heavy jobs politely: low process priority, free RAM, process liveness.

    subprocess.run(cmd, **low_priority())            # below-normal priority (Windows) / nice 10 (macOS, Linux)
    subprocess.Popen(cmd, **low_priority(idle=True)) # idle priority (Windows) / nice 19
"""
import os

WINDOWS = os.name == "nt"


def low_priority(idle=False):
    """Keyword arguments for subprocess.run/Popen that start the child at low priority."""
    if WINDOWS:
        import subprocess
        return {"creationflags": subprocess.IDLE_PRIORITY_CLASS if idle else subprocess.BELOW_NORMAL_PRIORITY_CLASS}
    n = 19 if idle else 10
    return {"preexec_fn": lambda: os.nice(n)}


def free_gb():
    """Available physical memory in GB (inf when it can't be measured)."""
    try:
        import psutil
        return psutil.virtual_memory().available / 2**30
    except ImportError:
        pass
    if WINDOWS:
        import ctypes

        class MS(ctypes.Structure):
            _fields_ = [("l", ctypes.c_ulong), ("load", ctypes.c_ulong), ("tot", ctypes.c_ulonglong), ("avail", ctypes.c_ulonglong),
                        ("tp", ctypes.c_ulonglong), ("ap", ctypes.c_ulonglong), ("tv", ctypes.c_ulonglong), ("av", ctypes.c_ulonglong),
                        ("x", ctypes.c_ulonglong)]
        m = MS()
        m.l = ctypes.sizeof(MS)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
        return m.avail / 2**30
    try:
        with open("/proc/meminfo") as f:
            for line in f:
                if line.startswith("MemAvailable:"):
                    return int(line.split()[1]) / 2**20
    except OSError:
        pass
    try:
        return os.sysconf("SC_AVPHYS_PAGES") * os.sysconf("SC_PAGE_SIZE") / 2**30
    except (ValueError, OSError, AttributeError):
        return float("inf")


def pid_alive(pid):
    try:
        import psutil
        return psutil.pid_exists(int(pid))
    except ImportError:
        pass
    if WINDOWS:
        import ctypes
        h = ctypes.windll.kernel32.OpenProcess(0x1000, False, int(pid))   # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return False
        code = ctypes.c_ulong()
        ctypes.windll.kernel32.GetExitCodeProcess(h, ctypes.byref(code))
        ctypes.windll.kernel32.CloseHandle(h)
        return code.value == 259   # STILL_ACTIVE
    try:
        os.kill(int(pid), 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True
