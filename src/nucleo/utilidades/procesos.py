from nucleo.utilidades.win32.bindings.kernel32 import kernel32, snapshot_processes
from nucleo.utilidades.win32.constants import PROCESS_TERMINATE


def proceso_en_ejecucion(nombre_proceso: str) -> bool:
    objetivo = nombre_proceso.lower()
    return any(proceso.exe.lower() == objetivo for proceso in snapshot_processes())


def terminar_proceso(pid: int) -> bool:
    handle = kernel32.OpenProcess(PROCESS_TERMINATE, False, pid)
    if not handle:
        return False
    try:
        return bool(kernel32.TerminateProcess(handle, 1))
    finally:
        kernel32.CloseHandle(handle)
