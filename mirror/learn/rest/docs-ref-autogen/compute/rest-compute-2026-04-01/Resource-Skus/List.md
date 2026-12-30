---
title: Resource Skus - List - REST API (Azure Compute) | Microsoft Learn
description: 'Learn more about Compute service - Gets the list of Microsoft.Compute SKUs available for your Subscription. '
canonicalUrl: https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2026-04-01
monikers:
- rest-compute-2026-04-01
platformId: 638cf122-3085-55db-0a44-cddec3369854
---

# Resource Skus - List

- Service:
    - Compute

- API Version:
    - 2021-07-01

Gets the list of Microsoft.Compute SKUs available for your Subscription.

```http
GET https://management.azure.com/subscriptions/{subscriptionId}/providers/Microsoft.Compute/skus?api-version=2021-07-01
```

 With optional parameters: 

```http
GET https://management.azure.com/subscriptions/{subscriptionId}/providers/Microsoft.Compute/skus?api-version=2021-07-01&$filter={$filter}&includeExtendedLocations={includeExtendedLocations}
```

## URI Parameters

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| subscriptionId | path | True | string <br>minLength: 1 | The ID of the target subscription. |
| api-version | query | True | string <br>minLength: 1 | The API version to use for this operation. |
| $filter | query |  | string | The filter to apply on the operation. Only **location** filter is supported currently. |
| includeExtendedLocations | query |  | string | To Include Extended Locations information or not in the response. |

## Responses

| Name | Type | Description |
| --- | --- | --- |
| 200 OK | ResourceSkusResult | The request has succeeded. |
| Other Status Codes | ErrorResponse | An unexpected error response. |

## Security

### azure\_auth

Azure Active Directory OAuth2 Flow.

Type:  oauth2Flow:  implicitAuthorization URL:  https://login.microsoftonline.com/common/oauth2/authorize

#### Scopes

| Name | Description |
| --- | --- |
| user\_impersonation | impersonate your user account |

## Examples

| Lists all available Resource SKUs |
| --- |
| Lists all available Resource SKUs for the specified region |
| Lists all available Resource SKUs with Extended Location information |

### Lists all available Resource SKUs

#### Sample request

# [HTTP](#tab/HTTP)
```http
GET https://management.azure.com/subscriptions/{subscription-id}/providers/Microsoft.Compute/skus?api-version=2021-07-01
```

# [Java](#tab/Java)
```java

/**
 * Samples for ResourceSkus List.
 */
public final class Main {
    /*
     * x-ms-original-file: 2021-07-01/skus/ListAvailableResourceSkus.json
     */
    /**
     * Sample code: Lists all available Resource SKUs.
     * 
     * @param manager Entry point to ComputeManager.
     */
    public static void listsAllAvailableResourceSKUs(com.azure.resourcemanager.compute.ComputeManager manager) {
        manager.serviceClient().getResourceSkus().list(null, null, com.azure.core.util.Context.NONE);
    }
}

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-java/blob/com.azure.resourcemanager+azure-resourcemanager-compute_2.63.3/sdk/compute/azure-resourcemanager-compute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

# [Python](#tab/Python)
```python
from azure.identity import DefaultAzureCredential

from azure.mgmt.compute import ComputeManagementClient

"""
# PREREQUISITES
    pip install azure-identity
    pip install azure-mgmt-compute
# USAGE
    python list_available_resource_skus.py

    Before run the sample, please set the values of the client ID, tenant ID and client secret
    of the AAD application as environment variables: AZURE_CLIENT_ID, AZURE_TENANT_ID,
    AZURE_CLIENT_SECRET. For more info about how to get the value, please see:
    https://docs.microsoft.com/azure/active-directory/develop/howto-create-service-principal-portal
"""

def main():
    client = ComputeManagementClient(
        credential=DefaultAzureCredential(),
        subscription_id="SUBSCRIPTION_ID",
    )

    response = client.resource_skus.list()
    for item in response:
        print(item)

# x-ms-original-file: 2021-07-01/skus/ListAvailableResourceSkus.json
if __name__ == "__main__":
    main()

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-python/blob/azure-mgmt-compute_39.1.0/sdk/compute/azure-mgmt-compute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

