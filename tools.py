import platform
import psutil


def get_host_info() -> str:
  info:dict[str,str] = {
    "system": platform.system(),
    "release": platform.release(),
    "machine": platform.machine(),
    "processor": platform.processor(),
    "memory_gb": str(round(psutil.virtual_memory().total / (1024.0 ** 3), 2))
  }
  cpu_count = psutil.cpu_count()
  if cpu_count is not None:
    info["cpu_count"] = str(cpu_count)
  return str(info)


# print(get_host_info())