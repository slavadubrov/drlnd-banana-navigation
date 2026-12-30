# Navigation

A reinforcement learning agent that walks through a square world, collects yellow bananas and avoids blue ones. The goal
of the task is a mean score of 13 over 100 episodes. The agent passed it before episode 600 and reached 16.21.

This is my solution of project 1 of Udacity's Deep Reinforcement Learning Nanodegree. The agent uses
[deep Q-learning](https://storage.googleapis.com/deepmind-media/dqn/DQNNaturePaper.pdf). The simulation is made with Unity
ML-Agents.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/training-score.dark.svg">
  <img alt="The mean score passes the goal of 13 before episode 600, is highest at episode 1,100 with 16.21, and does not get better after that" src="docs/diagrams/training-score.svg" width="840">
</picture>

![An agent that collects yellow bananas](https://user-images.githubusercontent.com/10624937/42135619-d90f2f28-7d12-11e8-8823-82b970a54d7e.gif)

*A trained agent. The animation is from Udacity's [project page](https://github.com/udacity/deep-reinforcement-learning/tree/master/p1_navigation).*

## How the agent chooses

The simulation describes the world with 37 numbers: the speed of the agent and what is in front of it. A network with two
layers of 64 units predicts the later reward of four actions: forward, backward, left, right. The agent takes the action with
the highest value. During training it also tries random actions, at first always, at the end 1% of the time.

| File | Content |
| --- | --- |
| `dqn_agent.py` | the agent: replay buffer, choice of the action, the update of the network |
| `model.py` | the network |
| `Navigation.ipynb` | the training run; `Navigation.html` shows it without Jupyter |
| `triggerpoint.pth` | the weights with the best mean score, from episode 1,100 |
| [`report.md`](report.md) | algorithm, parameters, score plot, ideas for later |
| `python/` | Unity's client `unityagents` 0.4 (Apache License 2.0), changed for Python 3.12 and newer |

## Ask the trained network for an action

This part needs no Unity.

```sh
make setup
uv run python
```

```python
>>> import torch
>>> from model import QNetwork
>>> network = QNetwork(state_size=37, action_size=4, seed=7)
>>> network.load_state_dict(torch.load("triggerpoint.pth", weights_only=True))
<All keys matched successfully>
>>> network(torch.zeros(1, 37)).argmax().item() in (0, 1, 2, 3)
True
```

## Train it again

1. Download the simulation:
   [Linux](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P1/Banana/Banana_Linux.zip),
   [Linux without a screen](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P1/Banana/Banana_Linux_NoVis.zip),
   [macOS](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P1/Banana/Banana.app.zip),
   [Windows](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P1/Banana/Banana_Windows_x86_64.zip).
2. Set the path of the simulation in `Navigation.ipynb` and run the notebook. `make setup` has installed the client. It is
   tested with a fake simulation only since the change to Python 3.12.

The run in the notebook used Python 3.6. The
[original instructions](https://github.com/slavadubrov/drlnd-banana-navigation/blob/2dc1a65a38c3a05e23d795d8e78476c2aceacb10/README.md) and
[package versions](https://github.com/slavadubrov/drlnd-banana-navigation/blob/2dc1a65a38c3a05e23d795d8e78476c2aceacb10/requirements.txt) are in the history.

## Development

`make check` runs Ruff, Pyrefly, Skylos and the tests on Python 3.14. The oldest supported version is 3.12. `make help`
lists every target.

License: [MIT](LICENSE) for my code. The folder `python/` is a changed copy from Unity ML-Agents, which has the Apache 2.0 license.
