
################################################################## Dynamic Object
output=output/dynamic_object
exp=fan
#python train_gui.py -s /path/to/data/ -m $output/$exp  --max_time 0.7 --light
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test --half_res
#python metrics.py -m $output/$exp --s val --half_res

exp=whale
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.7 --light
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test --half_res
#python metrics.py -m $output/$exp --s val --half_res

exp=shark
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.7 --light
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test --half_res
#python metrics.py -m $output/$exp --s val --half_res

exp=telescope
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.7 --light
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test --half_res
#python metrics.py -m $output/$exp --s val --half_res

exp=fallingball
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.5 --light
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test --half_res
#python metrics.py -m $output/$exp --s val --half_res

exp=bat
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.5 --light
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test --half_res
#python metrics.py -m $output/$exp --s val --half_res
#


#################################################################### Dynamic Indoor Scene
output=output/dynamic_indoor_scenes
exp=chessboard
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.65
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test
#python metrics.py -m $output/$exp --s val

exp=darkroom
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.65
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test
#python metrics.py -m $output/$exp --s val

exp=dining
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.65
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test
#python metrics.py -m $output/$exp --s val

exp=factory
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.65
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test
#python metrics.py -m $output/$exp --s val


################################################################## NVIDIA
output=output/NVIDIA_dynamic_scene
exp=Skating
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.7 --fps 60
#python render.py -m $output/$exp --mode render --skip_train --fps 20
#python metrics.py -m $output/$exp --s test
#python metrics.py -m $output/$exp --s val

exp=Truck
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.65 --fps 30
#python render.py -m $output/$exp --mode render --skip_train --fps 60
#python metrics.py -m $output/$exp --s test
#python metrics.py -m $output/$exp --s val



############################################################### Dynamic Multiparts
output=output/multiparts
exp=hyperbolic
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.65
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test --half_res
#python metrics.py -m $output/$exp --s val --half_res

exp=stove
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.65
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test --half_res
#python metrics.py -m $output/$exp --s val --half_res

exp=foldingchairlin
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.5
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test --half_res
#python metrics.py -m $output/$exp --s val --half_res

exp=satellite
#python train_gui.py -s /path/to/data/ -m $output/$exp --max_time 0.65
#python render.py -m $output/$exp --mode render --skip_train
#python metrics.py -m $output/$exp --s test --half_res
#python metrics.py -m $output/$exp --s val --half_res


################################################################## ParticleNerf
output=output/incremental_short

for exp in robot robot-task wheel cloth pendulums spring
do
  echo ======================================================== $exp
  python train_gui.py -s /path/to/data/${exp}_15 -m $output/${exp}/15 --max_time 0.15 --gradual
  python render.py -m $output/${exp}/15 --mode render --skip_train
  python metrics.py -m $output/${exp}/15 --s test --half_res
  python metrics.py -m $output/${exp}/15 --s val --half_res

  python train.py -s /path/to/data/${exp}_30 -m $output/${exp}/30 --max_time 0.30 --gradual
  python render.py -m $output/${exp}/30 --mode render --skip_train
  python metrics.py -m $output/${exp}/30 --s test --half_res
  python metrics.py -m $output/${exp}/30 --s val --half_res

  python train.py -s /path/to/data/${exp}_45 -m $output/${exp}/45 --max_time 0.45 --gradual
  python render.py -m $output/${exp}/45 --mode render --skip_train
  python metrics.py -m $output/${exp}/45 --s test --half_res
  python metrics.py -m $output/${exp}/45 --s val --half_res

  python train.py -s /path/to/data/${exp}_60 -m $output/${exp}/60 --max_time 0.60 --gradual
  python render.py -m $output/${exp}/60 --mode render --skip_train
  python metrics.py -m $output/${exp}/60 --s test --half_res
  python metrics.py -m $output/${exp}/60 --s val --half_res

  python train.py -s /path/to/data/${exp}_75 -m $output/${exp}/75 --max_time 0.75 --gradual
  python render.py -m $output/${exp}/75 --mode render --skip_train
  python metrics.py -m $output/${exp}/75 --s test --half_res
  python metrics.py -m $output/${exp}/75 --s val --half_res
done
