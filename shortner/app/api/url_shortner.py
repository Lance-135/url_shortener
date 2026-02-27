from typing import List
from uuid import UUID
from fastapi import APIRouter, Query, status, Depends
from fastapi.responses import JSONResponse, RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession
from app.decorators import handle_exceptions
from app.dependency import rate_limiter
from app.pydantic_models import UrlDataList, UrlRequest
from app.database import get_db
from fastapi import Request
from app.api.handler_functions import (
    create_alias,
    get_all_urls,
    get_click_data_for_alias,
    get_real_url,
)
from app.settings import settings

url_module = APIRouter()


@url_module.post("/shorten", status_code=status.HTTP_201_CREATED)
@handle_exceptions
async def shorten_url(
    url_request: UrlRequest,
    request: Request,
    rate_limiter=Depends(rate_limiter),
    db: AsyncSession = Depends(get_db),
):
    print("pressed shorten_url")

    # Extract user's ip address
    ip_address = request.client.host
    print(ip_address)
    url_str = str(url_request.url)
    alias = await create_alias(db=db, real_url=url_str, user_ip=ip_address)
    return JSONResponse(
        {"short_url": settings.DOMAIN + "/" + alias},
        status_code=status.HTTP_201_CREATED,
    )


@url_module.get("/{url_code}")
@handle_exceptions
async def redirect(
    url_code: str,
    rate_limiter=Depends(rate_limiter),
    db: AsyncSession = Depends(get_db),
):
    print(url_code)
    real_url = await get_real_url(db=db, alias=url_code)
    print(real_url)
    return RedirectResponse(
        url=real_url, status_code=status.HTTP_307_TEMPORARY_REDIRECT
    )


@url_module.get("/data/all", response_model=List[UrlDataList])
@handle_exceptions
async def get_all_short_urls(db: AsyncSession = Depends(get_db)):
    data = await get_all_urls(db=db)
    return data


@url_module.get("/data/{url_id}")
@handle_exceptions
async def get_click_data(url_id: UUID, db: AsyncSession = Depends(get_db)):
    data = await get_click_data_for_alias(db=db, alias_id=url_id)
    return JSONResponse({"data": data}, status_code=status.HTTP_200_OK)
