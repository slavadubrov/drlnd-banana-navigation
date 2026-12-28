import atexit
import io
import logging
import subprocess
from pathlib import Path
from sys import platform

import numpy as np
from communicator_objects import (
    AgentActionProto,
    EnvironmentParametersProto,
    UnityInput,
    UnityOutput,
    UnityRLInitializationInput,
    UnityRLInitializationOutput,
    UnityRLInput,
    UnityRLOutput,
)
from PIL import Image

from .brain import AllBrainInfo, BrainInfo, BrainParameters
from .curriculum import Curriculum
from .exception import (
    UnityActionException,
    UnityEnvironmentException,
    UnityTimeOutException,
)
from .rpc_communicator import RpcCommunicator

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("unityagents")


class UnityEnvironment:
    def __init__(
        self,
        file_name=None,
        worker_id=0,
        base_port=5005,
        curriculum=None,
        seed=0,
        docker_training=False,
        no_graphics=False,
    ):
        """
        Starts a new unity environment and establishes a connection with the environment.
        Notice: Currently communication between Unity and Python takes place over an open socket without authentication.
        Ensure that the network where training takes place is secure.

        :string file_name: Name of Unity environment binary.
        :int base_port: Baseline port number to connect to Unity environment over. worker_id increments over this.
        :int worker_id: Number to add to communication port (5005) [0]. Used for asynchronous agent scenarios.
        :param docker_training: Informs this class whether the process is being run within a container.
        :param no_graphics: Whether to run the Unity simulator in no-graphics mode
        """

        atexit.register(self._close)
        self.port = base_port + worker_id
        self._buffer_size = 12000
        self._version_ = "API-4"
        self._loaded = (
            False  # If true, this means the environment was successfully loaded
        )
        self.proc1 = (
            None  # The process that is started. If None, no process was started
        )
        self.communicator = self.get_communicator(worker_id, base_port)

        # If the environment name is 'editor', a new environment will not be launched
        # and the communicator will directly try to connect to an existing unity environment.
        if file_name is not None:
            self.executable_launcher(file_name, docker_training, no_graphics)
        else:
            logger.info(
                "Start training by pressing the Play button in the Unity Editor."
            )
        self._loaded = True

        rl_init_parameters_in = UnityRLInitializationInput(seed=seed)
        try:
            aca_params = self.send_academy_parameters(rl_init_parameters_in)
        except UnityTimeOutException:
            self._close()
            raise
        # TODO : think of a better way to expose the academyParameters
        self._unity_version = aca_params.version
        if self._unity_version != self._version_:
            raise UnityEnvironmentException(
                f"The API number is not compatible between Unity and python. Python API : {self._version_}, Unity API : "
                f"{self._unity_version}.\nPlease go to https://github.com/Unity-Technologies/ml-agents to download the latest version "
                "of ML-Agents."
            )
        self._n_agents = {}
        self._global_done = None
        self._academy_name = aca_params.name
        self._log_path = aca_params.log_path
        self._brains = {}
        self._brain_names = []
        self._external_brain_names = []
        for brain_param in aca_params.brain_parameters:
            self._brain_names += [brain_param.brain_name]
            resolution = [
                {"height": x.height, "width": x.width, "blackAndWhite": x.gray_scale}
                for x in brain_param.camera_resolutions
            ]
            self._brains[brain_param.brain_name] = BrainParameters(
                brain_param.brain_name,
                {
                    "vectorObservationSize": brain_param.vector_observation_size,
                    "numStackedVectorObservations": brain_param.num_stacked_vector_observations,
                    "cameraResolutions": resolution,
                    "vectorActionSize": brain_param.vector_action_size,
                    "vectorActionDescriptions": brain_param.vector_action_descriptions,
                    "vectorActionSpaceType": brain_param.vector_action_space_type,
                    "vectorObservationSpaceType": brain_param.vector_observation_space_type,
                },
            )
            if brain_param.brain_type == 2:
                self._external_brain_names += [brain_param.brain_name]
        self._num_brains = len(self._brain_names)
        self._num_external_brains = len(self._external_brain_names)
        self._resetParameters = dict(
            aca_params.environment_parameters.float_parameters
        )  # TODO
        self._curriculum = Curriculum(curriculum, self._resetParameters)
        logger.info(f"\n'{self._academy_name}' started successfully!\n{self!s}")
        if self._num_external_brains == 0:
            logger.warning(
                " No External Brains found in the Unity Environment. "
                "You will not be able to pass actions to your agent(s)."
            )

    @property
    def curriculum(self):
        return self._curriculum

    @property
    def logfile_path(self):
        return self._log_path

    @property
    def brains(self):
        return self._brains

    @property
    def global_done(self):
        return self._global_done

    @property
    def academy_name(self):
        return self._academy_name

    @property
    def number_brains(self):
        return self._num_brains

    @property
    def number_external_brains(self):
        return self._num_external_brains

    @property
    def brain_names(self):
        return self._brain_names

    @property
    def external_brain_names(self):
        return self._external_brain_names

    @staticmethod
    def _executable(file_name):
        name = file_name.strip()
        for suffix in (".app", ".exe", ".x86_64", ".x86"):
            name = name.removesuffix(suffix)
        if platform == "darwin":
            folder = Path(name + ".app") / "Contents" / "MacOS"
            expected = folder / Path(name).name
            if expected.is_file():
                return expected
            return next((path for path in folder.glob("*") if path.is_file()), None)

        extensions = {
            "linux": (".x86_64", ".x86"),
            "linux2": (".x86_64", ".x86"),
            "win32": (".exe",),
        }
        for suffix in extensions.get(platform, ()):
            candidate = Path(name + suffix)
            if candidate.is_file():
                return candidate
        return None

    def executable_launcher(self, file_name, docker_training, no_graphics):
        executable = self._executable(file_name)
        if executable is None:
            self._close()
            raise UnityEnvironmentException(
                f"Could not find the Unity executable for {file_name}."
            )
        command = [str(executable.absolute())]
        if docker_training:
            command = [
                "xvfb-run",
                "--auto-servernum",
                "--server-args=-screen 0 640x480x24",
                *command,
            ]
        elif no_graphics:
            command.extend(["-nographics", "-batchmode"])
        command.extend(["--port", str(self.port)])
        self.proc1 = subprocess.Popen(command)

    def get_communicator(self, worker_id, base_port):
        return RpcCommunicator(worker_id, base_port)
        # return SocketCommunicator(worker_id, base_port)

    def __str__(self):
        _new_reset_param = self._curriculum.get_config()
        for k in _new_reset_param:
            self._resetParameters[k] = _new_reset_param[k]
        return (
            """Unity Academy name: {}
        Number of Brains: {}
        Number of External Brains : {}
        Lesson number : {}
        Reset Parameters :\n\t\t{}""".format(
                self._academy_name,
                str(self._num_brains),
                str(self._num_external_brains),
                self._curriculum.get_lesson_number,
                "\n\t\t".join(
                    [
                        str(k) + " -> " + str(self._resetParameters[k])
                        for k in self._resetParameters
                    ]
                ),
            )
            + "\n"
            + "\n".join([str(self._brains[b]) for b in self._brains])
        )

    def reset(self, train_mode=True, config=None, lesson=None) -> AllBrainInfo:
        """
        Sends a signal to reset the unity environment.
        :return: AllBrainInfo  : A Data structure corresponding to the initial reset state of the environment.
        """
        if config is None:
            config = self._curriculum.get_config(lesson)
        elif config != {}:
            logger.info(
                "\nAcademy Reset with parameters : \t{}".format(
                    ", ".join([str(x) + " -> " + str(config[x]) for x in config])
                )
            )
        for k in config:
            if (k in self._resetParameters) and (isinstance(config[k], (int, float))):
                self._resetParameters[k] = config[k]
            elif not isinstance(config[k], (int, float)):
                raise UnityEnvironmentException(
                    f"The value for parameter '{k}'' must be an Integer or a Float."
                )
            else:
                raise UnityEnvironmentException(
                    f"The parameter '{k}' is not a valid parameter."
                )

        if self._loaded:
            outputs = self.communicator.exchange(
                self._generate_reset_input(train_mode, config)
            )
            if outputs is None:
                raise KeyboardInterrupt
            rl_output = outputs.rl_output
            s = self._get_state(rl_output)
            self._global_done = s[1]
            for _b in self._external_brain_names:
                self._n_agents[_b] = len(s[0][_b].agents)
            return s[0]
        else:
            raise UnityEnvironmentException("No Unity environment is loaded.")

    def step(self, vector_action=None, memory=None, text_action=None) -> AllBrainInfo:
        """
        Provides the environment with an action, moves the environment dynamics forward accordingly, and returns
        observation, state, and reward information to the agent.
        :param vector_action: Agent's vector action to send to environment. Can be a scalar or vector of int/floats.
        :param memory: Vector corresponding to memory used for RNNs, frame-stacking, or other auto-regressive process.
        :param text_action: Text action to send to environment for.
        :return: AllBrainInfo  : A Data structure corresponding to the new state of the environment.
        """
        vector_action = {} if vector_action is None else vector_action
        memory = {} if memory is None else memory
        text_action = {} if text_action is None else text_action
        if self._loaded and not self._global_done and self._global_done is not None:
            if isinstance(
                vector_action, (int, np.int_, float, np.float64, list, np.ndarray)
            ):
                if self._num_external_brains == 1:
                    vector_action = {self._external_brain_names[0]: vector_action}
                elif self._num_external_brains > 1:
                    raise UnityActionException(
                        f"You have {self._num_brains} brains, you need to feed a dictionary of brain names a keys, "
                        "and vector_actions as values"
                    )
                else:
                    raise UnityActionException(
                        "There are no external brains in the environment, "
                        "step cannot take a vector_action input"
                    )

            if isinstance(memory, (int, np.int_, float, np.float64, list, np.ndarray)):
                if self._num_external_brains == 1:
                    memory = {self._external_brain_names[0]: memory}
                elif self._num_external_brains > 1:
                    raise UnityActionException(
                        f"You have {self._num_brains} brains, you need to feed a dictionary of brain names as keys "
                        "and memories as values"
                    )
                else:
                    raise UnityActionException(
                        "There are no external brains in the environment, "
                        "step cannot take a memory input"
                    )
            if isinstance(text_action, (str, list, np.ndarray)):
                if self._num_external_brains == 1:
                    text_action = {self._external_brain_names[0]: text_action}
                elif self._num_external_brains > 1:
                    raise UnityActionException(
                        f"You have {self._num_brains} brains, you need to feed a dictionary of brain names as keys "
                        "and text_actions as values"
                    )
                else:
                    raise UnityActionException(
                        "There are no external brains in the environment, "
                        "step cannot take a value input"
                    )

            for brain_name in (
                list(vector_action.keys())
                + list(memory.keys())
                + list(text_action.keys())
            ):
                if brain_name not in self._external_brain_names:
                    raise UnityActionException(
                        f"The name {brain_name} does not correspond to an external brain "
                        "in the environment"
                    )

            for b in self._external_brain_names:
                n_agent = self._n_agents[b]
                if b not in vector_action:
                    # raise UnityActionException("You need to input an action for the brain {0}".format(b))
                    if self._brains[b].vector_action_space_type == "discrete":
                        vector_action[b] = [0.0] * n_agent
                    else:
                        vector_action[b] = (
                            [0.0] * n_agent * self._brains[b].vector_action_space_size
                        )
                else:
                    vector_action[b] = self._flatten(vector_action[b])
                if b not in memory:
                    memory[b] = []
                else:
                    if memory[b] is None:
                        memory[b] = []
                    else:
                        memory[b] = self._flatten(memory[b])
                if b not in text_action:
                    text_action[b] = [""] * n_agent
                else:
                    if text_action[b] is None:
                        text_action[b] = [""] * n_agent
                    if isinstance(text_action[b], str):
                        text_action[b] = [text_action[b]] * n_agent
                if not ((len(text_action[b]) == n_agent) or len(text_action[b]) == 0):
                    raise UnityActionException(
                        "There was a mismatch between the provided text_action and environment's expectation: "
                        f"The brain {b} expected {n_agent} text_action but was given {len(text_action[b])}"
                    )
                if not (
                    (
                        self._brains[b].vector_action_space_type == "discrete"
                        and len(vector_action[b]) == n_agent
                    )
                    or (
                        self._brains[b].vector_action_space_type == "continuous"
                        and len(vector_action[b])
                        == self._brains[b].vector_action_space_size * n_agent
                    )
                ):
                    raise UnityActionException(
                        "There was a mismatch between the provided action and environment's expectation: "
                        "The brain {} expected {} {} action(s), but was provided: {}".format(
                            b,
                            n_agent
                            if self._brains[b].vector_action_space_type == "discrete"
                            else str(
                                self._brains[b].vector_action_space_size * n_agent
                            ),
                            self._brains[b].vector_action_space_type,
                            str(vector_action[b]),
                        )
                    )

            outputs = self.communicator.exchange(
                self._generate_step_input(vector_action, memory, text_action)
            )
            if outputs is None:
                raise KeyboardInterrupt
            rl_output = outputs.rl_output
            s = self._get_state(rl_output)
            self._global_done = s[1]
            for _b in self._external_brain_names:
                self._n_agents[_b] = len(s[0][_b].agents)
            return s[0]
        elif not self._loaded:
            raise UnityEnvironmentException("No Unity environment is loaded.")
        elif self._global_done:
            raise UnityActionException(
                "The episode is completed. Reset the environment with 'reset()'"
            )
        elif self.global_done is None:
            raise UnityActionException(
                "You cannot conduct step without first calling reset. Reset the environment with 'reset()'"
            )

    def close(self):
        """
        Sends a shutdown signal to the unity environment, and closes the socket connection.
        """
        if self._loaded:
            self._close()
        else:
            raise UnityEnvironmentException("No Unity environment is loaded.")

    def _close(self):
        self._loaded = False
        self.communicator.close()
        if self.proc1 is not None:
            self.proc1.kill()

    @staticmethod
    def _flatten(arr):
        """
        Converts arrays to list.
        :param arr: numpy vector.
        :return: flattened list.
        """
        if isinstance(arr, (int, np.int_, float, np.float64)):
            arr = [float(arr)]
        if isinstance(arr, np.ndarray):
            arr = arr.tolist()
        if len(arr) == 0:
            return arr
        if isinstance(arr[0], np.ndarray):
            arr = [item for sublist in arr for item in sublist.tolist()]
        if isinstance(arr[0], list):
            arr = [item for sublist in arr for item in sublist]
        arr = [float(x) for x in arr]
        return arr

    @staticmethod
    def _process_pixels(image_bytes, gray_scale):
        """
        Converts byte array observation image into numpy array, re-sizes it, and optionally converts it to grey scale
        :param image_bytes: input byte array corresponding to image
        :return: processed numpy array of observation from environment
        """
        s = bytearray(image_bytes)
        image = Image.open(io.BytesIO(s))
        s = np.array(image) / 255.0
        if gray_scale:
            s = np.mean(s, axis=2)
            s = np.reshape(s, [s.shape[0], s.shape[1], 1])
        return s

    def _get_state(self, output: UnityRLOutput) -> tuple[AllBrainInfo, bool]:
        """
        Collects experience information from all external brains in environment at current step.
        :return: a dictionary of BrainInfo objects.
        """
        _data = {}
        global_done = output.global_done
        for b in output.agentInfos:
            agent_info_list = output.agentInfos[b].value
            vis_obs = []
            for i in range(self.brains[b].number_visual_observations):
                obs = [
                    self._process_pixels(
                        x.visual_observations[i],
                        self.brains[b].camera_resolutions[i]["blackAndWhite"],
                    )
                    for x in agent_info_list
                ]
                vis_obs += [np.array(obs)]
            if len(agent_info_list) == 0:
                memory_size = 0
            else:
                memory_size = max([len(x.memories) for x in agent_info_list])
            if memory_size == 0:
                memory = np.zeros((0, 0))
            else:
                [
                    x.memories.extend([0] * (memory_size - len(x.memories)))
                    for x in agent_info_list
                ]
                memory = np.array([x.memories for x in agent_info_list])
            _data[b] = BrainInfo(
                visual_observation=vis_obs,
                vector_observation=np.array(
                    [x.stacked_vector_observation for x in agent_info_list]
                ),
                text_observations=[x.text_observation for x in agent_info_list],
                memory=memory,
                reward=[x.reward for x in agent_info_list],
                agents=[x.id for x in agent_info_list],
                local_done=[x.done for x in agent_info_list],
                vector_action=np.array(
                    [x.stored_vector_actions for x in agent_info_list]
                ),
                text_action=[x.stored_text_actions for x in agent_info_list],
                max_reached=[x.max_step_reached for x in agent_info_list],
            )
        return _data, global_done

    def _generate_step_input(self, vector_action, memory, text_action) -> UnityRLInput:
        rl_in = UnityRLInput()
        for b in vector_action:
            n_agents = self._n_agents[b]
            if n_agents == 0:
                continue
            _a_s = len(vector_action[b]) // n_agents
            _m_s = len(memory[b]) // n_agents
            for i in range(n_agents):
                action = AgentActionProto(
                    vector_actions=vector_action[b][i * _a_s : (i + 1) * _a_s],
                    memories=memory[b][i * _m_s : (i + 1) * _m_s],
                    text_actions=text_action[b][i],
                )
                rl_in.agent_actions[b].value.extend([action])
                rl_in.command = 0
        return self.wrap_unity_input(rl_in)

    def _generate_reset_input(self, training, config) -> UnityRLInput:
        rl_in = UnityRLInput()
        rl_in.is_training = training
        rl_in.environment_parameters.CopyFrom(EnvironmentParametersProto())
        for key in config:
            rl_in.environment_parameters.float_parameters[key] = config[key]
        rl_in.command = 1
        return self.wrap_unity_input(rl_in)

    def send_academy_parameters(
        self, init_parameters: UnityRLInitializationInput
    ) -> UnityRLInitializationOutput:
        inputs = UnityInput()
        inputs.rl_initialization_input.CopyFrom(init_parameters)
        return self.communicator.initialize(inputs).rl_initialization_output

    def wrap_unity_input(self, rl_input: UnityRLInput) -> UnityOutput:
        result = UnityInput()
        result.rl_input.CopyFrom(rl_input)
        return result
