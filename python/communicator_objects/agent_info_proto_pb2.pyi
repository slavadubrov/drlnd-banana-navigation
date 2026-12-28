from collections.abc import Iterable as _Iterable
from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from google.protobuf.internal import containers as _containers

DESCRIPTOR: _descriptor.FileDescriptor

class AgentInfoProto(_message.Message):
    __slots__ = (
        "done",
        "id",
        "max_step_reached",
        "memories",
        "reward",
        "stacked_vector_observation",
        "stored_text_actions",
        "stored_vector_actions",
        "text_observation",
        "visual_observations",
    )
    STACKED_VECTOR_OBSERVATION_FIELD_NUMBER: _ClassVar[int]
    VISUAL_OBSERVATIONS_FIELD_NUMBER: _ClassVar[int]
    TEXT_OBSERVATION_FIELD_NUMBER: _ClassVar[int]
    STORED_VECTOR_ACTIONS_FIELD_NUMBER: _ClassVar[int]
    STORED_TEXT_ACTIONS_FIELD_NUMBER: _ClassVar[int]
    MEMORIES_FIELD_NUMBER: _ClassVar[int]
    REWARD_FIELD_NUMBER: _ClassVar[int]
    DONE_FIELD_NUMBER: _ClassVar[int]
    MAX_STEP_REACHED_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    stacked_vector_observation: _containers.RepeatedScalarFieldContainer[float]
    visual_observations: _containers.RepeatedScalarFieldContainer[bytes]
    text_observation: str
    stored_vector_actions: _containers.RepeatedScalarFieldContainer[float]
    stored_text_actions: str
    memories: _containers.RepeatedScalarFieldContainer[float]
    reward: float
    done: bool
    max_step_reached: bool
    id: int
    def __init__(
        self,
        stacked_vector_observation: _Iterable[float] | None = ...,
        visual_observations: _Iterable[bytes] | None = ...,
        text_observation: str | None = ...,
        stored_vector_actions: _Iterable[float] | None = ...,
        stored_text_actions: str | None = ...,
        memories: _Iterable[float] | None = ...,
        reward: float | None = ...,
        done: bool | None = ...,
        max_step_reached: bool | None = ...,
        id: int | None = ...,
    ) -> None: ...
