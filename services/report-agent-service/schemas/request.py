from pydantic import BaseModel

class ReportRequest(BaseModel):

    user_query: str

    sql_result: dict | None = None

    kpi_result: dict | None = None

    chart_result: dict | None = None