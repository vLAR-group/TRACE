import numpy as np
import os
import sys
import json


def get_t_c(frame_name: str) -> tuple:
    t_c = frame_name.split("/")[1]
    t, c = t_c.split("_")
    return int(t), int(c)


if __name__ == '__main__':
    obj = 'pendulums'
    src_path = f"source/file/to/particlenerf/{obj}"
    dest_path = f"/path/to/splited/particlenerf/{obj}"

    ends = {
        'cloth': 140,
        'robot': 70,
        'robot-task': 70,
        'wheel': 140,
        'pendulums': 140, 
        'spring': 140,
    }

    obs_ends = {
        'cloth': 104,
        'robot': 53,
        'robot-task': 53,
        'wheel': 104,
        'pendulums': 104, 
        'spring': 104,
    }

    start = 1
    obs_end = obs_ends[obj]
    end = ends[obj]
    time_scale = end - start

    test_cam = [2, 7, 24, 26]


    os.makedirs(dest_path, exist_ok=True)
    os.makedirs(os.path.join(dest_path, 'train'), exist_ok=True)
    os.makedirs(os.path.join(dest_path, 'val'), exist_ok=True)
    os.makedirs(os.path.join(dest_path, 'test'), exist_ok=True)

    with open(os.path.join(src_path, "transforms.json"), "r") as f:
        meta = json.load(f)

    train_frames = []
    val_frames = []
    test_frames = []

    train_info = {}
    val_info = {}
    test_info = {}

    camera_angle_x = 2 * np.arctan(0.5 * meta['w'] / meta['fl_x'])

    train_info['camera_angle_x'] = camera_angle_x
    val_info['camera_angle_x'] = camera_angle_x
    test_info['camera_angle_x'] = camera_angle_x

    for frame in meta['frames']:

        t, c = get_t_c(frame['file_path'])
        file_name = f"{c:02d}_{t:03d}"

        if t <= obs_end:
            if c in test_cam:
                branch = 'val'
                val_frames.append({
                    'file_path': f'./val/{file_name}',
                    'transform_matrix': frame['transform_matrix'],
                    'time': (t - 1) / time_scale
                })
            else:
                branch = 'train'
                train_frames.append({
                    'file_path': f'./train/{file_name}',
                    'transform_matrix': frame['transform_matrix'],
                    'time': (t - 1) / time_scale
                })
        elif t <= end:
            branch = 'test'
            test_frames.append({
                'file_path': f'./test/{file_name}',
                'transform_matrix': frame['transform_matrix'],
                'time': (t - 1) / time_scale
            })
        else:
            continue

        cmd = f"""cp {os.path.join(src_path, frame['file_path'])}.png {os.path.join(dest_path, branch, f'{file_name}.png')}"""

        os.system(cmd)

    train_info['frames'] = train_frames
    val_info['frames'] = val_frames
    test_info['frames'] = test_frames

    with open(os.path.join(dest_path, 'transforms_train.json'), 'w') as f:
        json.dump(train_info, f, indent=4)

    with open(os.path.join(dest_path, 'transforms_val.json'), 'w') as f:
        json.dump(val_info, f, indent=4)

    with open(os.path.join(dest_path, 'transforms_test.json'), 'w') as f:
        json.dump(test_info, f, indent=4)

    pass