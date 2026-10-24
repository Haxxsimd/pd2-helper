# Converts wiki HTML (raw/*.html) to markdown (data/*.md).
# Usage: pwsh scripts/html2md.ps1 [-In raw] [-Out data] [-Only name1,name2]
param([string]$In = "raw", [string]$Out = "data", [string[]]$Only)

Add-Type -AssemblyName System.Web

function StripHtml([string]$s) {
    $s = [regex]::Replace($s, '<br\s*/?>', ' ')
    $s = [regex]::Replace($s, '<img[^>]*alt="([^"]*)"[^>]*>', '$1')
    $s = [regex]::Replace($s, '<[^>]+>', '')
    $s = [System.Web.HttpUtility]::HtmlDecode($s)
    $s = [regex]::Replace($s, '\s+', ' ').Trim()
    return $s.Replace('|', '/')
}

function ConvertTable([string]$t) {
    $rows = [regex]::Matches($t, '(?s)<tr[^>]*>(.*?)</tr>')
    $grid = New-Object System.Collections.Generic.List[object]
    foreach ($r in $rows) {
        $cells = @([regex]::Matches($r.Groups[1].Value, '(?s)<t[hd][^>]*>(.*?)</t[hd]>') | ForEach-Object { StripHtml $_.Groups[1].Value })
        if ($cells.Count) { $grid.Add($cells) }
    }
    if ($grid.Count -eq 0) { return '' }
    $width = ($grid | ForEach-Object { $_.Count } | Measure-Object -Maximum).Maximum
    # colspan title row followed by a header row one cell short: use the short row as the header
    if ($grid.Count -gt 1 -and $grid[0].Count -lt $width -and $grid[1].Count -eq $width - 1) {
        $grid[1] = @('') + $grid[1]
        $grid.RemoveAt(0)
    }
    $lines = New-Object System.Collections.Generic.List[string]
    for ($i = 0; $i -lt $grid.Count; $i++) {
        $c = @($grid[$i])
        while ($c.Count -lt $width) { $c += '' }
        $lines.Add('| ' + ($c -join ' | ') + ' |')
        if ($i -eq 0) { $lines.Add('|' + ('---|' * $width)) }
    }
    return ($lines -join "`n")
}

function ConvertPage([string]$html) {
    $html = [regex]::Replace($html, '(?s)<(script|style)[^>]*>.*?</\1>', '')
    $html = [regex]::Replace($html, '(?s)<!--.*?-->', '')
    $html = [regex]::Replace($html, '(?s)<div[^>]*id="toc".*?</div>\s*</div>', '')
    $html = [regex]::Replace($html, '(?s)<table.*?</table>', { param($m) "`n`n" + (ConvertTable $m.Value) + "`n`n" })
    for ($i = 6; $i -ge 1; $i--) {
        $html = [regex]::Replace($html, "(?s)<h$i[^>]*>(.*?)</h$i>", { param($m) "`n`n" + ('#' * $i) + ' ' + (StripHtml $m.Groups[1].Value) + "`n`n" })
    }
    $html = [regex]::Replace($html, '(?s)<li[^>]*>(.*?)</li>', { param($m) "`n- " + (StripHtml $m.Groups[1].Value) })
    $html = [regex]::Replace($html, '(?s)<p[^>]*>(.*?)</p>', { param($m) "`n`n" + (StripHtml $m.Groups[1].Value) + "`n`n" })
    # leave already-converted lines (tables, headings, bullets) alone; strip remaining tags
    $out = foreach ($line in ($html -split "`n")) {
        if ($line -match '^(\||#|- )') { $line } else { StripHtml $line }
    }
    $text = ($out -join "`n")
    $text = [regex]::Replace($text, "\n{3,}", "`n`n")
    return $text.Trim() + "`n"
}

$null = New-Item -ItemType Directory -Force $Out
Get-ChildItem $In -Filter *.html | Where-Object { -not $Only -or $Only -contains $_.BaseName } | ForEach-Object {
    $md = ConvertPage ([IO.File]::ReadAllText($_.FullName))
    $dest = Join-Path $Out ($_.BaseName + '.md')
    [IO.File]::WriteAllText($dest, "<!-- source: https://wiki.projectdiablo2.com/wiki/$($_.BaseName) -->`n`n$md", [Text.UTF8Encoding]::new($false))
    "{0,-34} -> {1,8} chars" -f $_.Name, $md.Length
}