# [Go](#tab/Go)
```go
package armcompute_test

import (
	"context"
	"log"

	"github.com/Azure/azure-sdk-for-go/sdk/azidentity"
	"github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/compute/armcompute/v9"
)

// Generated from example definition: 2021-07-01/skus/ListAvailableResourceSkus.json
func ExampleResourceSKUsClient_NewListPager_listsAllAvailableResourceSkUs() {
	cred, err := azidentity.NewDefaultAzureCredential(nil)
	if err != nil {
		log.Fatalf("failed to obtain a credential: %v", err)
	}
	ctx := context.Background()
	clientFactory, err := armcompute.NewClientFactory("{subscription-id}", cred, nil)
	if err != nil {
		log.Fatalf("failed to create client: %v", err)
	}
	pager := clientFactory.NewResourceSKUsClient().NewListPager(nil)
	for pager.More() {
		page, err := pager.NextPage(ctx)
		if err != nil {
			log.Fatalf("failed to advance page: %v", err)
		}
		for _, v := range page.Value {
			// You could use page here. We use blank identifier for just demo purposes.
			_ = v
		}
		// If the HTTP response code is 200 as defined in example definition, your page structure would look as follows. Please pay attention that all the values in the output are fake values for just demo purposes.
		// page = armcompute.ResourceSKUsClientListResponse{
		// 	ResourceSKUsResult: armcompute.ResourceSKUsResult{
		// 		Value: []*armcompute.ResourceSKU{
		// 			{
		// 				ResourceType: to.Ptr("virtualMachines"),
		// 				Locations: []*string{
		// 					to.Ptr("westus"),
		// 				},
		// 				Capabilities: []*armcompute.ResourceSKUCapabilities{
		// 					{
		// 						Name: to.Ptr("MaxResourceVolumeMB"),
		// 						Value: to.Ptr("20480"),
		// 					},
		// 					{
		// 						Name: to.Ptr("OSVhdSizeMB"),
		// 						Value: to.Ptr("1047552"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUs"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("HyperVGenerations"),
		// 						Value: to.Ptr("V1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MemoryGB"),
		// 						Value: to.Ptr("0.75"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MaxDataDiskCount"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("LowPriorityCapable"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("PremiumIO"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUsAvailable"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("ACUs"),
		// 						Value: to.Ptr("50"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUsPerCore"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("EphemeralOSDiskSupported"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("AcceleratedNetworkingEnabled"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("RdmaEnabled"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MaxNetworkInterfaces"),
		// 						Value: to.Ptr("2"),
		// 					},
		// 				},
		// 				LocationInfo: []*armcompute.ResourceSKULocationInfo{
		// 					{
		// 						Location: to.Ptr("westus"),
		// 						Zones: []*string{
		// 							to.Ptr("2"),
		// 							to.Ptr("1"),
		// 						},
		// 						ZoneDetails: []*armcompute.ResourceSKUZoneDetails{
		// 							{
		// 								Name: []*string{
		// 									to.Ptr("2"),
		// 								},
		// 								Capabilities: []*armcompute.ResourceSKUCapabilities{
		// 									{
		// 										Name: to.Ptr("UltraSSDAvailable"),
		// 										Value: to.Ptr("True"),
		// 									},
		// 								},
		// 							},
		// 						},
		// 					},
		// 				},
		// 				Name: to.Ptr("Standard_A0"),
		// 				Tier: to.Ptr("Standard"),
		// 				Size: to.Ptr("A0"),
		// 				Family: to.Ptr("standardA0_A7Family"),
		// 			},
		// 			{
		// 				ResourceType: to.Ptr("virtualMachines"),
		// 				Locations: []*string{
		// 					to.Ptr("westus"),
		// 				},
		// 				Capabilities: []*armcompute.ResourceSKUCapabilities{
		// 					{
		// 						Name: to.Ptr("MaxResourceVolumeMB"),
		// 						Value: to.Ptr("71680"),
		// 					},
		// 					{
		// 						Name: to.Ptr("OSVhdSizeMB"),
		// 						Value: to.Ptr("1047552"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUs"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("HyperVGenerations"),
		// 						Value: to.Ptr("V1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MemoryGB"),
		// 						Value: to.Ptr("1.75"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MaxDataDiskCount"),
		// 						Value: to.Ptr("2"),
		// 					},
		// 					{
		// 						Name: to.Ptr("LowPriorityCapable"),
		// 						Value: to.Ptr("True"),
		// 					},
		// 					{
		// 						Name: to.Ptr("PremiumIO"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUsAvailable"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("ACUs"),
		// 						Value: to.Ptr("100"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUsPerCore"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("EphemeralOSDiskSupported"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("AcceleratedNetworkingEnabled"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("RdmaEnabled"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MaxNetworkInterfaces"),
		// 						Value: to.Ptr("2"),
		// 					},
		// 				},
		// 				LocationInfo: []*armcompute.ResourceSKULocationInfo{
		// 					{
		// 						Location: to.Ptr("westus"),
		// 						Zones: []*string{
		// 							to.Ptr("1"),
		// 							to.Ptr("2"),
		// 							to.Ptr("3"),
		// 						},
		// 					},
		// 				},
		// 				Name: to.Ptr("Standard_A1"),
		// 				Tier: to.Ptr("Standard"),
		// 				Size: to.Ptr("A1"),
		// 				Family: to.Ptr("standardA0_A7Family"),
		// 			},
		// 		},
		// 	},
		// }
	}
}

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-go/blob/sdk%2Fresourcemanager%2Fcompute%2Farmcompute%2Fv9.0.1/sdk/resourcemanager/compute/armcompute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

# [JavaScript](#tab/JavaScript)
```js
const { ComputeManagementClient } = require("@azure/arm-compute");
const { DefaultAzureCredential } = require("@azure/identity");

/**
 * This sample demonstrates how to gets the list of Microsoft.Compute SKUs available for your Subscription.
 *
 * @summary gets the list of Microsoft.Compute SKUs available for your Subscription.
 * x-ms-original-file: 2021-07-01/skus/ListAvailableResourceSkus.json
 */
async function listsAllAvailableResourceSKUs() {
  const credential = new DefaultAzureCredential();
  const subscriptionId = "{subscription-id}";
  const client = new ComputeManagementClient(credential, subscriptionId);
  const resArray = new Array();
  for await (const item of client.resourceSkus.list()) {
    resArray.push(item);
  }

  console.log(resArray);
}

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-js/blob/%40azure%2Farm-compute_25.3.1/sdk/compute/arm-compute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

# [dotnet](#tab/dotnet)
```csharp
using Azure;
using Azure.ResourceManager;
using System;
using System.Threading.Tasks;
using Azure.Core;
using Azure.Identity;
using Azure.ResourceManager.Compute.Models;
using Azure.ResourceManager.Resources;
using Azure.ResourceManager.Compute;

// Generated from example definition: specification/compute/resource-manager/Microsoft.Compute/Compute/stable/2021-07-01/examples/skus/ListAvailableResourceSkus.json
// this example is just showing the usage of "ResourceSkus_List" operation, for the dependent resources, they will have to be created separately.

// get your azure access token, for more details of how Azure SDK get your access token, please refer to https://learn.microsoft.com/en-us/dotnet/azure/sdk/authentication?tabs=command-line
TokenCredential cred = new DefaultAzureCredential();
// authenticate your client
ArmClient client = new ArmClient(cred);

// this example assumes you already have this SubscriptionResource created on azure
// for more information of creating SubscriptionResource, please refer to the document of SubscriptionResource
string subscriptionId = "{subscription-id}";
ResourceIdentifier subscriptionResourceId = SubscriptionResource.CreateResourceIdentifier(subscriptionId);
SubscriptionResource subscriptionResource = client.GetSubscriptionResource(subscriptionResourceId);

// invoke the operation and iterate over the result
await foreach (ComputeResourceSku item in subscriptionResource.GetComputeResourceSkusAsync())
{
    Console.WriteLine($"Succeeded: {item}");
}

Console.WriteLine("Succeeded");

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-net/blob/Azure.ResourceManager.Compute_1.15.0-beta.1/sdk/compute/Azure.ResourceManager.Compute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

---

#### Sample response

- Status code:
    - 200

```json
{
  "value": [
    {
      "resourceType": "virtualMachines",
      "locations": [
        "westus"
      ],
      "capabilities": [
        {
          "name": "MaxResourceVolumeMB",
          "value": "20480"
        },
        {
          "name": "OSVhdSizeMB",
          "value": "1047552"
        },
        {
          "name": "vCPUs",
          "value": "1"
        },
        {
          "name": "HyperVGenerations",
          "value": "V1"
        },
        {
          "name": "MemoryGB",
          "value": "0.75"
        },
        {
          "name": "MaxDataDiskCount",
          "value": "1"
        },
        {
          "name": "LowPriorityCapable",
          "value": "False"
        },
        {
          "name": "PremiumIO",
          "value": "False"
        },
        {
          "name": "vCPUsAvailable",
          "value": "1"
        },
        {
          "name": "ACUs",
          "value": "50"
        },
        {
          "name": "vCPUsPerCore",
          "value": "1"
        },
        {
          "name": "EphemeralOSDiskSupported",
          "value": "False"
        },
        {
          "name": "AcceleratedNetworkingEnabled",
          "value": "False"
        },
        {
          "name": "RdmaEnabled",
          "value": "False"
        },
        {
          "name": "MaxNetworkInterfaces",
          "value": "2"
        }
      ],
      "locationInfo": [
        {
          "location": "westus",
          "zones": [
            "2",
            "1"
          ],
          "zoneDetails": [
            {
              "Name": [
                "2"
              ],
              "capabilities": [
                {
                  "name": "UltraSSDAvailable",
                  "value": "True"
                }
              ]
            }
          ]
        }
      ],
      "name": "Standard_A0",
      "tier": "Standard",
      "size": "A0",
      "family": "standardA0_A7Family"
    },
    {
      "resourceType": "virtualMachines",
      "locations": [
        "westus"
      ],
      "capabilities": [
        {
          "name": "MaxResourceVolumeMB",
          "value": "71680"
        },
        {
          "name": "OSVhdSizeMB",
          "value": "1047552"
        },
        {
          "name": "vCPUs",
          "value": "1"
        },
        {
          "name": "HyperVGenerations",
          "value": "V1"
        },
        {
          "name": "MemoryGB",
          "value": "1.75"
        },
        {
          "name": "MaxDataDiskCount",
          "value": "2"
        },
        {
          "name": "LowPriorityCapable",
          "value": "True"
        },
        {
          "name": "PremiumIO",
          "value": "False"
        },
        {
          "name": "vCPUsAvailable",
          "value": "1"
        },
        {
          "name": "ACUs",
          "value": "100"
        },
        {
          "name": "vCPUsPerCore",
          "value": "1"
        },
        {
          "name": "EphemeralOSDiskSupported",
          "value": "False"
        },
        {
          "name": "AcceleratedNetworkingEnabled",
          "value": "False"
        },
        {
          "name": "RdmaEnabled",
          "value": "False"
        },
        {
          "name": "MaxNetworkInterfaces",
          "value": "2"
        }
      ],
      "locationInfo": [
        {
          "location": "westus",
          "zones": [
            "1",
            "2",
            "3"
          ]
        }
      ],
      "name": "Standard_A1",
      "tier": "Standard",
      "size": "A1",
      "family": "standardA0_A7Family"
    }
  ],
  "nextLink": null
}
```

### Lists all available Resource SKUs for the specified region

#### Sample request

# [HTTP](#tab/HTTP)
```http
GET https://management.azure.com/subscriptions/{subscription-id}/providers/Microsoft.Compute/skus?api-version=2021-07-01&$filter=location eq 'westus'
```

# [Java](#tab/Java)
```java

