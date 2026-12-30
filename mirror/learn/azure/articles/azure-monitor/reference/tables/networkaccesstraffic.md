---
title: Azure Monitor Logs reference - NetworkAccessTraffic - Azure Monitor | Microsoft Learn
description: Reference for NetworkAccessTraffic table in Azure Monitor Logs.
canonicalUrl: https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/networkaccesstraffic
platformId: ea7e6bb2-9046-d75a-5888-438588bdaeec
---

# Azure Monitor Logs reference - NetworkAccessTraffic - Azure Monitor

This table is part of Identity and Network Access, which contains Network Traffic Access logs. These logs can be leveraged for policy, risk, and traffic management, as well as to monitor users experience.

## Table attributes

| Attribute | Value |
| --- | --- |
| **Resource types** | - |
| **Categories** | Security, Network, IT & Management Tools |
| **Solutions** | LogManagement |
| **Basic** table support | Yes |
| **Auxiliary / Lake** table support | Yes |
| **DCR workspace transformation** support | Yes |
| **Ingestion API** support | No |
| **Sample Queries** | - |

## Columns

| Column | Type | Description |
| --- | --- | --- |
| AccessType | string | Type of accessed application. Access type options: QuickAccess, PrivateAccess. |
| Action | string | The action taken on the network session. Allowed, Denied, Redirect. |
| AgenticSessionId | string | The identifier of the agentic session associated with the traffic. |
| AgentPlatform | string | The platform hosting the AI agent that initiated the transaction. Local, BedrockAws, MicrosoftFoundry, MicrosoftCopilotStudio. Populated for agentic traffic only; null otherwise. |
| AgentTypeId | string | The identifier of the agent type associated with the traffic. |
| AgentTypeName | string | The name of the agent type associated with the traffic. |
| AgentVersion | string | The version of the agent connecting. |
| AgentVirtualId | string | The virtual identifier of the agent associated with the traffic. |
| AIAgentId | string | The unique identifier of the AI agent associated with the traffic. |
| AIAgentName | string | The name of the AI agent associated with the traffic. |
| AIDetectionConfidence | int | Confidence level of the AI detection result. |
| AIDetectionEvidence | string | Evidence details for the AI detection result. |
| AppId | string | Destination Application ID accessed in Azure AD during the transaction. |
| ApplicationObjectId | string | Microsoft Entra directory object ID of the Enterprise Application. Distinct from AppId (the application appId/clientId). Applies to Private Access traffic only; null for other transaction types. |
| AppLoginDeviceId | string | Identifier of the device associated with the transaction. Applies to Private Access traffic only; null for other transaction types. |
| AppLoginUserId | string | Identifier of the login user associated with the transaction. Applies to Private Access traffic only; null for other transaction types. |
| AppSegmentId | string | Destination Application segment ID from Azure AD accessed during the transaction. |
| \_BilledSize | real | The record size in bytes |
| CloudAppActivity | string | The activity performed in the cloud application. |
| CloudAppCatalogId | string | The id of the application in the saas application catalog. |
| CloudAppCategories | string | The category list of the cloud application (i.e social media, search, generative AI). |
| CloudAppCategory | string | The category of the cloud application (i.e social media, search, generative AI). |
| CloudAppComplianceScore | int | The compliance score of the application. |
| CloudAppGeneralScore | int | The general score of the application. |
| CloudAppLegalScore | int | The legal score of the application. |
| CloudAppLoginUser | string | The username that was used to log into the application. |
| CloudAppName | string | The name of the application (i.e chatGPT, SalesForce, Bing). |
| CloudAppRiskScore | int | The risk score of the application. |
| CloudAppSecurityScore | int | The security score of the cloud application. |
| CloudAppSubActivity | string | The sub-activity performed in the cloud application. |
| ConnectionCreatedTime | datetime | The date and time (UTC) when the connection associated with the traffic was created. |
| ConnectionId | string | Unique identifier representing the connection this traffic log was initiated from. |
| ConnectionStatus | string | Status of a connection. Status options: Open, Active, Closed. |
| ConnectorGroupId | string | Identifier of the connector group that served the Private Access transaction. Applies to Private Access traffic only; null for other transaction types. |
| ConnectorId | string | Private access connector ID. |
| ConnectorIp | string | Private access connector IP. |
| ConnectorName | string | Private access connector name. |
| CustomHeaders | dynamic | The custom HTTP headers applied to the transaction, as a JSON array where each element contains HeaderName, PreviousValue and NewValue. |
| Description | string | Additional details describing the traffic. |
| DestinationFqdn | string | The destination device hostname, including domain information when available. |
| DestinationIp | string | The IP address of the connection or session destination. |
| DestinationPort | int | The destination IP port. |
| DestinationUrl | string | The Url link of the connection or session destination. |
| DestinationWebCategories | string | The destination FQDN's Web Categories. |
| DeviceCategory | string | Device type the transaction originated from. Client, Branch, Secure Enterprise Browser. |
| DeviceId | string | The ID of the source device as reported in the record. |
| DeviceOperatingSystem | string | The client connecting operating system type. |
| DeviceOperatingSystemVersion | string | The client connecting operating system version. |
| DnsQueryName | string | The domain name requested in the DNS query. |
| DnsRecordType | string | The type of DNS record requested. |
| DnsResponseCode | string | The response code returned for the DNS query. |
| DnsResponseOrigin | string | The origin of the DNS response for the traffic. Possible values: Cache, Onprem. |
| DnsResponseTime | long | The DNS response time reported by the DNS proxy. |
| DnsTtl | long | The time to live reported for the DNS response. |
| FilteringProfileId | string | The ID of the Filtering Profile associated with the action performed on traffic. |
| FilteringProfileName | string | The name of the Filtering Profile associated with the action performed on traffic. |
| HttpMethod | string | The http method used in the request. |
| HttpRequestContentType | string | The content type specified in the HTTP request header. |
| HttpResponseContentType | string | The content type specified in the HTTP response header. |
| HttpUserAgent | string | The user agent string from the HTTP request header. |
| InitiatingProcessName | string | The process initiating the traffic transaction. |
| IsAgentic | bool | Indicates whether the traffic was detected as agentic. |
| \_IsBillable | string | Specifies whether ingesting the data is billable. When \_IsBillable is `false` ingestion isn't billed to your Azure account |
| IsTokenAgentic | bool | Indicates whether the token used in the traffic was issued to an AI agent. |
| KerberosClientName | string | Name associated with client during authentication. |
| KerberosErrorCode | int | Kerberos error code (0-81). See KerberosErrorCodeName for corresponding error name. |
| KerberosErrorCodeName | string | Kerberos error code name. Possible values: KDC\_ERR\_NONE (0), KDC\_ERR\_NAME\_EXP (1), KDC\_ERR\_SERVICE\_EXP (2), KDC\_ERR\_BAD\_PVNO (3), KDC\_ERR\_C\_OLD\_MAST\_KVNO (4), KDC\_ERR\_S\_OLD\_MAST\_KVNO (5), KDC\_ERR\_C\_PRINCIPAL\_UNKNOWN (6), KDC\_ERR\_S\_PRINCIPAL\_UNKNOWN (7), KDC\_ERR\_PRINCIPAL\_NOT\_UNIQUE (8), KDC\_ERR\_NULL\_KEY (9), KDC\_ERR\_CANNOT\_POSTDATE (10), KDC\_ERR\_NEVER\_VALID (11), KDC\_ERR\_POLICY (12), KDC\_ERR\_BADOPTION (13), KDC\_ERR\_ETYPE\_NOSUPP (14), KDC\_ERR\_SUMTYPE\_NOSUPP (15), KDC\_ERR\_PADATA\_TYPE\_NOSUPP (16), KDC\_ERR\_TRTYPE\_NOSUPP (17), KDC\_ERR\_CLIENT\_REVOKED (18), KDC\_ERR\_SERVICE\_REVOKED (19), KDC\_ERR\_TGT\_REVOKED (20), KDC\_ERR\_CLIENT\_NOTYET (21), KDC\_ERR\_SERVICE\_NOTYET (22), KDC\_ERR\_KEY\_EXPIRED (23), KDC\_ERR\_PREAUTH\_FAILED (24), KDC\_ERR\_PREAUTH\_REQUIRED (25), KDC\_ERR\_SERVER\_NOMATCH (26), KDC\_ERR\_MUST\_USE\_USER2USER (27), KDC\_ERR\_PATH\_NOT\_ACCEPTED (28), KDC\_ERR\_SVC\_UNAVAILABLE (29), KRB\_AP\_ERR\_BAD\_INTEGRITY (31), KRB\_AP\_ERR\_TKT\_EXPIRED (32), KRB\_AP\_ERR\_TKT\_NYV (33), KRB\_AP\_ERR\_REPEAT (34), KRB\_AP\_ERR\_NOT\_US (35), KRB\_AP\_ERR\_BADMATCH (36), KRB\_AP\_ERR\_SKEW (37), KRB\_AP\_ERR\_BADADDR (38), KRB\_AP\_ERR\_BADVERSION (39), KRB\_AP\_ERR\_MSG\_TYPE (40), KRB\_AP\_ERR\_MODIFIED (41), KRB\_AP\_ERR\_BADORDER (42), KRB\_AP\_ERR\_BADKEYVER (44), KRB\_AP\_ERR\_NOKEY (45), KRB\_AP\_ERR\_MUT\_FAIL (46), KRB\_AP\_ERR\_BADDIRECTION (47), KRB\_AP\_ERR\_METHOD (48), KRB\_AP\_ERR\_BADSEQ (49), KRB\_AP\_ERR\_INAPP\_CKSUM (50), KRB\_AP\_PATH\_NOT\_ACCEPTED (51), KRB\_ERR\_RESPONSE\_TOO\_BIG (52), KRB\_ERR\_GENERIC (60), KRB\_ERR\_FIELD\_TOOLONG (61), KDC\_ERR\_CLIENT\_NOT\_TRUSTED (62), KDC\_ERR\_KDC\_NOT\_TRUSTED (63), KDC\_ERR\_INVALID\_SIG (64), KDC\_ERR\_DH\_KEY\_PARAMETERS\_NOT\_ACCEPTED (65), KDC\_ERR\_CERTIFICATE\_MISMATCH (66), KRB\_AP\_ERR\_NO\_TGT (67), KDC\_ERR\_WRONG\_REALM (68), KRB\_AP\_ERR\_USER\_TO\_USER\_REQUIRED (69), KDC\_ERR\_CANT\_VERIFY\_CERTIFICATE (70), KDC\_ERR\_INVALID\_CERTIFICATE (71), KDC\_ERR\_REVOKED\_CERTIFICATE (72), KDC\_ERR\_REVOCATION\_STATUS\_UNKNOWN (73), KDC\_ERR\_REVOCATION\_STATUS\_UNAVAILABLE (74), KDC\_ERR\_CLIENT\_NAME\_MISMATCH (75), KDC\_ERR\_KDC\_NAME\_MISMATCH (76), KDC\_ERR\_INCONSISTENT\_KEY\_PURPOSE (77), KDC\_ERR\_DIGEST\_IN\_CERT\_NOT\_ACCEPTED (78), KDC\_ERR\_PA\_CHECKSUM\_MUST\_BE\_INCLUDED (79), KDC\_ERR\_DIGEST\_IN\_SIGNED\_DATA\_NOT\_ACCEPTED (80), KDC\_ERR\_PUBLIC\_KEY\_ENCRYPTION\_NOT\_SUPPORTED (81). |
| KerberosErrorText | string | Kerberos error text description. |
| KerberosMsgType | string | Kerberos message type number (AS/TGS). Possible values: 10 (AS\_REQ), 11 (AS\_REP), 12 (TGS\_REQ), 13 (TGS\_REP). |
| KerberosNonce | int | Random number for request/reply matching. |
| McpPrimitiveName | string | The name of the MCP tool, resource, or prompt invoked (for example, delete\_file). |
| McpProtocolVersion | string | The negotiated MCP protocol version (for example, 2025-06-18). |
| NetworkProtocol | string | The network protocol, IPv6 or IPv4. |
| OnPremAccount | string | Client principal name requesting the ticket. |
| OriginHeader | string | The origin header value. |
| PolicyId | string | The ID of the policy for which the request was denied by its rule. |
| PolicyName | string | The name of the filtering policy associated with the action performed on traffic. |
| PolicyRuleId | string | The ID of the rule for which the request was denied by. |
| PolicyType | string | The type of policy that evaluated the traffic. Possible values: mcpFirewall, promptProtection, threatIntelligence, webContentFiltering. |
| ProcessArgs | string | The process arguments associated with the network request. |
| ProcessingRegion | string | Region where the request was processed by the backend service. |
| ProcessTree | string | The process tree associated with the network request. |
| Realm | string | Kerberos realm of the target service. |
| ReceivedBytes | long | The number of bytes received. |
| RedirectDestination | string | The destination the transaction was redirected to. Populated when the action taken on the network session is Redirect; null otherwise. |
| ReferrerHeader | string | The Referer header value. |
| RemoteNetworkId | string | The ID from which traffic was sent or received, providing visibility into the origin of the traffic. |
| ResolvedIp | string | The IP address or addresses returned for the DNS query, preserved as a string. |
| ResourceTenantId | string | Tenant ID that owns the resource. |
| ResponseCode | int | The response code returned from the server. |
| RuleName | string | The name of the rule associated with the action performed on traffic. |
| SecurityPrincipalType | string | The type of the security principal that initiated the transaction. User, Device. |
| SentBytes | long | The number of bytes sent. |
| ServicePrincipalName | string | Target service the client is trying to access. |
| SessionId | string | Unique identifier representing the session. |
| SourceIp | string | The IP address from which the connection or session originated. |
| SourcePort | int | The IP port from which the connection originated. |
| SourceSystem | string | The type of agent the event was collected by. For example, `OpsManager` for Windows agent, either direct connect or Operations Manager, `Linux` for all Linux agents, or `Azure` for Azure Diagnostics |
| TenantId | string | The Log Analytics workspace ID |
| ThreatType | string | The identified threat type associated with the traffic. |
| TimeGenerated | datetime | The date and time (UTC) that the event was generated. |
| TlsAction | string | The TLS action taken on the traffic. |
| TlsPolicyId | string | The unique token identifier of the TLS policy applied to the traffic. |
| TlsPolicyName | string | The name for the TLS policy applied to the traffic. |
| TlsRuleId | string | The unique identifier of the TLS rule applied to the traffic. |
| TlsRuleName | string | The name of the TLS rule applied to the traffic. |
| TlsStatus | string | The status of the Tls option. |
| Token3PExpiry | datetime | The expiry date of the access token used to access the private access application. |
| Token3PIssuedAt | datetime | The issued date of the access token used to access the private access application. |
| Token3PUniqueId | string | The unique token identifier of the access token used to access the private access application. |
| Token3PValidFrom | datetime | The validity date of the access token used to access the private access application. |
| TrafficType | string | The type of the target destination traffic. |
| TransactionId | string | Unique identifier that representing a roundtrip of request response. |
| TransportProtocol | string | The IP protocol used by the connection or session as listed in IANA protocol assignment. |
| Type | string | The name of the table |
| UniqueTokenId | string | The unique token identifier. |
| UserId | string | A machine-readable, alphanumeric, unique representation of the source user. |
| UserPrincipalName | string | The source username, including domain information when available. |
| VendorNames | string | The name of the vendors who detected the threat. |
| XForwardedFor | string | X-Forwarded-For header of the HTTP request. |