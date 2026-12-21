$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
New-Item -ItemType Directory -Path aggiornamento
curl.exe -fsS --retry 2 "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nasa_10_nf_tr?geo=IT&sector=S11&unit=CP_MEUR&sinceTimePeriod=1995&untilTimePeriod=2024" -o aggiornamento/nf_tr.json
if ($LASTEXITCODE) {throw 'Download non riuscito'}
curl.exe -fsS --retry 2 "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nasa_10_f_tr?geo=IT&sector=S11&unit=MIO_EUR&sinceTimePeriod=1995&untilTimePeriod=2024" -o aggiornamento/f_tr.json
if ($LASTEXITCODE) {throw 'Download non riuscito'}
curl.exe -fsS --retry 2 "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nasa_10_f_bs?geo=IT&sector=S11&unit=MIO_EUR&sinceTimePeriod=1995&untilTimePeriod=2024" -o aggiornamento/f_bs.json
if ($LASTEXITCODE) {throw 'Download non riuscito'}
