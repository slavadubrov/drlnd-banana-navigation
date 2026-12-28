[//]: # (Image References)

[image1]: https://user-images.githubusercontent.com/10624937/42135619-d90f2f28-7d12-11e8-8823-82b970a54d7e.gif "Trained Agent"

# Project 1: Navigation

![Learn which objects to collect in Unity. Observations, q network, policy.](docs/workflow.svg)

Use uv and Python 3.14 for the local agent checks. The local tests run without Unity.

```sh
make setup
make test
```

The lockfile temporarily pins Pillow to an [upstream fix](https://github.com/python-pillow/Pillow/commit/f1d7ae17507a9131ee5f7599dd045a6ef4d40e08). Building it from source requires Git, a C compiler and the libjpeg and zlib development headers.

## Introduction

For this project, I have trained an agent to navigate (and collect bananas!) in a large, square world.  

![Trained Agent][image1]

A reward of +1 is provided for collecting a yellow banana, and a reward of -1 is provided for collecting a blue banana.  Thus, the goal of your agent is to collect as many yellow bananas as possible while avoiding blue bananas.  

The state space has 37 dimensions and contains the agent's velocity, along with ray-based perception of objects around agent's forward direction.  Given this information, the agent has to learn how to best select actions.  Four discrete actions are available, corresponding to:
- **`0`** - move forward.
- **`1`** - move backward.
- **`2`** - turn left.
- **`3`** - turn right.

The task is episodic, and in order to solve the environment, your agent must get an average score of +13 over 100 consecutive episodes.

## Getting Started

1. Download the environment from one of the links below.  You need only select the environment that matches your operating system:
    - Linux: [click here](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P1/Banana/Banana_Linux.zip)
    - Mac OSX: [click here](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P1/Banana/Banana.app.zip)
    - Windows (32-bit): [click here](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P1/Banana/Banana_Windows_x86.zip)
    - Windows (64-bit): [click here](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P1/Banana/Banana_Windows_x86_64.zip)
    
    (_For Windows users_) Check out [this link](https://support.microsoft.com/en-us/help/827218/how-to-determine-whether-a-computer-is-running-a-32-bit-version-or-64) if you need help with determining if your computer is running a 32-bit version or 64-bit version of the Windows operating system.

    (_For AWS_) If you'd like to train the agent on AWS (and have not [enabled a virtual screen](https://github.com/Unity-Technologies/ml-agents/blob/master/docs/Training-on-Amazon-Web-Service.md)), then please use [this link](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P1/Banana/Banana_Linux_NoVis.zip) to obtain the environment.

2. Place the file in the DRLND GitHub repository, in the `p1_navigation/` folder, and unzip (or decompress) the file. 

## Instructions

Follow the instructions in `Navigation.ipynb` to find my code for training the agent!

### Unity and archived dependencies

The notebook needs the Unity executable and the updated `unityagents` 0.4 client included in `make setup`. Set the executable path in the notebook before starting a session. The agent checks run offline. The optional Udacity keep-alive only runs when you supply `UDACITY_KEEP_ALIVE_TOKEN` in a hosted workspace.

The separate behavior cloning and PPO trainers use TensorFlow through its v1 compatibility API. Their h5py dependency has no Python 3.14 wheel. Run `make test-trainers` for their Python 3.12 tests. The DQN agent and Unity client run on Python 3.14.

The [original instructions](https://github.com/slavadubrov/drlnd-banana-navigation/blob/2dc1a65a38c3a05e23d795d8e78476c2aceacb10/README.md) and [pinned packages](https://github.com/slavadubrov/drlnd-banana-navigation/blob/2dc1a65a38c3a05e23d795d8e78476c2aceacb10/requirements.txt) describe the archived Python 3.6 environment. Those packages are obsolete. Use the linked revision in an isolated environment if you need to inspect that version. The current `requirements.txt` comes from `uv.lock`.
