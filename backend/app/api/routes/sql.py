from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.tools.sql_tool import SQLTool

router = APIRouter()


class DirectSQLRequest(BaseModel):
    sql_query: str = Field(min_length=1, max_length=2000)


@router.post("/sql/execute")
def execute_direct_sql(req: DirectSQLRequest):
    try:
        return SQLTool.execute_sql(req.sql_query)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
