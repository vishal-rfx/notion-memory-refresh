from pydantic import BaseModel


class PageIDCheckInput(BaseModel):
    is_page_id_in_input: bool
    page_id: str

class EmailModel(BaseModel):
    subject: str
    html_body: str