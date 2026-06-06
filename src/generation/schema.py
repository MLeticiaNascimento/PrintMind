#modelos estruturados

from typing import Literal, Union

from pydantic import BaseModel, Field


class Box(BaseModel):
    type: Literal["box"]

    width: float = Field(gt=0)
    depth: float = Field(gt=0)
    height: float = Field(gt=0)

    position: list[float]


class Cylinder(BaseModel):
    type: Literal["cylinder"]

    radius: float = Field(gt=0)
    height: float = Field(gt=0)

    position: list[float]


class Sphere(BaseModel):
    type: Literal["sphere"]

    radius: float = Field(gt=0)

    position: list[float]


class Cone(BaseModel):
    type: Literal["cone"]

    radius: float = Field(gt=0)
    height: float = Field(gt=0)

    position: list[float]


Primitive = Union[
    Box,
    Cylinder,
    Sphere,
    Cone
]


class Scene(BaseModel):
    model_name: str
    description: str
    objects: list[Primitive]