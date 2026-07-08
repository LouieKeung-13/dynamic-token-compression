$files = @(
    "C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data\extract_r01_to_r10.json",
    "C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data\extract_r11_to_r20.json",
    "C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data\extract_r21_to_r40.json"
)
$data = @()
foreach ($f in $files) {
    $records = Get-Content $f | ConvertFrom-Json
    $data += $records
}
$data | ConvertTo-Json -Depth 5 | Set-Content "C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data\all_rounds_summary.json" -Encoding UTF8
Write-Output "Total records: $($data.Count)"
Write-Output "PS count: $($data | Where-Object { $_.MCP_Source -eq 'PS' }.Count)"
Write-Output "Tavily count: $($data | Where-Object { $_.MCP_Source -eq 'Tavily' }.Count)"
