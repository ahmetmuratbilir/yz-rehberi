<#
.SYNOPSIS
  İlk GitHub gönderimini parça parça yapar: önce kök dosyalar, sonra her dal ayrı commit ve push.
  Yarıda kesilirse yeniden çalıştır; commit edilmiş dalları atlar, kalanlardan devam eder.

.DESCRIPTION
  Önce şunları yapmış ol:
    git branch -M main
    git remote add origin https://github.com/<kullanici>/yz-workbench.git
  Tek seferde göndermek istersen bu betiğe gerek yok: git commit -m "..." ; git push -u origin main
#>
$ErrorActionPreference = 'Stop'
$Kok = Split-Path -Parent $PSScriptRoot
Set-Location $Kok

function Invoke-Git {
  & git @args
  if ($LASTEXITCODE -ne 0) { throw "git $($args -join ' ') başarısız oldu (çıkış kodu $LASTEXITCODE). Sorunu gider ve betiği yeniden çalıştır." }
}

$gitDir = (git rev-parse --absolute-git-dir).Trim()
$liste = Join-Path $gitDir 'yz-gitlinks.txt'
git rev-parse --verify -q HEAD *> $null
$ilk = ($LASTEXITCODE -ne 0)

if ($ilk) {
  if (-not (git remote)) { throw 'Önce uzak repoyu ekle: git remote add origin https://github.com/<kullanici>/yz-workbench.git' }
  $baglantilar = git ls-files -s | Where-Object { $_ -like '160000 *' }
  [System.IO.File]::WriteAllLines($liste, [string[]]$baglantilar)
  Write-Host "$($baglantilar.Count) bağlantı kaydedildi."
  Invoke-Git rm -q --cached -r -- dallar
  Invoke-Git commit -q -m 'kök: düşünce sistemi, rehber, kit'
  Write-Host 'Kök commit edildi, gönderiliyor...'
  Invoke-Git push -u origin HEAD
}
if (-not (Test-Path $liste)) { throw "Bağlantı listesi yok ($liste). Bu betik yalnızca ilk gönderim içindir." }
$baglantilar = Get-Content $liste

foreach ($d in Get-ChildItem dallar -Directory | Sort-Object Name) {
  $yol = "dallar/$($d.Name)"
  if (git ls-tree -d HEAD -- $yol) { Write-Host "$yol zaten commit edilmiş, atlandı."; continue }
  Invoke-Git add -f -- $yol
  $bu = $baglantilar | Where-Object { $_ -like "*`t$yol/*" }
  if ($bu) {
    # PowerShell 5.1 boruyla gönderilen metne BOM ve CRLF ekler; bu yüzden stdin yerine --cacheinfo kullanılır
    $ek = foreach ($s in $bu) { $bas, $p = $s -split "`t", 2; $parca = $bas -split ' '; '--cacheinfo'; "160000,$($parca[1]),$p" }
    Invoke-Git update-index --add @ek
  }
  Invoke-Git commit -q -m "dal: $($d.Name)"
  Write-Host "$yol commit edildi ($($bu.Count) bağlantı), gönderiliyor..."
  Invoke-Git push
}
Invoke-Git add -f -- dallar
git diff --cached --quiet
if ($LASTEXITCODE -ne 0) { Invoke-Git commit -q -m 'katalog'; Invoke-Git push }
Write-Host 'Bitti. Tüm dallar gönderildi.'