/**
 * Samples for ResourceSkus List.
 */
public final class Main {
    /*
     * x-ms-original-file: 2021-07-01/skus/ListAvailableResourceSkusForARegion.json
     */
    /**
     * Sample code: Lists all available Resource SKUs for the specified region.
     * 
     * @param manager Entry point to ComputeManager.
     */
    public static void
        listsAllAvailableResourceSKUsForTheSpecifiedRegion(com.azure.resourcemanager.compute.ComputeManager manager) {
        manager.serviceClient().getResourceSkus().list("location eq 'westus'", null, com.azure.core.util.Context.NONE);
    }
}

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-java/blob/com.azure.resourcemanager+azure-resourcemanager-compute_2.63.3/sdk/compute/azure-resourcemanager-compute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

# [Python](#tab/Python)
```python
from azure.identity import DefaultAzureCredential

from azure.mgmt.compute import ComputeManagementClient

"""
# PREREQUISITES
    pip install azure-identity
    pip install azure-mgmt-compute
# USAGE
    python list_available_resource_skus_for_aregion.py

    Before run the sample, please set the values of the client ID, tenant ID and client secret
    of the AAD application as environment variables: AZURE_CLIENT_ID, AZURE_TENANT_ID,
    AZURE_CLIENT_SECRET. For more info about how to get the value, please see:
    https://docs.microsoft.com/azure/active-directory/develop/howto-create-service-principal-portal
"""

def main():
    client = ComputeManagementClient(
        credential=DefaultAzureCredential(),
        subscription_id="SUBSCRIPTION_ID",
    )

    response = client.resource_skus.list()
    for item in response:
        print(item)

# x-ms-original-file: 2021-07-01/skus/ListAvailableResourceSkusForARegion.json
if __name__ == "__main__":
    main()

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-python/blob/azure-mgmt-compute_39.1.0/sdk/compute/azure-mgmt-compute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

# [Go](#tab/Go)
```go
package armcompute_test

import (
	"context"
	"log"

	"github.com/Azure/azure-sdk-for-go/sdk/azcore/to"
	"github.com/Azure/azure-sdk-for-go/sdk/azidentity"
	"github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/compute/armcompute/v9"
)

