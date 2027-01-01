$ErrorActionPreference = 'Stop'
$root = 'E:\aminimart1\amini_mart_af'
$targets = @(
    "$root\aminishop",
    "$root\aminimart",
    "$root\product"
)
$utf8 = New-Object System.Text.UTF8Encoding($false)

# Files to check: py, html, sh, yml, json, md, txt
$files = Get-ChildItem -LiteralPath $targets -Recurse -Include *.py,*.html,*.sh,*.yml,*.yaml,*.json,*.md,*.txt -File | Where-Object { $_.FullName -notmatch '__pycache__' }

foreach ($f in $files) {
    try {
        $text = [System.IO.File]::ReadAllText($f.FullName)
        if ($text -match 'smartcar|Smartcar') {
            # Replace case-sensitive variations
            $new = $text -creplace 'Smartcar','Aminishop' -creplace 'smartcar','aminishop'
            [System.IO.File]::WriteAllText($f.FullName, $new, $utf8)
            Write-Host "Updated: $($f.FullName)"
        }
    } catch {
        Write-Warning "Failed to process $($f.FullName): $_"
    }
}
Write-Host 'DONE replacing references.'