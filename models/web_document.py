from pydantic import BaseModel, Field

class WebDocument(BaseModel):
    """
    A model representing a web document with its URL and content.
    """
    title: str = Field(description="The title of the web document.")
    source_url: str = Field(description="The URL of the web document.")
    source_type: str = Field(default="web", description="The type of the source (e.g., 'news', 'blog', 'research').")
    summary: str = Field(description="A brief summary of the web document.")
    content: str = Field(description="The content of the web document.")
    topics: list[str] = Field(default_factory=list, description="A list of topics related to the web document.")
    authors: str | None = None
    published_date: str | None = None
