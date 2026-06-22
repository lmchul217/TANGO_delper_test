"""Shared process management utilities for TANGO components."""

import random


def get_process_id(processes, id_min=100000, id_max=999999):
    """Assign a unique random process ID not already in the processes registry.

    Args:
        processes: dict or collection supporting ``in`` checks for existing IDs.
        id_min: lower bound of the random range (inclusive).
        id_max: upper bound of the random range (inclusive).

    Returns:
        A string process ID guaranteed not to collide with *processes*.
    """
    while True:
        pr_num = str(random.randint(id_min, id_max))
        if pr_num not in processes:
            return pr_num


def terminate_process(processes, process_id):
    """Terminate and remove a process from the registry if it is alive.

    Args:
        processes: mutable dict mapping process IDs to ``multiprocessing.Process``.
        process_id: string key into *processes*.

    Returns:
        True if a process was terminated, False otherwise.
    """
    str_id = str(process_id)
    if str_id in processes:
        proc = processes.pop(str_id)
        if proc.is_alive():
            proc.terminate()
            proc.join()
        return True
    return False
