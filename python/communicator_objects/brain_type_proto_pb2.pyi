from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper

DESCRIPTOR: _descriptor.FileDescriptor

class BrainTypeProto(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    Player: _ClassVar[BrainTypeProto]
    Heuristic: _ClassVar[BrainTypeProto]
    External: _ClassVar[BrainTypeProto]
    Internal: _ClassVar[BrainTypeProto]

Player: BrainTypeProto
Heuristic: BrainTypeProto
External: BrainTypeProto
Internal: BrainTypeProto
