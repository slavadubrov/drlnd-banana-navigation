from collections.abc import Iterable as _Iterable
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from google.protobuf.internal import containers as _containers

from communicator_objects import (
    brain_parameters_proto_pb2 as _brain_parameters_proto_pb2,
)
from communicator_objects import (
    environment_parameters_proto_pb2 as _environment_parameters_proto_pb2,
)

DESCRIPTOR: _descriptor.FileDescriptor

class UnityRLInitializationOutput(_message.Message):
    __slots__ = (
        "brain_parameters",
        "environment_parameters",
        "log_path",
        "name",
        "version",
    )
    NAME_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    LOG_PATH_FIELD_NUMBER: _ClassVar[int]
    BRAIN_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    ENVIRONMENT_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    name: str
    version: str
    log_path: str
    brain_parameters: _containers.RepeatedCompositeFieldContainer[
        _brain_parameters_proto_pb2.BrainParametersProto
    ]
    environment_parameters: _environment_parameters_proto_pb2.EnvironmentParametersProto
    def __init__(
        self,
        name: str | None = ...,
        version: str | None = ...,
        log_path: str | None = ...,
        brain_parameters: _Iterable[
            _brain_parameters_proto_pb2.BrainParametersProto | _Mapping
        ]
        | None = ...,
        environment_parameters: _environment_parameters_proto_pb2.EnvironmentParametersProto
        | _Mapping
        | None = ...,
    ) -> None: ...
