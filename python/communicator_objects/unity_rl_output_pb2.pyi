from collections.abc import Iterable as _Iterable
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from google.protobuf.internal import containers as _containers

from communicator_objects import agent_info_proto_pb2 as _agent_info_proto_pb2

DESCRIPTOR: _descriptor.FileDescriptor

class UnityRLOutput(_message.Message):
    __slots__ = ("agentInfos", "global_done")
    class ListAgentInfoProto(_message.Message):
        __slots__ = ("value",)
        VALUE_FIELD_NUMBER: _ClassVar[int]
        value: _containers.RepeatedCompositeFieldContainer[
            _agent_info_proto_pb2.AgentInfoProto
        ]
        def __init__(
            self,
            value: _Iterable[_agent_info_proto_pb2.AgentInfoProto | _Mapping]
            | None = ...,
        ) -> None: ...

    class AgentInfosEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: UnityRLOutput.ListAgentInfoProto
        def __init__(
            self,
            key: str | None = ...,
            value: UnityRLOutput.ListAgentInfoProto | _Mapping | None = ...,
        ) -> None: ...

    GLOBAL_DONE_FIELD_NUMBER: _ClassVar[int]
    AGENTINFOS_FIELD_NUMBER: _ClassVar[int]
    global_done: bool
    agentInfos: _containers.MessageMap[str, UnityRLOutput.ListAgentInfoProto]
    def __init__(
        self,
        global_done: bool | None = ...,
        agentInfos: _Mapping[str, UnityRLOutput.ListAgentInfoProto] | None = ...,
    ) -> None: ...
