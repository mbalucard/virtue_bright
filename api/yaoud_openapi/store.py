"""
"""

from httpx2 import AsyncClient
from typing import Optional, List

from configs.api_configes import yaoud_env

base_url = f"{yaoud_env.get('url')}/open"
TTL = yaoud_env.get('timeout', 30)


async def query_store_list(
    authorization: str,
    tenant_id: int,
    enterprise_ids: List,
    enterprise_id: Optional[int] = None,
    current: Optional[int] = 1,
    size: Optional[int] = 10,
    store_code: Optional[str] = None,
    store_name: Optional[str] = None,
    update_start_time: Optional[str] = None,
    update_end_time: Optional[str] = None,
):
    """
    查询门店列表
    Args:
        authorization: 认证信息
        tenant_id: 租户ID
        enterprise_ids: 企业ID列表
        enterprise_id: 企业ID
        current: 当前页
        size: 每页大小
        store_code: 门店编码
        store_name: 门店名称
        update_start_time: 更新开始时间
            - 格式: yyyy-mm-dd hh:mm:ss
        update_end_time: 更新结束时间
            - 格式: yyyy-mm-dd hh:mm:ss
    Returns:
        dict: 门店列表
    """
    url = "/store/queryList"
    headers = {
        "Authorization": authorization,
        "Client-Tom": "Y",
        "Content-Type": "application/json",
    }
    payload = {
        "tenantId": tenant_id,
        "enterpriseIdList": enterprise_ids,
        "enterpriseId": enterprise_id,
        "current": current,
        "size": size,
        "code": store_code,
        "name": store_name,
        "updateStartTime": update_start_time,
        "updateEndTime": update_end_time,
    }
    async with AsyncClient(base_url=base_url) as client:
        response = await client.post(
            url, headers=headers, json=payload, timeout=TTL
        )
    return response.json()
