from collections.abc import Iterable as _Iterable
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from google.protobuf.internal import containers as _containers

from communicator_objects import brain_type_proto_pb2 as _brain_type_proto_pb2
from communicator_objects import resolution_proto_pb2 as _resolution_proto_pb2
from communicator_objects import space_type_proto_pb2 as _space_type_proto_pb2

DESCRIPTOR: _descriptor.FileDescriptor

class BrainParametersProto(_message.Message):
    __slots__ = (
        "brain_name",
        "brain_type",
        "camera_resolutions",
        "num_stacked_vector_observations",
        "vector_action_descriptions",
        "vector_action_size",
        "vector_action_space_type",
        "vector_observation_size",
        "vector_observation_space_type",
    )
    VECTOR_OBSERVATION_SIZE_FIELD_NUMBER: _ClassVar[int]
    NUM_STACKED_VECTOR_OBSERVATIONS_FIELD_NUMBER: _ClassVar[int]
    VECTOR_ACTION_SIZE_FIELD_NUMBER: _ClassVar[int]
    CAMERA_RESOLUTIONS_FIELD_NUMBER: _ClassVar[int]
    VECTOR_ACTION_DESCRIPTIONS_FIELD_NUMBER: _ClassVar[int]
    VECTOR_ACTION_SPACE_TYPE_FIELD_NUMBER: _ClassVar[int]
    VECTOR_OBSERVATION_SPACE_TYPE_FIELD_NUMBER: _ClassVar[int]
    BRAIN_NAME_FIELD_NUMBER: _ClassVar[int]
    BRAIN_TYPE_FIELD_NUMBER: _ClassVar[int]
    vector_observation_size: int
    num_stacked_vector_observations: int
    vector_action_size: int
    camera_resolutions: _containers.RepeatedCompositeFieldContainer[
        _resolution_proto_pb2.ResolutionProto
    ]
    vector_action_descriptions: _containers.RepeatedScalarFieldContainer[str]
    vector_action_space_type: _space_type_proto_pb2.SpaceTypeProto
    vector_observation_space_type: _space_type_proto_pb2.SpaceTypeProto
    brain_name: str
    brain_type: _brain_type_proto_pb2.BrainTypeProto
    def __init__(
        self,
        vector_observation_size: int | None = ...,
        num_stacked_vector_observations: int | None = ...,
        vector_action_size: int | None = ...,
        camera_resolutions: _Iterable[_resolution_proto_pb2.ResolutionProto | _Mapping]
        | None = ...,
        vector_action_descriptions: _Iterable[str] | None = ...,
        vector_action_space_type: _space_type_proto_pb2.SpaceTypeProto
        | str
        | None = ...,
        vector_observation_space_type: _space_type_proto_pb2.SpaceTypeProto
        | str
        | None = ...,
        brain_name: str | None = ...,
        brain_type: _brain_type_proto_pb2.BrainTypeProto | str | None = ...,
    ) -> None: ...
