"""Shared project/path utilities for TANGO components."""

import os
import yaml
from pathlib import Path

COMMON_ROOT = Path('/shared/common/')
DATASETS_ROOT = Path('/shared/datasets/')


def get_user_requirements(userid, projid):
    """Resolve dataset and project YAML paths from user/project IDs.

    Reads ``project_info.yaml`` to determine which dataset directory to use,
    falling back to the COCO dataset when the declared dataset is missing.

    Args:
        userid: user identifier.
        projid: project identifier.

    Returns:
        Tuple of (dataset_yaml_path, proj_yaml_path) as ``pathlib.Path`` objects.
    """
    proj_path = COMMON_ROOT / userid / projid
    proj_yaml_path = proj_path / 'project_info.yaml'

    with open(proj_yaml_path, 'r') as f:
        proj_info = yaml.safe_load(f)
    dataset_on_proj = proj_info['dataset']

    if os.path.isdir(str(DATASETS_ROOT / dataset_on_proj)):
        dataset_yaml_path = DATASETS_ROOT / dataset_on_proj / 'dataset.yaml'
    else:
        print(f'There is no {DATASETS_ROOT / dataset_on_proj}. '
              f'Instead COCO dataset will be used.')
        dataset_yaml_path = DATASETS_ROOT / 'coco' / 'dataset.yaml'

    return dataset_yaml_path, proj_yaml_path


def exp_num_check(proj_path):
    """Return the next experiment number for a project directory.

    Scans *proj_path* for files whose names start with ``exp<N>_`` and returns
    ``max(N) + 1``, or ``0`` when no experiment files exist.

    Args:
        proj_path: path (str or Path) to the project directory.

    Returns:
        int: the next experiment number.
    """
    current_filelist = os.listdir(proj_path)
    exp_num_list = []
    for filename in current_filelist:
        if filename[:3] == 'exp':
            try:
                exp_num_list.append(int(filename.split('_')[0][3:]))
            except (ValueError, IndexError):
                continue
    if not exp_num_list:
        return 0
    return max(exp_num_list) + 1


def make_directory(path_list):
    """Create a nested directory structure from a list of path components.

    Args:
        path_list: iterable of path segments to join and create in order.
    """
    path = Path('')
    for path_temp in path_list:
        path = path / path_temp
        if not os.path.isdir(path):
            os.mkdir(path)
