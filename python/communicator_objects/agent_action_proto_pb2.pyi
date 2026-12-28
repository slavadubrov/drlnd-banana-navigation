from collections.abc import Iterable as _Iterable
from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from google.protobuf.internal import containers as _containers

DESCRIPTOR: _descriptor.FileDescriptor

class AgentActionProto(_message.Message):
    __slots__ = ("memories", "text_actions", "vector_actions")
    VECTOR_ACTIONS_FIELD_NUMBER: _ClassVar[int]
    TEXT_ACTIONS_FIELD_NUMBER: _ClassVar[int]
    MEMORIES_FIELD_NUMBER: _ClassVar[int]
    vector_actions: _containers.RepeatedScalarFieldContainer[float]
    text_actions: str
    memories: _containers.RepeatedScalarFieldContainer[float]
    def __init__(
        self,
        vector_actions: _Iterable[float] | None = ...,
        text_actions: str | None = ...,
        memories: _Iterable[float] | None = ...,
    ) -> None: ...
