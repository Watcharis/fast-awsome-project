from pydantic import BaseModel, Field
from typing import Any
from .common import CommonResponse

class Image(BaseModel):
    url: str
    name: str

class Item(BaseModel):
    name: str
    description: str | None = Field(default=None, examples=["A very nice Item"], title="The description of the item", max_length=300)
    price: float = Field(gt=0, description="The price must be greater than zero", examples=[35.4])
    tax: float | None = Field(default=None, examples=[3.2])
    tags: list[str] = Field(default=[])
    images: list[Image]=Field(default=[], max_length=2)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Foo",
                    "description": "A very nice Item",
                    "price": 35.4,
                    "tax": 3.2,
                    "images": [
                        {
                            "url": "http://example.com/baz.jpg",
                            "name": "The Foo live"
                        },
                        {
                            "url": "http://example.com/dave.jpg",
                            "name": "The Baz"
                        }
                    ],
                }
            ],
        },
    }


class ItemResponse(CommonResponse):
    data: Any | None = None
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "code": 200,
                    "status": "success",
                    "data": {
                        "name": "Foo",
                        "description": "A very nice Item",
                        "price": 35.4,
                        "tax": 3.2,
                        "images": [
                            {
                                "url": "http://example.com/baz.jpg",
                                "name": "The Foo live"
                            },
                            {
                                "url": "http://example.com/dave.jpg",
                                "name": "The Baz"
                            }
                        ]
                    }
                }
            ],
        },
    }