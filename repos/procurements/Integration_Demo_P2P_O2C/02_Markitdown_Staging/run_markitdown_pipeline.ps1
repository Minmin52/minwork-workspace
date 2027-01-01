# Reproducible markitdown conversion pipeline for Integration_Demo_P2P_O2C
# Runs markitdown CLI on Management V3 local assets and fetched external research documents.
$ErrorActionPreference = "Stop"

$ProjectRoot = "D:\Workspace\repos\procurements"
$DemoRoot = Join-Path $ProjectRoot "Integration_Demo_P2P_O2C"
$RawDir = Join-Path $DemoRoot "01_Raw_Research"
$ExtDir = Join-Path $RawDir "External_Sources"
$StageDir = Join-Path $DemoRoot "02_Markitdown_Staging"

if (-not (Test-Path $StageDir)) {
    New-Item -ItemType Directory -Path $StageDir -Force | Out-Null
}

$Jobs = @(
    @{
        source_id = "S-MGMT-V3-PDF"
        origin_type = "markitdown_local"
        input = Join-Path $ProjectRoot "Management\Current\Management_Roadmap_V3_Operations_Manager_2026-11-09\Roadmap_Operations_Manager_V3.pdf"
        output = Join-Path $StageDir "MGMT_Roadmap_V3_PDF.md"
        title = "Operations Manager Roadmap V3 (PDF)"
        owner = "Management V3 library"
    },
    @{
        source_id = "S-MGMT-MINDMAP-PDF"
        origin_type = "markitdown_local"
        input = Join-Path $ProjectRoot "Management\Current\Management_Roadmap_V3_Operations_Manager_2026-11-09\Mindmap_Operations_Manager_V3.pdf"
        output = Join-Path $StageDir "MGMT_Mindmap_V3_PDF.md"
        title = "Operations Manager Mindmap V3 (PDF)"
        owner = "Management V3 library"
    },
    @{
        source_id = "S-MGMT-VISUAL-XLSX"
        origin_type = "markitdown_local"
        input = Join-Path $ProjectRoot "Management\Tools\Management_Visual_Map_V3_Excel_2026-11-10\outputs\01a1c024-7915-7a73-9263-51bbda2c40fd\Operations_Manager_Visual_Map_V3_Editable.xlsx"
        output = Join-Path $StageDir "MGMT_Visual_Map_Editable_XLSX.md"
        title = "Operations Manager Visual Map V3 (Editable XLSX)"
        owner = "Management V3 tools"
    },
    @{
        source_id = "S-MGMT-METRICS-CSV"
        origin_type = "markitdown_local"
        input = Join-Path $ProjectRoot "Management\Current\Management_Roadmap_V3_Operations_Manager_2026-11-09\Metric_Dictionary_V3.csv"
        output = Join-Path $StageDir "MGMT_Metric_Dictionary_V3_CSV.md"
        title = "Management V3 Metric Dictionary (K01-K12 CSV)"
        owner = "Management V3 library"
    },
    @{
        source_id = "S-MGMT-VAL-CSV"
        origin_type = "markitdown_local"
        input = Join-Path $ProjectRoot "Management\Current\Management_Roadmap_V3_Operations_Manager_2026-11-09\Validation_Cases_V3.csv"
        output = Join-Path $StageDir "MGMT_Validation_Cases_V3_CSV.md"
        title = "Management V3 Validation Cases (VAL01-VAL23 CSV)"
        owner = "Management V3 library"
    },
    @{
        source_id = "S-EXT-ACCA-WC"
        origin_type = "markitdown_web_research"
        input = Join-Path $ExtDir "ACCA_Working_Capital_Cash_Cycle.html"
        output = Join-Path $StageDir "EXT_ACCA_Working_Capital.md"
        title = "ACCA - Working Capital Management (Cash Operating Cycle)"
        owner = "ACCA"
    },
    @{
        source_id = "S-EXT-ACCA-FLEX"
        origin_type = "markitdown_web_research"
        input = Join-Path $ExtDir "ACCA_Flexible_Budgeting_Variance.html"
        output = Join-Path $StageDir "EXT_ACCA_Flexible_Budgeting.md"
        title = "ACCA - All About Budgeting Part 1 (Flexible Budgeting)"
        owner = "ACCA"
    },
    @{
        source_id = "S-EXT-OPENSTAX-COST"
        origin_type = "markitdown_web_research"
        input = Join-Path $ExtDir "OpenStax_Relevant_Costs_Decision_Making.html"
        output = Join-Path $StageDir "EXT_OpenStax_Relevant_Costs.md"
        title = "OpenStax - Identify Relevant Information for Decision-Making (Relevant and Avoidable Costs)"
        owner = "Rice University / OpenStax"
    },
    @{
        source_id = "S-EXT-MIT-INV"
        origin_type = "markitdown_web_research"
        input = Join-Path $ExtDir "MIT_OCW_Periodic_Review_Inventory.pdf"
        output = Join-Path $StageDir "EXT_MIT_Inventory_Protection_Period.md"
        title = "MIT OCW - Supply Chain Planning Summary (Protection Period)"
        owner = "MIT OpenCourseWare"
    },
    @{
        source_id = "S-EXT-FAO-IAS2"
        origin_type = "markitdown_web_research"
        input = Join-Path $ExtDir "IFRS_IAS2_Inventories_Overview.html"
        output = Join-Path $StageDir "EXT_IFRS_IAS2_Inventories.md"
        title = "IFRS Foundation - IAS 2 Inventories Overview"
        owner = "IFRS Foundation"
    },
    @{
        source_id = "S-EXT-FAO-FEFO"
        origin_type = "markitdown_web_research"
        input = Join-Path $ExtDir "FAO_Cold_Chain_and_FEFO_Control.html"
        output = Join-Path $StageDir "EXT_LogisticsCluster_FEFO_Storage.md"
        title = "Logistics Cluster - General Storage Guidelines (Perishable FEFO)"
        owner = "Logistics Cluster / FAO"
    }
)

