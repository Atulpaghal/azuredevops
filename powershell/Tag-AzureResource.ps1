param (
    [Parameter(Mandatory = $true)]
    [string]$ResourceGroupName,

    [Parameter(Mandatory = $true)]
    [string]$ResourceName,

    [Parameter(Mandatory = $true)]
    [string]$ResourceType,

    [Parameter(Mandatory = $true)]
    [string]$Purpose,

    [Parameter(Mandatory = $true)]
    [string]$Role,

    [Parameter(Mandatory = $true)]
    [string]$DeploymentType,

    [Parameter(Mandatory = $true)]
    [string]$Owner,

    [Parameter(Mandatory = $true)]
    [string]$Environment
)

# Connect to Azure (assumes already authenticated in DevOps pipeline)
Write-Host "Tagging resource: $ResourceName in $ResourceGroupName"

# Create hashtable of tags
$tags = @{
    "Purpose and Role" = "$Purpose - $Role"
    "Deployment type"  = $DeploymentType
    "Owner"            = $Owner
    "Environment"      = $Environment
}

# Set tags
Set-AzResource -ResourceGroupName $ResourceGroupName `
               -ResourceType $ResourceType `
               -ResourceName $ResourceName `
               -Tag $tags `
               -Force

Write-Host "Resource tagged successfully."
