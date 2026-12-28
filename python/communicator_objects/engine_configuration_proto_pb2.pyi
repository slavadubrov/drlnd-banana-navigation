from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message

DESCRIPTOR: _descriptor.FileDescriptor

class EngineConfigurationProto(_message.Message):
    __slots__ = (
        "height",
        "quality_level",
        "show_monitor",
        "target_frame_rate",
        "time_scale",
        "width",
    )
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    QUALITY_LEVEL_FIELD_NUMBER: _ClassVar[int]
    TIME_SCALE_FIELD_NUMBER: _ClassVar[int]
    TARGET_FRAME_RATE_FIELD_NUMBER: _ClassVar[int]
    SHOW_MONITOR_FIELD_NUMBER: _ClassVar[int]
    width: int
    height: int
    quality_level: int
    time_scale: float
    target_frame_rate: int
    show_monitor: bool
    def __init__(
        self,
        width: int | None = ...,
        height: int | None = ...,
        quality_level: int | None = ...,
        time_scale: float | None = ...,
        target_frame_rate: int | None = ...,
        show_monitor: bool | None = ...,
    ) -> None: ...
