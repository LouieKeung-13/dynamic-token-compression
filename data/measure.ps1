$f = 'C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data\_raw_temp.txt'
$b = [System.IO.File]::ReadAllBytes($f)
$chars = $b.Length
$tokens = [math]::Round($chars / 4.0)
Write-Host "Bytes: $chars"
Write-Host "Chars (approx): $chars"
Write-Host "Tokens (est): $tokens"
Write-Host "30% truncation: $([math]::Round($chars * 0.3))"
Write-Host "Summary ~1800 chars: ~1800"
Write-Host "Structured table: ~1200"
Write-Host "Hybrid: ~1500"