$LogEntries = @()
$ManifestRows = @()

foreach ($Job in $Jobs) {
    $InPath = $Job.input
    $OutPath = $Job.output
    if (-not (Test-Path $InPath)) {
        throw "Missing input file: $InPath"
    }
    $InHash = (Get-FileHash -Path $InPath -Algorithm SHA256).Hash.ToLower()
    $InBytes = (Get-Item $InPath).Length

    & markitdown $InPath -o $OutPath
    $ExitCode = $LASTEXITCODE
    if ($ExitCode -ne 0) {
        throw "markitdown failed for $InPath with exit code $ExitCode"
    }

    $OutHash = (Get-FileHash -Path $OutPath -Algorithm SHA256).Hash.ToLower()
    $OutBytes = (Get-Item $OutPath).Length
    $LineCount = (Get-Content -Path $OutPath -Encoding UTF8).Count

    $Entry = [PSCustomObject]@{
        source_id = $Job.source_id
        origin_type = $Job.origin_type
        title = $Job.title
        owner = $Job.owner
        command = "markitdown `"$InPath`" -o `"$OutPath`""
        input_path = $InPath
        input_bytes = $InBytes
        input_sha256 = $InHash
        output_path = $OutPath
        output_bytes = $OutBytes
        output_lines = $LineCount
        output_sha256 = $OutHash
        exit_code = $ExitCode
        converted_utc = (Get-Date).ToUniversalTime().ToString("o")
    }
    $LogEntries += $Entry

    $ManifestRows += [PSCustomObject]@{
        source_id = $Job.source_id
        origin_type = $Job.origin_type
        title = $Job.title
        owner = $Job.owner
        input_path = $InPath
        input_sha256 = $InHash
        staged_markdown = (Split-Path -Leaf $OutPath)
        staged_sha256 = $OutHash
        staged_bytes = $OutBytes
        access_date = "2026-12-11"
    }

    Write-Output ("OK  {0,-20} in={1,8}B  out={2,8}B ({3,5} lines)  {4}" -f $Job.source_id, $InBytes, $OutBytes, $LineCount, (Split-Path -Leaf $OutPath))
}

$LogJsonPath = Join-Path $StageDir "Conversion_Log.json"
$LogEntries | ConvertTo-Json -Depth 4 | Set-Content -Path $LogJsonPath -Encoding UTF8

$ManifestCsvPath = Join-Path $RawDir "Source_Manifest.csv"
$ManifestRows | Export-Csv -Path $ManifestCsvPath -NoTypeInformation -Encoding UTF8

Write-Output "Saved $LogJsonPath and $ManifestCsvPath ($($LogEntries.Count) conversions)"
