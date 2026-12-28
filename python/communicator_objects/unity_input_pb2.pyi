from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message

from communicator_objects import (
    unity_rl_initialization_input_pb2 as _unity_rl_initialization_input_pb2,
)
from communicator_objects import unity_rl_input_pb2 as _unity_rl_input_pb2

DESCRIPTOR: _descriptor.FileDescriptor

class UnityInput(_message.Message):
    __slots__ = ("custom_data_input", "rl_initialization_input", "rl_input")
    RL_INPUT_FIELD_NUMBER: _ClassVar[int]
    RL_INITIALIZATION_INPUT_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_DATA_INPUT_FIELD_NUMBER: _ClassVar[int]
    rl_input: _unity_rl_input_pb2.UnityRLInput
    rl_initialization_input: (
        _unity_rl_initialization_input_pb2.UnityRLInitializationInput
    )
    custom_data_input: int
    def __init__(
        self,
        rl_input: _unity_rl_input_pb2.UnityRLInput | _Mapping | None = ...,
        rl_initialization_input: _unity_rl_initialization_input_pb2.UnityRLInitializationInput
        | _Mapping
        | None = ...,
        custom_data_input: int | None = ...,
    ) -> None: ...
