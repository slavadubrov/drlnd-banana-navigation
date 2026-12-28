from collections.abc import Iterable as _Iterable
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from google.protobuf.internal import containers as _containers

from communicator_objects import agent_action_proto_pb2 as _agent_action_proto_pb2
from communicator_objects import command_proto_pb2 as _command_proto_pb2
from communicator_objects import (
    environment_parameters_proto_pb2 as _environment_parameters_proto_pb2,
)

DESCRIPTOR: _descriptor.FileDescriptor

class UnityRLInput(_message.Message):
    __slots__ = ("agent_actions", "command", "environment_parameters", "is_training")
    class ListAgentActionProto(_message.Message):
        __slots__ = ("value",)
        VALUE_FIELD_NUMBER: _ClassVar[int]
        value: _containers.RepeatedCompositeFieldContainer[
            _agent_action_proto_pb2.AgentActionProto
        ]
        def __init__(
            self,
            value: _Iterable[_agent_action_proto_pb2.AgentActionProto | _Mapping]
            | None = ...,
        ) -> None: ...

    class AgentActionsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: UnityRLInput.ListAgentActionProto
        def __init__(
            self,
            key: str | None = ...,
            value: UnityRLInput.ListAgentActionProto | _Mapping | None = ...,
        ) -> None: ...

    AGENT_ACTIONS_FIELD_NUMBER: _ClassVar[int]
    ENVIRONMENT_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    IS_TRAINING_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    agent_actions: _containers.MessageMap[str, UnityRLInput.ListAgentActionProto]
    environment_parameters: _environment_parameters_proto_pb2.EnvironmentParametersProto
    is_training: bool
    command: _command_proto_pb2.CommandProto
    def __init__(
        self,
        agent_actions: _Mapping[str, UnityRLInput.ListAgentActionProto] | None = ...,
        environment_parameters: _environment_parameters_proto_pb2.EnvironmentParametersProto
        | _Mapping
        | None = ...,
        is_training: bool | None = ...,
        command: _command_proto_pb2.CommandProto | str | None = ...,
    ) -> None: ...
