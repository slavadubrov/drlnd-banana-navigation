from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message

from communicator_objects import header_pb2 as _header_pb2
from communicator_objects import unity_input_pb2 as _unity_input_pb2
from communicator_objects import unity_output_pb2 as _unity_output_pb2

DESCRIPTOR: _descriptor.FileDescriptor

class UnityMessage(_message.Message):
    __slots__ = ("header", "unity_input", "unity_output")
    HEADER_FIELD_NUMBER: _ClassVar[int]
    UNITY_OUTPUT_FIELD_NUMBER: _ClassVar[int]
    UNITY_INPUT_FIELD_NUMBER: _ClassVar[int]
    header: _header_pb2.Header
    unity_output: _unity_output_pb2.UnityOutput
    unity_input: _unity_input_pb2.UnityInput
    def __init__(
        self,
        header: _header_pb2.Header | _Mapping | None = ...,
        unity_output: _unity_output_pb2.UnityOutput | _Mapping | None = ...,
        unity_input: _unity_input_pb2.UnityInput | _Mapping | None = ...,
    ) -> None: ...