// Generated from example definition: 2021-07-01/skus/ListAvailableResourceSkusForARegion.json
func ExampleResourceSKUsClient_NewListPager_listsAllAvailableResourceSkUsForTheSpecifiedRegion() {
	cred, err := azidentity.NewDefaultAzureCredential(nil)
	if err != nil {
		log.Fatalf("failed to obtain a credential: %v", err)
	}
	ctx := context.Background()
	clientFactory, err := armcompute.NewClientFactory("{subscription-id}", cred, nil)
	if err != nil {
		log.Fatalf("failed to create client: %v", err)
	}
	pager := clientFactory.NewResourceSKUsClient().NewListPager(&armcompute.ResourceSKUsClientListOptions{
		Filter: to.Ptr("location eq 'westus'")})
	for pager.More() {
		page, err := pager.NextPage(ctx)
		if err != nil {
			log.Fatalf("failed to advance page: %v", err)
		}
		for _, v := range page.Value {
			// You could use page here. We use blank identifier for just demo purposes.
			_ = v
		}
		// If the HTTP response code is 200 as defined in example definition, your page structure would look as follows. Please pay attention that all the values in the output are fake values for just demo purposes.
		// page = armcompute.ResourceSKUsClientListResponse{
		// 	ResourceSKUsResult: armcompute.ResourceSKUsResult{
		// 		Value: []*armcompute.ResourceSKU{
		// 			{
		// 				ResourceType: to.Ptr("virtualMachines"),
		// 				Locations: []*string{
		// 					to.Ptr("westus"),
		// 				},
		// 				Capabilities: []*armcompute.ResourceSKUCapabilities{
		// 					{
		// 						Name: to.Ptr("MaxResourceVolumeMB"),
		// 						Value: to.Ptr("20480"),
		// 					},
		// 					{
		// 						Name: to.Ptr("OSVhdSizeMB"),
		// 						Value: to.Ptr("1047552"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUs"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("HyperVGenerations"),
		// 						Value: to.Ptr("V1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MemoryGB"),
		// 						Value: to.Ptr("0.75"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MaxDataDiskCount"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("LowPriorityCapable"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("PremiumIO"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUsAvailable"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("ACUs"),
		// 						Value: to.Ptr("50"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUsPerCore"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("EphemeralOSDiskSupported"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("AcceleratedNetworkingEnabled"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("RdmaEnabled"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MaxNetworkInterfaces"),
		// 						Value: to.Ptr("2"),
		// 					},
		// 				},
		// 				LocationInfo: []*armcompute.ResourceSKULocationInfo{
		// 					{
		// 						Location: to.Ptr("westus"),
		// 						Zones: []*string{
		// 							to.Ptr("2"),
		// 							to.Ptr("1"),
		// 						},
		// 						ZoneDetails: []*armcompute.ResourceSKUZoneDetails{
		// 							{
		// 								Name: []*string{
		// 									to.Ptr("2"),
		// 								},
		// 								Capabilities: []*armcompute.ResourceSKUCapabilities{
		// 									{
		// 										Name: to.Ptr("UltraSSDAvailable"),
		// 										Value: to.Ptr("True"),
		// 									},
		// 								},
		// 							},
		// 						},
		// 					},
		// 				},
		// 				Name: to.Ptr("Standard_A0"),
		// 				Tier: to.Ptr("Standard"),
		// 				Size: to.Ptr("A0"),
		// 				Family: to.Ptr("standardA0_A7Family"),
		// 			},
		// 			{
		// 				ResourceType: to.Ptr("virtualMachines"),
		// 				Locations: []*string{
		// 					to.Ptr("westus"),
		// 				},
		// 				Capabilities: []*armcompute.ResourceSKUCapabilities{
		// 					{
		// 						Name: to.Ptr("MaxResourceVolumeMB"),
		// 						Value: to.Ptr("71680"),
		// 					},
		// 					{
		// 						Name: to.Ptr("OSVhdSizeMB"),
		// 						Value: to.Ptr("1047552"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUs"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("HyperVGenerations"),
		// 						Value: to.Ptr("V1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MemoryGB"),
		// 						Value: to.Ptr("1.75"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MaxDataDiskCount"),
		// 						Value: to.Ptr("2"),
		// 					},
		// 					{
		// 						Name: to.Ptr("LowPriorityCapable"),
		// 						Value: to.Ptr("True"),
		// 					},
		// 					{
		// 						Name: to.Ptr("PremiumIO"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUsAvailable"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("ACUs"),
		// 						Value: to.Ptr("100"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUsPerCore"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("EphemeralOSDiskSupported"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("AcceleratedNetworkingEnabled"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("RdmaEnabled"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MaxNetworkInterfaces"),
		// 						Value: to.Ptr("2"),
		// 					},
		// 				},
		// 				LocationInfo: []*armcompute.ResourceSKULocationInfo{
		// 					{
		// 						Location: to.Ptr("westus"),
		// 						Zones: []*string{
		// 							to.Ptr("1"),
		// 							to.Ptr("2"),
		// 							to.Ptr("3"),
		// 						},
		// 					},
		// 				},
		// 				Name: to.Ptr("Standard_A1"),
		// 				Tier: to.Ptr("Standard"),
		// 				Size: to.Ptr("A1"),
		// 				Family: to.Ptr("standardA0_A7Family"),
		// 			},
		// 		},
		// 	},
		// }
	}
}

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-go/blob/sdk%2Fresourcemanager%2Fcompute%2Farmcompute%2Fv9.0.1/sdk/resourcemanager/compute/armcompute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

# [JavaScript](#tab/JavaScript)
```js
const { ComputeManagementClient } = require("@azure/arm-compute");
const { DefaultAzureCredential } = require("@azure/identity");

/**
 * This sample demonstrates how to gets the list of Microsoft.Compute SKUs available for your Subscription.
 *
 * @summary gets the list of Microsoft.Compute SKUs available for your Subscription.
 * x-ms-original-file: 2021-07-01/skus/ListAvailableResourceSkusForARegion.json
 */
async function listsAllAvailableResourceSKUsForTheSpecifiedRegion() {
  const credential = new DefaultAzureCredential();
  const subscriptionId = "{subscription-id}";
  const client = new ComputeManagementClient(credential, subscriptionId);
  const resArray = new Array();
  for await (const item of client.resourceSkus.list({ filter: "location eq 'westus'" })) {
    resArray.push(item);
  }

  console.log(resArray);
}

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-js/blob/%40azure%2Farm-compute_25.3.1/sdk/compute/arm-compute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

# [dotnet](#tab/dotnet)
```csharp
using Azure;
using Azure.ResourceManager;
using System;
using System.Threading.Tasks;
using Azure.Core;
using Azure.Identity;
using Azure.ResourceManager.Compute.Models;
using Azure.ResourceManager.Resources;
using Azure.ResourceManager.Compute;

// Generated from example definition: specification/compute/resource-manager/Microsoft.Compute/Compute/stable/2021-07-01/examples/skus/ListAvailableResourceSkusForARegion.json
// this example is just showing the usage of "ResourceSkus_List" operation, for the dependent resources, they will have to be created separately.

// get your azure access token, for more details of how Azure SDK get your access token, please refer to https://learn.microsoft.com/en-us/dotnet/azure/sdk/authentication?tabs=command-line
TokenCredential cred = new DefaultAzureCredential();
// authenticate your client
ArmClient client = new ArmClient(cred);

// this example assumes you already have this SubscriptionResource created on azure
// for more information of creating SubscriptionResource, please refer to the document of SubscriptionResource
string subscriptionId = "{subscription-id}";
ResourceIdentifier subscriptionResourceId = SubscriptionResource.CreateResourceIdentifier(subscriptionId);
SubscriptionResource subscriptionResource = client.GetSubscriptionResource(subscriptionResourceId);

// invoke the operation and iterate over the result
string filter = "location eq 'westus'";
await foreach (ComputeResourceSku item in subscriptionResource.GetComputeResourceSkusAsync(filter: filter))
{
    Console.WriteLine($"Succeeded: {item}");
}

Console.WriteLine("Succeeded");

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-net/blob/Azure.ResourceManager.Compute_1.15.0-beta.1/sdk/compute/Azure.ResourceManager.Compute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

---

#### Sample response

- Status code:
    - 200

