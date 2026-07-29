from pydantic import BaseModel


class BuilderRequest(BaseModel):
    """
    Request body for Builder Agent.
    """

    repo_url: str

    image_name: str

    registry_username: str = ""

    registry_password: str = ""

    push_image: bool = False