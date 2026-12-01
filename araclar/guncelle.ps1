<#
.SYNOPSIS
  yz-workbench repo arşivini yönetir. Asıl işi araclar/arsivle.py yapar; bu betik kısayoldur.

.EXAMPLE
  .\araclar\guncelle.ps1 -Kontrol
  .\araclar\guncelle.ps1 -Cek ollama/ollama
  .\araclar\guncelle.ps1 -Yenile ollama/ollama, langfuse/langfuse
  .\araclar\guncelle.ps1 -Ekle sahip/repo -Dal 06-rag-veri -Tur kutuphane
  .\araclar\guncelle.ps1 -Katalog
  .\araclar\guncelle.ps1 -CekToplu                 # ★ repoların tam kodunu kaynak/ klasörlerine çeker (boş yer 10 GB altına inmez)
  .\araclar\guncelle.ps1 -CekToplu -Guvenli -AltSinir 20   # riskli olmayan bütün repolar
  .\araclar\guncelle.ps1 -Kartlar                  # yönlendirme, KART'lar, sohbet paketi, eklenti ve sağlayıcı tablosunu üretir
  .\araclar\guncelle.ps1 -Test                     # kart alanları, hiyerarşi, bağlantılar ve yönlendirme testi
  .\araclar\guncelle.ps1 -Bakim                    # sağlık raporu: API ve model haritasının yaşı, kopyalar, disk, test
  .\araclar\guncelle.ps1 -KitKur [-Zorla]          # /rehber becerisini ve Haiku ajanlarını ~/.claude altına kurar ya da eşitler
#>
param(
  [switch]$Bakim,
  [switch]$KitKur,
  [switch]$Zorla,
  [switch]$Kontrol,
  [switch]$CekToplu,
  [switch]$Guvenli,
  [double]$AltSinir = 10,
  [switch]$Kartlar,
  [switch]$Test,
  [string]$Cek,
  [string[]]$Yenile,
  [string[]]$Ekle,
  [string]$Dal,
  [ValidateSet('liste','kurs','makale','skill','arac','kutuphane','platform','olcut','prompt')][string]$Tur = 'platform',
  [string]$Risk,
  [switch]$Katalog
)
$ErrorActionPreference = 'Stop'
$Kok = Split-Path -Parent $PSScriptRoot
$Betik = Join-Path $PSScriptRoot 'arsivle.py'
Set-Location $Kok

$py = (Get-Command python -ErrorAction SilentlyContinue)
if (-not $py) { $py = (Get-Command py -ErrorAction SilentlyContinue) }
if (-not $py -and -not $Cek) { throw 'Python bulunamadı. python.org adresinden kur ya da PATH''e ekle.' }

function Invoke-Arsiv([string[]]$Argumanlar) {
  & $py.Source -I $Betik @Argumanlar
  if ($LASTEXITCODE -ne 0) { throw "arsivle.py hata verdi (çıkış kodu $LASTEXITCODE)" }
}

if ($Bakim) {
  & $py.Source -I (Join-Path $PSScriptRoot 'bakim.py')
  return
}
if ($KitKur) {
  $ciftler = @()
  foreach ($f in Get-ChildItem (Join-Path $Kok 'global\beceriler\*\SKILL.md')) {
    $ciftler += ,@($f.FullName, (Join-Path $HOME ".claude\skills\$($f.Directory.Name)\SKILL.md"))
  }
  foreach ($f in Get-ChildItem (Join-Path $Kok 'global\ajanlar\*.md')) {
    $ciftler += ,@($f.FullName, (Join-Path $HOME ".claude\agents\$($f.Name)"))
  }
  foreach ($c in $ciftler) {
    $kaynak, $hedef = $c
    if (-not (Test-Path $hedef)) {
      New-Item -ItemType Directory -Force (Split-Path $hedef) | Out-Null
      Copy-Item $kaynak $hedef
      Write-Host "Kuruldu: $hedef"
    } elseif ((Get-FileHash $kaynak).Hash -eq (Get-FileHash $hedef).Hash) {
      Write-Host "Güncel: $hedef"
    } elseif ($Zorla) {
      $yedek = "$hedef.yedek-$(Get-Date -Format yyyyMMdd-HHmmss)"
      Copy-Item $hedef $yedek
      Copy-Item $kaynak $hedef -Force
      Write-Host "Güncellendi: $hedef (eskisi: $yedek)"
    } else {
      Write-Warning "Farklı: $hedef. Kaynakla değiştirmek için -Zorla ekle (eskisinin yedeği alınır)."
    }
  }
  return
}
if ($Kontrol) { Invoke-Arsiv @('kontrol'); return }
if ($Katalog) { Invoke-Arsiv @('katalog'); return }
if ($Kartlar) { Invoke-Arsiv @('kartlar'); return }
if ($CekToplu) {
  $a = @('cek', '--alt-sinir', "$AltSinir")
  if ($Guvenli) { $a += @('--secim', 'guvenli') }
  Invoke-Arsiv $a
  return
}
if ($Test) {
  & $py.Source -I (Join-Path $PSScriptRoot 'rehber_testi.py')
  if ($LASTEXITCODE -ne 0) { throw 'Rehber testi kaldı; yukarıdaki KALDI satırlarına bak.' }
  return
}

if ($Cek) {
  $m = Get-Content (Join-Path $Kok 'repolar.json') -Raw -Encoding UTF8 | ConvertFrom-Json
  $r = $m.repolar | Where-Object { $_.ad -eq $Cek }
  if (-not $r) { throw "$Cek repolar.json içinde yok. Önce -Ekle ile ekle." }
  $yol = "dallar/$($r.dal)/$($r.ad -replace '/', '__')/kaynak"
  if ($r.risk) { Write-Warning "Riskli repo: $($r.risk). Yalnızca izinli ve ayrı bir ortamda kullan." }
  Write-Host "Çekiliyor: $Cek -> $yol (sabit sürüm $($r.sabit_sha.Substring(0, 10)))"
  git -c core.longpaths=true submodule update --init --checkout --depth 1 -- $yol
  if ($LASTEXITCODE -ne 0) { throw 'git submodule update başarısız oldu.' }
  Write-Host "Tamam. Kod: $yol"
  return
}

if ($Yenile) { Invoke-Arsiv (@('yenile') + $Yenile); return }

if ($Ekle) {
  if (-not $Dal) { throw '-Ekle için -Dal gerekli (ör. -Dal 06-rag-veri).' }
  $a = @('ekle') + $Ekle + @('--dal', $Dal, '--tur', $Tur)
  if ($Risk) { $a += @('--risk', $Risk) }
  Invoke-Arsiv $a
  return
}

Get-Help $PSCommandPath -Examples
