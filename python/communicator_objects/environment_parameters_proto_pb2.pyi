from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from google.protobuf.internal import containers as _containers

DESCRIPTOR: _descriptor.FileDescriptor

class EnvironmentParametersProto(_message.Message):
    __slots__ = ("float_parameters",)
    class FloatParametersEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: float
        def __init__(
            self, key: str | None = ..., value: float | None = ...
        ) -> None: ...

    FLOAT_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    float_parameters: _containers.ScalarMap[str, float]
    def __init__(self, float_parameters: _Mapping[str, float] | None = ...) -> None: ...