```json
{
  "value": [
    {
      "resourceType": "virtualMachines",
      "locations": [
        "westus"
      ],
      "capabilities": [
        {
          "name": "MaxResourceVolumeMB",
          "value": "20480"
        },
        {
          "name": "OSVhdSizeMB",
          "value": "1047552"
        },
        {
          "name": "vCPUs",
          "value": "1"
        },
        {
          "name": "HyperVGenerations",
          "value": "V1"
        },
        {
          "name": "MemoryGB",
          "value": "0.75"
        },
        {
          "name": "MaxDataDiskCount",
          "value": "1"
        },
        {
          "name": "LowPriorityCapable",
          "value": "False"
        },
        {
          "name": "PremiumIO",
          "value": "False"
        },
        {
          "name": "vCPUsAvailable",
          "value": "1"
        },
        {
          "name": "ACUs",
          "value": "50"
        },
        {
          "name": "vCPUsPerCore",
          "value": "1"
        },
        {
          "name": "EphemeralOSDiskSupported",
          "value": "False"
        },
        {
          "name": "AcceleratedNetworkingEnabled",
          "value": "False"
        },
        {
          "name": "RdmaEnabled",
          "value": "False"
        },
        {
          "name": "MaxNetworkInterfaces",
          "value": "2"
        }
      ],
      "locationInfo": [
        {
          "location": "westus",
          "zones": [
            "2",
            "1"
          ],
          "zoneDetails": [
            {
              "Name": [
                "2"
              ],
              "capabilities": [
                {
                  "name": "UltraSSDAvailable",
                  "value": "True"
                }
              ]
            }
          ]
        }
      ],
      "name": "Standard_A0",
      "tier": "Standard",
      "size": "A0",
      "family": "standardA0_A7Family"
    },
    {
      "resourceType": "virtualMachines",
      "locations": [
        "westus"
      ],
      "capabilities": [
        {
          "name": "MaxResourceVolumeMB",
          "value": "71680"
        },
        {
          "name": "OSVhdSizeMB",
          "value": "1047552"
        },
        {
          "name": "vCPUs",
          "value": "1"
        },
        {
          "name": "HyperVGenerations",
          "value": "V1"
        },
        {
          "name": "MemoryGB",
          "value": "1.75"
        },
        {
          "name": "MaxDataDiskCount",
          "value": "2"
        },
        {
          "name": "LowPriorityCapable",
          "value": "True"
        },
        {
          "name": "PremiumIO",
          "value": "False"
        },
        {
          "name": "vCPUsAvailable",
          "value": "1"
        },
        {
          "name": "ACUs",
          "value": "100"
        },
        {
          "name": "vCPUsPerCore",
          "value": "1"
        },
        {
          "name": "EphemeralOSDiskSupported",
          "value": "False"
        },
        {
          "name": "AcceleratedNetworkingEnabled",
          "value": "False"
        },
        {
          "name": "RdmaEnabled",
          "value": "False"
        },
        {
          "name": "MaxNetworkInterfaces",
          "value": "2"
        }
      ],
      "locationInfo": [
        {
          "location": "westus",
          "zones": [
            "1",
            "2",
            "3"
          ]
        }
      ],
      "name": "Standard_A1",
      "tier": "Standard",
      "size": "A1",
      "family": "standardA0_A7Family"
    }
  ],
  "nextLink": null
}
```

### Lists all available Resource SKUs with Extended Location information

#### Sample request

# [HTTP](#tab/HTTP)
```http
GET https://management.azure.com/subscriptions/{subscription-id}/providers/Microsoft.Compute/skus?api-version=2021-07-01&includeExtendedLocations=true
```

# [Java](#tab/Java)
```java

/**
 * Samples for ResourceSkus List.
 */
public final class Main {
    /*
     * x-ms-original-file: 2021-07-01/skus/ListAvailableResourceSkusWithExtendedLocations.json
     */
    /**
     * Sample code: Lists all available Resource SKUs with Extended Location information.
     * 
     * @param manager Entry point to ComputeManager.
     */
    public static void listsAllAvailableResourceSKUsWithExtendedLocationInformation(
        com.azure.resourcemanager.compute.ComputeManager manager) {
        manager.serviceClient().getResourceSkus().list(null, "true", com.azure.core.util.Context.NONE);
    }
}

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-java/blob/com.azure.resourcemanager+azure-resourcemanager-compute_2.63.3/sdk/compute/azure-resourcemanager-compute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

# [Python](#tab/Python)
```python
from azure.identity import DefaultAzureCredential

from azure.mgmt.compute import ComputeManagementClient

"""
# PREREQUISITES
    pip install azure-identity
    pip install azure-mgmt-compute
# USAGE
    python list_available_resource_skus_with_extended_locations.py

    Before run the sample, please set the values of the client ID, tenant ID and client secret
    of the AAD application as environment variables: AZURE_CLIENT_ID, AZURE_TENANT_ID,
    AZURE_CLIENT_SECRET. For more info about how to get the value, please see:
    https://docs.microsoft.com/azure/active-directory/develop/howto-create-service-principal-portal
"""

def main():
    client = ComputeManagementClient(
        credential=DefaultAzureCredential(),
        subscription_id="SUBSCRIPTION_ID",
    )

    response = client.resource_skus.list()
    for item in response:
        print(item)

# x-ms-original-file: 2021-07-01/skus/ListAvailableResourceSkusWithExtendedLocations.json
if __name__ == "__main__":
    main()

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-python/blob/azure-mgmt-compute_39.1.0/sdk/compute/azure-mgmt-compute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

