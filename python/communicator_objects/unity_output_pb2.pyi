from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message

from communicator_objects import (
    unity_rl_initialization_output_pb2 as _unity_rl_initialization_output_pb2,
)
from communicator_objects import unity_rl_output_pb2 as _unity_rl_output_pb2

DESCRIPTOR: _descriptor.FileDescriptor

class UnityOutput(_message.Message):
    __slots__ = ("custom_data_output", "rl_initialization_output", "rl_output")
    RL_OUTPUT_FIELD_NUMBER: _ClassVar[int]
    RL_INITIALIZATION_OUTPUT_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_DATA_OUTPUT_FIELD_NUMBER: _ClassVar[int]
    rl_output: _unity_rl_output_pb2.UnityRLOutput
    rl_initialization_output: (
        _unity_rl_initialization_output_pb2.UnityRLInitializationOutput
    )
    custom_data_output: str
    def __init__(
        self,
        rl_output: _unity_rl_output_pb2.UnityRLOutput | _Mapping | None = ...,
        rl_initialization_output: _unity_rl_initialization_output_pb2.UnityRLInitializationOutput
        | _Mapping
        | None = ...,
        custom_data_output: str | None = ...,
    ) -> None: ...
