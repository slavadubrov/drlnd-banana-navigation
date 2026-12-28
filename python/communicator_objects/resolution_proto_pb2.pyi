from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message

DESCRIPTOR: _descriptor.FileDescriptor

class ResolutionProto(_message.Message):
    __slots__ = ("gray_scale", "height", "width")
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    GRAY_SCALE_FIELD_NUMBER: _ClassVar[int]
    width: int
    height: int
    gray_scale: bool
    def __init__(
        self,
        width: int | None = ...,
        height: int | None = ...,
        gray_scale: bool | None = ...,
    ) -> None: ...