# [Go](#tab/Go)
```go
package armcompute_test

import (
	"context"
	"log"

	"github.com/Azure/azure-sdk-for-go/sdk/azcore/to"
	"github.com/Azure/azure-sdk-for-go/sdk/azidentity"
	"github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/compute/armcompute/v9"
)

// Generated from example definition: 2021-07-01/skus/ListAvailableResourceSkusWithExtendedLocations.json
func ExampleResourceSKUsClient_NewListPager_listsAllAvailableResourceSkUsWithExtendedLocationInformation() {
	cred, err := azidentity.NewDefaultAzureCredential(nil)
	if err != nil {
		log.Fatalf("failed to obtain a credential: %v", err)
	}
	ctx := context.Background()
	clientFactory, err := armcompute.NewClientFactory("{subscription-id}", cred, nil)
	if err != nil {
		log.Fatalf("failed to create client: %v", err)
	}
	pager := clientFactory.NewResourceSKUsClient().NewListPager(&armcompute.ResourceSKUsClientListOptions{
		IncludeExtendedLocations: to.Ptr("true")})
	for pager.More() {
		page, err := pager.NextPage(ctx)
		if err != nil {
			log.Fatalf("failed to advance page: %v", err)
		}
		for _, v := range page.Value {
			// You could use page here. We use blank identifier for just demo purposes.
			_ = v
		}
		// If the HTTP response code is 200 as defined in example definition, your page structure would look as follows. Please pay attention that all the values in the output are fake values for just demo purposes.
		// page = armcompute.ResourceSKUsClientListResponse{
		// 	ResourceSKUsResult: armcompute.ResourceSKUsResult{
		// 		Value: []*armcompute.ResourceSKU{
		// 			{
		// 				ResourceType: to.Ptr("virtualMachines"),
		// 				Locations: []*string{
		// 					to.Ptr("westus"),
		// 				},
		// 				Capabilities: []*armcompute.ResourceSKUCapabilities{
		// 					{
		// 						Name: to.Ptr("MaxResourceVolumeMB"),
		// 						Value: to.Ptr("20480"),
		// 					},
		// 					{
		// 						Name: to.Ptr("OSVhdSizeMB"),
		// 						Value: to.Ptr("1047552"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUs"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("HyperVGenerations"),
		// 						Value: to.Ptr("V1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MemoryGB"),
		// 						Value: to.Ptr("0.75"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MaxDataDiskCount"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("LowPriorityCapable"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("PremiumIO"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUsAvailable"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("ACUs"),
		// 						Value: to.Ptr("50"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUsPerCore"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("EphemeralOSDiskSupported"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("AcceleratedNetworkingEnabled"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("RdmaEnabled"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MaxNetworkInterfaces"),
		// 						Value: to.Ptr("2"),
		// 					},
		// 				},
		// 				LocationInfo: []*armcompute.ResourceSKULocationInfo{
		// 					{
		// 						Location: to.Ptr("westus"),
		// 						Zones: []*string{
		// 							to.Ptr("2"),
		// 							to.Ptr("1"),
		// 						},
		// 						ZoneDetails: []*armcompute.ResourceSKUZoneDetails{
		// 							{
		// 								Name: []*string{
		// 									to.Ptr("2"),
		// 								},
		// 								Capabilities: []*armcompute.ResourceSKUCapabilities{
		// 									{
		// 										Name: to.Ptr("UltraSSDAvailable"),
		// 										Value: to.Ptr("True"),
		// 									},
		// 								},
		// 							},
		// 						},
		// 					},
		// 				},
		// 				Name: to.Ptr("Standard_A0"),
		// 				Tier: to.Ptr("Standard"),
		// 				Size: to.Ptr("A0"),
		// 				Family: to.Ptr("standardA0_A7Family"),
		// 			},
		// 			{
		// 				ResourceType: to.Ptr("virtualMachines"),
		// 				Locations: []*string{
		// 					to.Ptr("westus"),
		// 				},
		// 				Capabilities: []*armcompute.ResourceSKUCapabilities{
		// 					{
		// 						Name: to.Ptr("MaxResourceVolumeMB"),
		// 						Value: to.Ptr("71680"),
		// 					},
		// 					{
		// 						Name: to.Ptr("OSVhdSizeMB"),
		// 						Value: to.Ptr("1047552"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUs"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("HyperVGenerations"),
		// 						Value: to.Ptr("V1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MemoryGB"),
		// 						Value: to.Ptr("1.75"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MaxDataDiskCount"),
		// 						Value: to.Ptr("2"),
		// 					},
		// 					{
		// 						Name: to.Ptr("LowPriorityCapable"),
		// 						Value: to.Ptr("True"),
		// 					},
		// 					{
		// 						Name: to.Ptr("PremiumIO"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUsAvailable"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("ACUs"),
		// 						Value: to.Ptr("100"),
		// 					},
		// 					{
		// 						Name: to.Ptr("vCPUsPerCore"),
		// 						Value: to.Ptr("1"),
		// 					},
		// 					{
		// 						Name: to.Ptr("EphemeralOSDiskSupported"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("AcceleratedNetworkingEnabled"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("RdmaEnabled"),
		// 						Value: to.Ptr("False"),
		// 					},
		// 					{
		// 						Name: to.Ptr("MaxNetworkInterfaces"),
		// 						Value: to.Ptr("2"),
		// 					},
		// 				},
		// 				LocationInfo: []*armcompute.ResourceSKULocationInfo{
		// 					{
		// 						Location: to.Ptr("westus"),
		// 						Zones: []*string{
		// 							to.Ptr("1"),
		// 							to.Ptr("2"),
		// 							to.Ptr("3"),
		// 						},
		// 					},
		// 					{
		// 						Location: to.Ptr("westus"),
		// 						ExtendedLocations: []*string{
		// 							to.Ptr("Las Vegas"),
		// 							to.Ptr("Seattle"),
		// 							to.Ptr("Portland"),
		// 						},
		// 						Type: to.Ptr(armcompute.ExtendedLocationTypeEdgeZone),
		// 					},
		// 				},
		// 				Name: to.Ptr("Standard_A1"),
		// 				Tier: to.Ptr("Standard"),
		// 				Size: to.Ptr("A1"),
		// 				Family: to.Ptr("standardA0_A7Family"),
		// 			},
		// 		},
		// 	},
		// }
	}
}

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-go/blob/sdk%2Fresourcemanager%2Fcompute%2Farmcompute%2Fv9.0.1/sdk/resourcemanager/compute/armcompute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

# [JavaScript](#tab/JavaScript)
```js
const { ComputeManagementClient } = require("@azure/arm-compute");
const { DefaultAzureCredential } = require("@azure/identity");

/**
 * This sample demonstrates how to gets the list of Microsoft.Compute SKUs available for your Subscription.
 *
 * @summary gets the list of Microsoft.Compute SKUs available for your Subscription.
 * x-ms-original-file: 2021-07-01/skus/ListAvailableResourceSkusWithExtendedLocations.json
 */
async function listsAllAvailableResourceSKUsWithExtendedLocationInformation() {
  const credential = new DefaultAzureCredential();
  const subscriptionId = "{subscription-id}";
  const client = new ComputeManagementClient(credential, subscriptionId);
  const resArray = new Array();
  for await (const item of client.resourceSkus.list({ includeExtendedLocations: "true" })) {
    resArray.push(item);
  }

  console.log(resArray);
}

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-js/blob/%40azure%2Farm-compute_25.3.1/sdk/compute/arm-compute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

# [dotnet](#tab/dotnet)
```csharp
using Azure;
using Azure.ResourceManager;
using System;
using System.Threading.Tasks;
using Azure.Core;
using Azure.Identity;
using Azure.ResourceManager.Compute.Models;
using Azure.ResourceManager.Resources;
using Azure.ResourceManager.Compute;

// Generated from example definition: specification/compute/resource-manager/Microsoft.Compute/Compute/stable/2021-07-01/examples/skus/ListAvailableResourceSkusWithExtendedLocations.json
// this example is just showing the usage of "ResourceSkus_List" operation, for the dependent resources, they will have to be created separately.

// get your azure access token, for more details of how Azure SDK get your access token, please refer to https://learn.microsoft.com/en-us/dotnet/azure/sdk/authentication?tabs=command-line
TokenCredential cred = new DefaultAzureCredential();
// authenticate your client
ArmClient client = new ArmClient(cred);

// this example assumes you already have this SubscriptionResource created on azure
// for more information of creating SubscriptionResource, please refer to the document of SubscriptionResource
string subscriptionId = "{subscription-id}";
ResourceIdentifier subscriptionResourceId = SubscriptionResource.CreateResourceIdentifier(subscriptionId);
SubscriptionResource subscriptionResource = client.GetSubscriptionResource(subscriptionResourceId);

// invoke the operation and iterate over the result
string includeExtendedLocations = "true";
await foreach (ComputeResourceSku item in subscriptionResource.GetComputeResourceSkusAsync(includeExtendedLocations: includeExtendedLocations))
{
    Console.WriteLine($"Succeeded: {item}");
}

Console.WriteLine("Succeeded");

```

