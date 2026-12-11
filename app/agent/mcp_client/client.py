import os
import logging
from strands.tools.mcp import MCPClient
from mcp_proxy_for_aws.client import aws_iam_streamablehttp_client

logger = logging.getLogger(__name__)

GATEWAY_URL = "https://fabsentinel-default-fabsentinelgateway-gsnfeh4zgf.gateway.bedrock-agentcore.us-east-1.amazonaws.com"

def get_gateway_mcp_client():
    url = os.environ.get(
        "AGENTCORE_GATEWAY_FABSENTINELGATEWAY_URL",
        GATEWAY_URL
    )

    return MCPClient(lambda: aws_iam_streamablehttp_client(
        endpoint=url.rstrip("/") + "/mcp",
        aws_service="bedrock-agentcore",
        aws_region="us-east-1"
    ))
