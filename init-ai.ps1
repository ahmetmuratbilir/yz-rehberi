<#
yz-workbench kurucu.
Kullanım (proje klasöründe):  & "$HOME\yz-workbench\init-ai.ps1" -Profil yazilim
Ortak çekirdek (bir kez):     & "$HOME\yz-workbench\init-ai.ps1" -Global
Profiller: yazilim, web-seo, akademik-ders
-Global: ortak çekirdeği ~/.claude/CLAUDE.md'ye bağlar (önce yedek alır, mevcut içeriği silmez).
         -Profil verilmezse proje dosyalarına hiç dokunmaz.
Ev klasörüne, ~/.claude'a ve sürücü köküne proje dosyası yazmayı reddeder.
-Dene:   hiçbir dosyaya dokunmadan ne yapılacağını gösterir.
Kural: Mevcut hiçbir dosyanın üzerine yazılmaz. Proje dosyaları profilin kopyasını değil,
yalnızca ona bağlanan bir @içe aktarma satırını içerir; böylece kurallar tek yerde güncellenir.
#>
param(
  [ValidateSet('yazilim', 'web-seo', 'akademik-ders')][string]$Profil,
  [string]$Hedef = (Get-Location).Path,
  [switch]$Global,
  [switch]$Dene
)
$ErrorActionPreference = 'Stop'
$kit = $PSScriptRoot

function Get-ImportYolu([string]$dosya) {
  # CLAUDE.md @içe aktarma yolu: ev klasörü altındaysa ~/ ile yazılır; boşluk içeren yol güvenli değildir.
  $tam = (Resolve-Path $dosya).Path
  $ev = (Resolve-Path $HOME).Path
  if ($tam.StartsWith($ev, [System.StringComparison]::OrdinalIgnoreCase)) {
    $yol = '~' + $tam.Substring($ev.Length)
  } else { $yol = $tam }
  $yol = $yol -replace '\\', '/'
  if ($yol -match '\s') {
    throw "Kit yolu boşluk içeriyor: $yol`nKiti boşluksuz bir yere taşı (önerilen: $HOME\yz-workbench) ve tekrar çalıştır."
  }
  return '@' + $yol
}

function Islem([string]$mesaj, [scriptblock]$is) {
  if ($Dene) { Write-Host "[deneme] $mesaj" } else { & $is; Write-Host "[tamam] $mesaj" }
}

if (-not $Profil -and -not $Global) { throw "En az birini ver: -Profil <ad> (proje kurulumu) ya da -Global (ortak çekirdek)." }

if ($Profil) {
# Güvenlik: ev klasörüne, ~/.claude'a ya da sürücü köküne proje dosyası yazma.
# (Ev klasöründeki bir CLAUDE.md, altındaki her projede yüklenir.)
$hedefTam = (Resolve-Path $Hedef).Path.TrimEnd('\')
$evTam = (Resolve-Path $HOME).Path.TrimEnd('\')
if ($hedefTam -ieq $evTam -or $hedefTam -ieq (Join-Path $evTam '.claude') -or $hedefTam -match '^[A-Za-z]:$') {
  throw "Hedef klasör ev dizini, ~/.claude ya da sürücü kökü: $hedefTam`nÖnce bir proje klasörüne gir (cd) ya da -Hedef ile proje klasörünü ver."
}

$profilDosya = Join-Path $kit "profiller\$Profil\PROFIL.md"
$ayarSablon  = Join-Path $kit "profiller\$Profil\settings.json"
$import = Get-ImportYolu $profilDosya

# 1) Proje CLAUDE.md: yoksa oluştur, varsa dokunma
$claudeMd = Join-Path $Hedef 'CLAUDE.md'
if (Test-Path $claudeMd) {
  $icerik = Get-Content $claudeMd -Raw -Encoding UTF8
  if ($icerik -and $icerik.Contains($import)) {
    Write-Host "[atlandı] CLAUDE.md bu profile zaten bağlı."
  } else {
    Write-Warning "CLAUDE.md zaten var; üzerine yazılmadı. Profili bağlamak için dosyaya şu satırı kendin ekle:`n    $import"
  }
} else {
  Islem "CLAUDE.md oluşturuldu ($Profil profiline bağlı)" {
    Set-Content -Path $claudeMd -Value "# Proje talimatları`r`n`r`n$import`r`n" -Encoding UTF8
  }
}

# 2) .claude\settings.json: yoksa şablonu koy, varsa dokunma
$ayarKlasor = Join-Path $Hedef '.claude'
$ayar = Join-Path $ayarKlasor 'settings.json'
if (Test-Path $ayar) {
  Write-Warning ".claude\settings.json zaten var; üzerine yazılmadı. Eklemek istediğin erişim engelleme (deny) kuralları şurada: $ayarSablon"
} else {
  Islem ".claude\settings.json oluşturuldu (erişim engelleme kuralları)" {
    New-Item -ItemType Directory -Force -Path $ayarKlasor | Out-Null
    Copy-Item $ayarSablon $ayar
  }
}
}

# 3) İsteğe bağlı: global çekirdek (proje dosyalarına dokunmaz; -Profil olmadan da çalışır)
if ($Global) {
  $gKlasor = Join-Path $HOME '.claude'
  $g = Join-Path $gKlasor 'CLAUDE.md'
  $gImport = Get-ImportYolu (Join-Path $kit 'global\CEKIRDEK.md')
  $gIcerik = if (Test-Path $g) { Get-Content $g -Raw -Encoding UTF8 } else { '' }
  if ($gIcerik -and $gIcerik.Contains($gImport)) {
    Write-Host "[atlandı] Global CLAUDE.md çekirdeğe zaten bağlı."
  } else {
    Islem "Global CLAUDE.md'nin sonuna çekirdek bağlantısı eklendi (mevcut içerik korundu)" {
      if (Test-Path $g) {
        $yedek = "$g.$(Get-Date -Format 'yyyyMMdd-HHmmss').bak"
        Copy-Item $g $yedek
        Write-Host "[yedek] $yedek"
      } else { New-Item -ItemType Directory -Force -Path $gKlasor | Out-Null }
      Add-Content -Path $g -Value "`r`n# yz-workbench ortak kuralları`r`n$gImport" -Encoding UTF8
    }
  }
}

Write-Host "`nBitti. Claude Code'u bu klasörde yeniden açıp /context ile neyin yüklendiğine bak."
