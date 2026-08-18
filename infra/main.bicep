param location string=resourceGroup().location
param prefix string
var unique=uniqueString(resourceGroup().id)
resource storage 'Microsoft.Storage/storageAccounts@2023-05-01'={name:'${prefix}${unique}';location:location;sku:{name:'Standard_LRS'};kind:'StorageV2';properties:{allowBlobPublicAccess:false;minimumTlsVersion:'TLS1_2'}}
resource cosmos 'Microsoft.DocumentDB/databaseAccounts@2024-05-15'={name:'${prefix}-cosmos-${unique}';location:location;kind:'GlobalDocumentDB';properties:{databaseAccountOfferType:'Standard';locations:[{locationName:location;failoverPriority:0}];consistencyPolicy:{defaultConsistencyLevel:'Session'}}}
resource bus 'Microsoft.ServiceBus/namespaces@2024-01-01'={name:'${prefix}-sb-${unique}';location:location;sku:{name:'Standard';tier:'Standard'}}
resource queue 'Microsoft.ServiceBus/namespaces/queues@2024-01-01'={parent:bus;name:'document-jobs';properties:{lockDuration:'PT1M';maxDeliveryCount:10;deadLetteringOnMessageExpiration:true}}
resource topic 'Microsoft.ServiceBus/namespaces/topics@2024-01-01'={parent:bus;name:'notifications';properties:{enablePartitioning:true}}
resource eventHubNs 'Microsoft.EventHub/namespaces@2024-01-01'={name:'${prefix}-eh-${unique}';location:location;sku:{name:'Standard';tier:'Standard';capacity:1}}
resource eventHub 'Microsoft.EventHub/namespaces/eventhubs@2024-01-01'={parent:eventHubNs;name:'audit';properties:{partitionCount:2;messageRetentionInDays:1}}
resource vault 'Microsoft.KeyVault/vaults@2023-07-01'={name:'${prefix}-kv-${unique}';location:location;properties:{tenantId:subscription().tenantId;sku:{family:'A';name:'standard'};enableRbacAuthorization:true;accessPolicies:[]}}
resource appconfig 'Microsoft.AppConfiguration/configurationStores@2024-05-01'={name:'${prefix}-cfg-${unique}';location:location;sku:{name:'standard'};properties:{disableLocalAuth:true}}
resource insights 'Microsoft.Insights/components@2020-02-02'={name:'${prefix}-appi-${unique}';location:location;kind:'web';properties:{Application_Type:'web'}}
output storageUrl string=storage.properties.primaryEndpoints.blob
output cosmosEndpoint string=cosmos.properties.documentEndpoint