To use the Azure SDK library in your project, see [this documentation](https://github.com/Azure/azure-sdk-for-net/blob/Azure.ResourceManager.Compute_1.15.0-beta.1/sdk/compute/Azure.ResourceManager.Compute/README.md). To provide feedback on this code sample, [open a GitHub issue](https://github.com/Azure/azure-rest-api-specs-examples/issues/new?assignees=&amp;labels=&amp;template=sample_issue_report.yml&amp;title=%5bSample%20Issue%5d)

---

#### Sample response

- Status code:
    - 200

```json
{
  "value": [
    {
      "resourceType": "virtualMachines",
      "locations": [
        "westus"
      ],
      "capabilities": [
        {
          "name": "MaxResourceVolumeMB",
          "value": "20480"
        },
        {
          "name": "OSVhdSizeMB",
          "value": "1047552"
        },
        {
          "name": "vCPUs",
          "value": "1"
        },
        {
          "name": "HyperVGenerations",
          "value": "V1"
        },
        {
          "name": "MemoryGB",
          "value": "0.75"
        },
        {
          "name": "MaxDataDiskCount",
          "value": "1"
        },
        {
          "name": "LowPriorityCapable",
          "value": "False"
        },
        {
          "name": "PremiumIO",
          "value": "False"
        },
        {
          "name": "vCPUsAvailable",
          "value": "1"
        },
        {
          "name": "ACUs",
          "value": "50"
        },
        {
          "name": "vCPUsPerCore",
          "value": "1"
        },
        {
          "name": "EphemeralOSDiskSupported",
          "value": "False"
        },
        {
          "name": "AcceleratedNetworkingEnabled",
          "value": "False"
        },
        {
          "name": "RdmaEnabled",
          "value": "False"
        },
        {
          "name": "MaxNetworkInterfaces",
          "value": "2"
        }
      ],
      "locationInfo": [
        {
          "location": "westus",
          "zones": [
            "2",
            "1"
          ],
          "zoneDetails": [
            {
              "Name": [
                "2"
              ],
              "capabilities": [
                {
                  "name": "UltraSSDAvailable",
                  "value": "True"
                }
              ]
            }
          ]
        }
      ],
      "name": "Standard_A0",
      "tier": "Standard",
      "size": "A0",
      "family": "standardA0_A7Family"
    },
    {
      "resourceType": "virtualMachines",
      "locations": [
        "westus"
      ],
      "capabilities": [
        {
          "name": "MaxResourceVolumeMB",
          "value": "71680"
        },
        {
          "name": "OSVhdSizeMB",
          "value": "1047552"
        },
        {
          "name": "vCPUs",
          "value": "1"
        },
        {
          "name": "HyperVGenerations",
          "value": "V1"
        },
        {
          "name": "MemoryGB",
          "value": "1.75"
        },
        {
          "name": "MaxDataDiskCount",
          "value": "2"
        },
        {
          "name": "LowPriorityCapable",
          "value": "True"
        },
        {
          "name": "PremiumIO",
          "value": "False"
        },
        {
          "name": "vCPUsAvailable",
          "value": "1"
        },
        {
          "name": "ACUs",
          "value": "100"
        },
        {
          "name": "vCPUsPerCore",
          "value": "1"
        },
        {
          "name": "EphemeralOSDiskSupported",
          "value": "False"
        },
        {
          "name": "AcceleratedNetworkingEnabled",
          "value": "False"
        },
        {
          "name": "RdmaEnabled",
          "value": "False"
        },
        {
          "name": "MaxNetworkInterfaces",
          "value": "2"
        }
      ],
      "locationInfo": [
        {
          "location": "westus",
          "zones": [
            "1",
            "2",
            "3"
          ]
        },
        {
          "location": "westus",
          "extendedLocations": [
            "Las Vegas",
            "Seattle",
            "Portland"
          ],
          "type": "EdgeZone"
        }
      ],
      "name": "Standard_A1",
      "tier": "Standard",
      "size": "A1",
      "family": "standardA0_A7Family"
    }
  ],
  "nextLink": null
}
```

## Definitions

| Name | Description |
| --- | --- |
| ErrorAdditionalInfo | The resource management error additional info. |
| ErrorDetail | The error detail. |
| ErrorResponse | Error response |
| ExtendedLocationType | The type of the extended location. |
| ResourceSku | Describes an available Compute SKU. |
| ResourceSkuCapabilities | Describes The SKU capabilities object. |
| ResourceSkuCapacity | Describes scaling information of a SKU. |
| ResourceSkuCapacityScaleType | The scale type applicable to the sku. |
| ResourceSkuCosts | Describes metadata for retrieving price info. |
| ResourceSkuLocationInfo | Describes an available Compute SKU Location Information. |
| ResourceSkuRestrictionInfo | Describes an available Compute SKU Restriction Information. |
| ResourceSkuRestrictions | Describes scaling information of a SKU. |
| ResourceSkuRestrictionsReasonCode | The reason for restriction. |
| ResourceSkuRestrictionsType | The type of restrictions. |
| ResourceSkusResult | The List Resource Skus operation response. |
| ResourceSkuZoneDetails | Describes The zonal capabilities of a SKU. |

### ErrorAdditionalInfo

Object

The resource management error additional info.

| Name | Type | Description |
| --- | --- | --- |
| info | object | The additional info. |
| type | string | The additional info type. |

### ErrorDetail

Object

The error detail.

| Name | Type | Description |
| --- | --- | --- |
| additionalInfo | ErrorAdditionalInfo[] | The error additional info. |
| code | string | The error code. |
| details | ErrorDetail[] | The error details. |
| message | string | The error message. |
| target | string | The error target. |

### ErrorResponse

Object

Error response

| Name | Type | Description |
| --- | --- | --- |
| error | ErrorDetail | The error object. |

### ExtendedLocationType

Enumeration

The type of the extended location.

| Value | Description |
| --- | --- |
| EdgeZone |  |

### ResourceSku

Object

Describes an available Compute SKU.

| Name | Type | Description |
| --- | --- | --- |
| apiVersions | string[] | The api versions that support this SKU. |
| capabilities | ResourceSkuCapabilities[] | A name value pair to describe the capability. |
| capacity | ResourceSkuCapacity | Specifies the number of virtual machines in the scale set. |
| costs | ResourceSkuCosts[] | Metadata for retrieving price info. |
| family | string | The Family of this particular SKU. |
| kind | string | The Kind of resources that are supported in this SKU. |
| locationInfo | ResourceSkuLocationInfo[] | A list of locations and availability zones in those locations where the SKU is available. |
| locations | string[] | The set of locations that the SKU is available. |
| name | string | The name of SKU. |
| resourceType | string | The type of resource the SKU applies to. |
| restrictions | ResourceSkuRestrictions[] | The restrictions because of which SKU cannot be used. This is empty if there are no restrictions. |
| size | string | The Size of the SKU. |
| tier | string | Specifies the tier of virtual machines in a scale set. Possible Values:**Standard** **Basic** |

### ResourceSkuCapabilities

Object

Describes The SKU capabilities object.

| Name | Type | Description |
| --- | --- | --- |
| name | string | An invariant to describe the feature. |
| value | string | An invariant if the feature is measured by quantity. |

### ResourceSkuCapacity

Object

Describes scaling information of a SKU.

| Name | Type | Description |
| --- | --- | --- |
| default | integer (int64) | The default capacity. |
| maximum | integer (int64) | The maximum capacity that can be set. |
| minimum | integer (int64) | The minimum capacity. |
| scaleType | ResourceSkuCapacityScaleType | The scale type applicable to the sku. |

### ResourceSkuCapacityScaleType

Enumeration

The scale type applicable to the sku.

| Value | Description |
| --- | --- |
| Automatic |  |
| Manual |  |
| None |  |

### ResourceSkuCosts

Object

Describes metadata for retrieving price info.

| Name | Type | Description |
| --- | --- | --- |
| extendedUnit | string | An invariant to show the extended unit. |
| meterID | string | Used for querying price from commerce. |
| quantity | integer (int64) | The multiplier is needed to extend the base metered cost. |

### ResourceSkuLocationInfo

Object

Describes an available Compute SKU Location Information.

| Name | Type | Description |
| --- | --- | --- |
| extendedLocations | string[] | The names of extended locations. |
| location | string | Location of the SKU |
| type | ExtendedLocationType | The type of the extended location. |
| zoneDetails | ResourceSkuZoneDetails[] | Details of capabilities available to a SKU in specific zones. |
| zones | string[] | List of availability zones where the SKU is supported. |

### ResourceSkuRestrictionInfo

Object

Describes an available Compute SKU Restriction Information.

| Name | Type | Description |
| --- | --- | --- |
| locations | string[] | Locations where the SKU is restricted |
| zones | string[] | List of availability zones where the SKU is restricted. |

### ResourceSkuRestrictions

Object

Describes scaling information of a SKU.

| Name | Type | Description |
| --- | --- | --- |
| reasonCode | ResourceSkuRestrictionsReasonCode | The reason for restriction. |
| restrictionInfo | ResourceSkuRestrictionInfo | The information about the restriction where the SKU cannot be used. |
| type | ResourceSkuRestrictionsType | The type of restrictions. |
| values | string[] | The value of restrictions. If the restriction type is set to location. This would be different locations where the SKU is restricted. |

### ResourceSkuRestrictionsReasonCode

Enumeration

The reason for restriction.

| Value | Description |
| --- | --- |
| QuotaId |  |
| NotAvailableForSubscription |  |

### ResourceSkuRestrictionsType

Enumeration

The type of restrictions.

| Value | Description |
| --- | --- |
| Location |  |
| Zone |  |

### ResourceSkusResult

Object

The List Resource Skus operation response.

| Name | Type | Description |
| --- | --- | --- |
| nextLink | string (uri) | The link to the next page of items |
| value | ResourceSku[] | The ResourceSku items on this page |

### ResourceSkuZoneDetails

Object

Describes The zonal capabilities of a SKU.

| Name | Type | Description |
| --- | --- | --- |
| Name | string[] | The set of zones that the SKU is available in with the specified capabilities. |
| capabilities | ResourceSkuCapabilities[] | A list of capabilities that are available for the SKU in the specified list of zones. |

---

## Other Supported Versions

- [rest-compute-2017-03-30](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2017-03-30&accept=text/markdown)
- [rest-compute-2017-09-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2017-09-01&accept=text/markdown)
- [rest-compute-2017-12-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2017-12-01&accept=text/markdown)
- [rest-compute-2018-06-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2018-06-01&accept=text/markdown)
- [rest-compute-2018-10-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2018-10-01&accept=text/markdown)
- [rest-compute-2019-04-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2019-04-01&accept=text/markdown)
- [rest-compute-2019-07-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2019-07-01&accept=text/markdown)
- [rest-compute-2019-11-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2019-11-01&accept=text/markdown)
- [rest-compute-2019-12-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2019-12-01&accept=text/markdown)
- [rest-compute-2020-05-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2020-05-01&accept=text/markdown)
- [rest-compute-2020-06-30](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2020-06-30&accept=text/markdown)
- [rest-compute-2020-09-30](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2020-09-30&accept=text/markdown)
- [rest-compute-2020-12-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2020-12-01&accept=text/markdown)
- [rest-compute-2021-03-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2021-03-01&accept=text/markdown)
- [rest-compute-2021-04-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2021-04-01&accept=text/markdown)
- [rest-compute-2021-07-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2021-07-01&accept=text/markdown)
- [rest-compute-2021-08-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2021-08-01&accept=text/markdown)
- [rest-compute-2021-10-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2021-10-01&accept=text/markdown)
- [rest-compute-2021-11-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2021-11-01&accept=text/markdown)
- [rest-compute-2021-12-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2021-12-01&accept=text/markdown)
- [rest-compute-2022-03-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2022-03-01&accept=text/markdown)
- [rest-compute-2022-03-02](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2022-03-02&accept=text/markdown)
- [rest-compute-2022-04-04](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2022-04-04&accept=text/markdown)
- [rest-compute-2022-07-02](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2022-07-02&accept=text/markdown)
- [rest-compute-2022-08-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2022-08-01&accept=text/markdown)
- [rest-compute-2022-09-04](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2022-09-04&accept=text/markdown)
- [rest-compute-2022-11-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2022-11-01&accept=text/markdown)
- [rest-compute-2023-03-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2023-03-01&accept=text/markdown)
- [rest-compute-2023-04-02](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2023-04-02&accept=text/markdown)
- [rest-compute-2023-07-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2023-07-01&accept=text/markdown)
- [rest-compute-2023-09-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2023-09-01&accept=text/markdown)
- [rest-compute-2023-10-02](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2023-10-02&accept=text/markdown)
- [rest-compute-2024-03-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2024-03-01&accept=text/markdown)
- [rest-compute-2024-03-02](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2024-03-02&accept=text/markdown)
- [rest-compute-2024-07-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2024-07-01&accept=text/markdown)
- [rest-compute-2024-11-04](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2024-11-04&accept=text/markdown)
- [rest-compute-2025-01-02](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2025-01-02&accept=text/markdown)
- [rest-compute-2025-02-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2025-02-01&accept=text/markdown)
- [rest-compute-2025-04-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2025-04-01&accept=text/markdown)
- [rest-compute-2025-11-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2025-11-01&accept=text/markdown)
- [rest-compute-2026-03-01](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2026-03-01&accept=text/markdown)
- [rest-compute-2026-03-02](https://learn.microsoft.com/en-us/rest/api/compute/resource-skus/list?view=rest-compute-2026-03-02&accept=text/markdown)
