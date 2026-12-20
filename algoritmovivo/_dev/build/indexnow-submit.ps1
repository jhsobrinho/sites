# indexnow-submit.ps1 — dispara URLs pro IndexNow (Bing/Yandex/Naver/Seznam/Yep)
# Uso: .\indexnow-submit.ps1 -Site algo -Urls "https://algoritmovivo.com.br/calculadora.html"
#      .\indexnow-submit.ps1 -Site algo -FromSitemap   (submete todas as URLs do sitemap local)
param(
  [Parameter(Mandatory=$true)][ValidateSet('algo','mavix')][string]$Site,
  [string[]]$Urls,
  [switch]$FromSitemap
)
$key = "f99b15cff599f495ed6a94b3ce4d4925"
$host_ = if($Site -eq 'algo'){ 'algoritmovivo.com.br' } else { 'mavix-ai.com.br' }
if($FromSitemap){
  $root = if($Site -eq 'algo'){ "$PSScriptRoot\..\.." } else { "F:\projetos_novos\sites\mavix" }
  $sm = [xml](Get-Content "$root\public\sitemap.xml" -Raw)
  $Urls = $sm.urlset.url | ForEach-Object { $_.loc }
}
if(-not $Urls){ Write-Host "Nenhuma URL informada."; exit 1 }
$body = @{ host = $host_; key = $key; keyLocation = "https://$host_/$key.txt"; urlList = @($Urls) } | ConvertTo-Json -Depth 4
try {
  $r = Invoke-RestMethod -Uri 'https://api.indexnow.org/indexnow' -Method Post -Body $body -ContentType 'application/json; charset=utf-8'
  Write-Host "Submetidas $($Urls.Count) URL(s) -> $host_ (HTTP 200)"
  $Urls | ForEach-Object { Write-Host "  $_" }
} catch {
  Write-Host "Erro: $($_.Exception.Message)"
  if($_.ErrorDetails.Message){ Write-Host $_.ErrorDetails.Message }
}