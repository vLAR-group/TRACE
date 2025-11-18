import numpy as np
import torch
import cv2
import os
import os.path as osp
import json
import imageio


np.random.seed(233)
torch.manual_seed(233)


scene_lists = ['pendulums', 'spring', 'robot', 'robot-task', 'wheel', 'cloth']
test_cams = ['02', '07', '24', '26']

if __name__ == '__main__':
    for scene in scene_lists:
        for t in [15, 30, 45, 60, 75]:
            path_orig = f"original/path/to/splited/particlenerf/{scene}"
            path = f"target/root/path/{scene}_{t}"

            os.makedirs(path, exist_ok=True)
            os.makedirs(osp.join(path, 'train'), exist_ok=True)
            os.makedirs(osp.join(path, 'val'), exist_ok=True)
            os.makedirs(osp.join(path, 'test'), exist_ok=True)

            new_train = {}
            new_test = {}
            new_val = {}

            train_frames = []
            val_frames = []
            test_frames = []

            train_till = t / 100
            test_till = (t + 15) / 100

            # process train
            # load camera parameters
            with open(osp.join(path_orig, 'transforms_train.json')) as json_file:
                contents = json.load(json_file)
                new_train['camera_angle_x'] = contents['camera_angle_x']
                new_test['camera_angle_x'] = contents['camera_angle_x']
                new_val['camera_angle_x'] = contents['camera_angle_x']
                frames = contents['frames']

            for idx, frame in enumerate(frames):
                if frame['time'] <= train_till:
                    frame_info = {
                        'file_path': f'./train/r_{len(train_frames):03d}',
                        'time': frame['time'],
                        'transform_matrix': frame['transform_matrix']
                    }
                    train_frames.append(frame_info)
                    cmd = (f"cp {osp.join(path_orig, 'train', frame['file_path'].split('/')[-1] + '.png')} {osp.join(path, 'train', frame_info['file_path'].split('/')[-1] + '.png')}")
                    os.system(cmd)
                elif frame['time'] <= test_till:
                    frame_info = {
                        'file_path': f'./test/r_{len(test_frames):03d}',
                        'time': frame['time'],
                        'transform_matrix': frame['transform_matrix']
                    }
                    test_frames.append(frame_info)
                    cmd = (f"cp {osp.join(path_orig, 'train', frame['file_path'].split('/')[-1] + '.png')} {osp.join(path, 'test', frame_info['file_path'].split('/')[-1] + '.png')}")
                    os.system(cmd)
                else:
                    continue

            # process val
            # load camera parameters
            with open(osp.join(path_orig, 'transforms_val.json')) as json_file:
                contents = json.load(json_file)
                frames = contents['frames']

            for idx, frame in enumerate(frames):
                if frame['time'] <= train_till:
                    frame_info = {
                        'file_path': f'./val/r_{len(val_frames):03d}',
                        'time': frame['time'],
                        'transform_matrix': frame['transform_matrix']
                    }
                    val_frames.append(frame_info)
                    cmd = (f"cp {osp.join(path_orig, 'val', frame['file_path'].split('/')[-1] + '.png')} {osp.join(path, 'val', frame_info['file_path'].split('/')[-1] + '.png')}")
                    os.system(cmd)
                elif frame['time'] <= test_till:
                    frame_info = {
                        'file_path': f'./test/r_{len(test_frames):03d}',
                        'time': frame['time'],
                        'transform_matrix': frame['transform_matrix']
                    }
                    test_frames.append(frame_info)
                    cmd = (f"cp {osp.join(path_orig, 'val', frame['file_path'].split('/')[-1] + '.png')} {osp.join(path, 'test', frame_info['file_path'].split('/')[-1] + '.png')}")
                    os.system(cmd)
                else:
                    continue


            # process test
            # load camera parameters
            with open(osp.join(path_orig, 'transforms_test.json')) as json_file:
                contents = json.load(json_file)
                frames = contents['frames']

            for idx, frame in enumerate(frames):
                cam = frame['file_path'].split('/')[-1].split('_')[0]
                if cam in test_cams:
                    if frame['time'] <= train_till:
                        frame_info = {
                            'file_path': f'./val/r_{len(val_frames):03d}',
                            'time': frame['time'],
                            'transform_matrix': frame['transform_matrix']
                        }
                        val_frames.append(frame_info)
                        cmd = (f"cp {osp.join(path_orig, 'test', frame['file_path'].split('/')[-1] + '.png')} {osp.join(path, 'val', frame_info['file_path'].split('/')[-1] + '.png')}")
                        os.system(cmd)
                    elif frame['time'] <= test_till:
                        frame_info = {
                            'file_path': f'./test/r_{len(test_frames):03d}',
                            'time': frame['time'],
                            'transform_matrix': frame['transform_matrix']
                        }
                        test_frames.append(frame_info)
                        cmd = (f"cp {osp.join(path_orig, 'test', frame['file_path'].split('/')[-1] + '.png')} {osp.join(path, 'test', frame_info['file_path'].split('/')[-1] + '.png')}")
                        os.system(cmd)
                    else:
                        continue
                else:
                    if frame['time'] <= train_till:
                        frame_info = {
                            'file_path': f'./train/r_{len(train_frames):03d}',
                            'time': frame['time'],
                            'transform_matrix': frame['transform_matrix']
                        }
                        train_frames.append(frame_info)
                        cmd = (f"cp {osp.join(path_orig, 'test', frame['file_path'].split('/')[-1] + '.png')} {osp.join(path, 'train', frame_info['file_path'].split('/')[-1] + '.png')}")
                        os.system(cmd)
                    elif frame['time'] <= test_till:
                        frame_info = {
                            'file_path': f'./test/r_{len(test_frames):03d}',
                            'time': frame['time'],
                            'transform_matrix': frame['transform_matrix']
                        }
                        test_frames.append(frame_info)
                        cmd = (f"cp {osp.join(path_orig, 'test', frame['file_path'].split('/')[-1] + '.png')} {osp.join(path, 'test', frame_info['file_path'].split('/')[-1] + '.png')}")
                        os.system(cmd)
                    else:
                        continue

            new_train['frames'] = train_frames
            new_test['frames'] = test_frames
            new_val['frames'] = val_frames

            with open(osp.join(path, 'transforms_test.json'), 'w') as outfile:
                json.dump(new_test, outfile, indent=4)
            with open(osp.join(path, 'transforms_val.json'), 'w') as outfile:
                json.dump(new_val, outfile, indent=4)
            with open(osp.join(path, 'transforms_train.json'), 'w') as outfile:
                json.dump(new_train, outfile, indent=4)

            cmd = f"cp {osp.join(path_orig, 'points3d.ply')} {osp.join(path, 'points3d.ply')}"
            os.system(cmd)

            print(f"Finished {scene}_{t}")

