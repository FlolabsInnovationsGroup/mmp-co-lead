# Live check of the multimodal service and the FloBrain backend.
# For the lead to run. Windows PowerShell 5.1.
# It changes nothing on any server. Tests 7 to 12 make a few short AI calls with the company key.
# The service key is typed hidden, kept in memory only, and never printed or saved.
# Results go to live-test-result.txt next to this file (no key, no personal data).
# With -NoKey it asks nothing and runs only the six tests that need no key.
param([switch]$NoKey)

$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
Add-Type -AssemblyName System.Net.Http
Add-Type -AssemblyName System.Drawing

$script:HostName = 'multimodal.flobrain.ai'
$script:Base = "https://$($script:HostName)"
$script:Api = 'https://api.flobrain.ai'
$script:Results = New-Object System.Collections.ArrayList
$script:Key = ''
$script:Wav = $null

$handler = New-Object System.Net.Http.HttpClientHandler
$handler.AllowAutoRedirect = $false
$script:Client = [System.Net.Http.HttpClient]::new($handler)
$script:Client.Timeout = [TimeSpan]::FromSeconds(120)

function Add-Result([string]$Test, [string]$Result, [string]$Detail) {
    $row = New-Object PSObject -Property @{ Test = $Test; Result = $Result; Detail = $Detail }
    [void]$script:Results.Add($row)
    $colour = 'Yellow'
    if ($Result -eq 'PASS') { $colour = 'Green' }
    if ($Result -eq 'FAIL') { $colour = 'Red' }
    Write-Host ("[{0}] {1}: {2}" -f $Result, $Test, $Detail) -ForegroundColor $colour
}

function Invoke-Check([string]$Name, [scriptblock]$Body) {
    try {
        & $Body
    }
    catch {
        $problem = $_.Exception
        while ($problem.InnerException) { $problem = $problem.InnerException }
        Add-Result $Name 'FAIL' ("no usable answer ({0})" -f $problem.GetType().Name)
    }
}

function Send-Request([string]$Method, [string]$Url, $Body, [bool]$WithKey) {
    $request = [System.Net.Http.HttpRequestMessage]::new([System.Net.Http.HttpMethod]::new($Method), $Url)
    if ($null -ne $Body) { $request.Content = $Body }
    if ($WithKey) {
        $request.Headers.Authorization = [System.Net.Http.Headers.AuthenticationHeaderValue]::new('Bearer', $script:Key)
    }
    $watch = [Diagnostics.Stopwatch]::StartNew()
    $response = $script:Client.SendAsync($request).GetAwaiter().GetResult()
    $bytes = $response.Content.ReadAsByteArrayAsync().GetAwaiter().GetResult()
    $watch.Stop()
    return New-Object PSObject -Property @{
        Status   = [int]$response.StatusCode
        Bytes    = $bytes
        Text     = [Text.Encoding]::UTF8.GetString($bytes)
        Type     = [string]$response.Content.Headers.ContentType
        Location = [string]$response.Headers.Location
        Ms       = $watch.ElapsedMilliseconds
    }
}

function Add-TextPart($Form, [string]$Name, [string]$Value) {
    $part = [System.Net.Http.StringContent]::new($Value)
    $part.Headers.ContentDisposition = [System.Net.Http.Headers.ContentDispositionHeaderValue]::Parse("form-data; name=`"$Name`"")
    $Form.Add($part)
}

function New-Reference {
    return [Guid]::NewGuid().ToString('N').Substring(0, 8)
}

Write-Host ''
Write-Host 'Live check of the multimodal service' -ForegroundColor Cyan
if (-not $NoKey) {
    Write-Host 'Paste the multimodal service key (MULTIMODAL_API_KEY). It stays hidden.'
    Write-Host 'No key? Just press Enter: the tests that need it are skipped.'
    $secure = Read-Host 'Key' -AsSecureString
    $script:Key = ([System.Net.NetworkCredential]::new('', $secure).Password).Trim()
}
Write-Host ''

# ---------- Without the key ----------

Invoke-Check '1 Service is online' {
    $r = Send-Request 'GET' "$($script:Base)/health" $null $false
    if ($r.Status -eq 200 -and $r.Text -match 'healthy') { Add-Result '1 Service is online' 'PASS' "health page answers in $($r.Ms) ms" }
    else { Add-Result '1 Service is online' 'FAIL' "status $($r.Status)" }
}

Invoke-Check '2 Plain http is sent to https' {
    $r = Send-Request 'GET' "http://$($script:HostName)/health" $null $false
    if ($r.Status -ge 300 -and $r.Status -lt 400 -and $r.Location -like 'https://*') { Add-Result '2 Plain http is sent to https' 'PASS' "status $($r.Status)" }
    else { Add-Result '2 Plain http is sent to https' 'FAIL' "status $($r.Status), no redirect to https" }
}

Invoke-Check '3 Service refuses calls without a key' {
    $form = [System.Net.Http.MultipartFormDataContent]::new()
    Add-TextPart $form 'text_input' 'hello'
    $r = Send-Request 'POST' "$($script:Base)/process" $form $false
    if ($r.Status -eq 401) { Add-Result '3 Service refuses calls without a key' 'PASS' 'status 401' }
    else { Add-Result '3 Service refuses calls without a key' 'FAIL' "status $($r.Status), expected 401" }
}

$tcp = [Net.Sockets.TcpClient]::new()
$open = $false
try { $open = $tcp.ConnectAsync($script:HostName, 8000).Wait(5000) -and $tcp.Connected } catch { $open = $false }
$tcp.Close()
if ($open) { Add-Result '4 Old port 8000 is closed' 'FAIL' 'port 8000 is open to the internet on this address' }
else { Add-Result '4 Old port 8000 is closed' 'PASS' 'no answer on port 8000 at this address' }

Invoke-Check '5 Users own API keys are set up on our server' {
    $r = Send-Request 'POST' "$($script:Base)/provider/validate" ([System.Net.Http.StringContent]::new('{}', [Text.Encoding]::UTF8, 'application/json')) $false
    if ($r.Status -eq 401) { Add-Result '5 Users own API keys are set up on our server' 'PASS' 'settings are present (status 401 without a token)' }
    elseif ($r.Status -eq 503) { Add-Result '5 Users own API keys are set up on our server' 'FAIL' 'settings are missing on the server (status 503)' }
    else { Add-Result '5 Users own API keys are set up on our server' 'INFO' "unexpected status $($r.Status)" }
}

Invoke-Check '6 Live FloBrain backend is new' {
    $r = Send-Request 'GET' "$($script:Api)/api/recognitions/" $null $false
    if ($r.Status -eq 401) { Add-Result '6 Live FloBrain backend is new' 'PASS' 'has the code of 31 Dec 2026 or later (status 401)' }
    elseif ($r.Status -eq 404) { Add-Result '6 Live FloBrain backend is new' 'FAIL' 'older than 31 Dec 2026 (status 404)' }
    else { Add-Result '6 Live FloBrain backend is new' 'INFO' "unexpected status $($r.Status)" }
}

# ---------- With the key ----------

if (-not $script:Key) {
    Add-Result '7 to 12 AI tests' 'SKIP' 'no key given'
}
else {
    Invoke-Check '7 Text question gets a real AI answer' {
        $a = Get-Random -Minimum 112 -Maximum 899
        $b = Get-Random -Minimum 112 -Maximum 899
        $form = [System.Net.Http.MultipartFormDataContent]::new()
        Add-TextPart $form 'text_input' "Reference $(New-Reference). What is $a plus ${b}? Reply with the number only."
        $r = Send-Request 'POST' "$($script:Base)/process" $form $true
        if ($r.Status -ne 200) { Add-Result '7 Text question gets a real AI answer' 'FAIL' "status $($r.Status)"; return }
        $j = $r.Text | ConvertFrom-Json
        if ($j.result -like '*Echoing input*') { Add-Result '7 Text question gets a real AI answer' 'FAIL' 'OpenAI failed: the service only repeated the question' }
        elseif (($j.result -replace '[^\d]', '') -eq [string]($a + $b)) { Add-Result '7 Text question gets a real AI answer' 'PASS' "correct answer, model $($j.model), $($j.total_tokens) tokens, $($r.Ms) ms" }
        else { Add-Result '7 Text question gets a real AI answer' 'INFO' "an answer came back but it was not the right number, model $($j.model)" }
        if ($j.PSObject.Properties.Name -contains 'prompt_tokens') { Add-Result '8 Server runs the code of 30 Dec or later' 'PASS' 'returns the separate token counts (PR 45)' }
        else { Add-Result '8 Server runs the code of 30 Dec or later' 'FAIL' 'no separate token counts: older code is running' }
    }

    Invoke-Check '9 Picture is understood' {
        $number = [string](Get-Random -Minimum 2345 -Maximum 9876)
        $bitmap = [System.Drawing.Bitmap]::new(480, 200)
        $canvas = [System.Drawing.Graphics]::FromImage($bitmap)
        $canvas.Clear([System.Drawing.Color]::White)
        $font = [System.Drawing.Font]::new('Arial', [single]72)
        $canvas.DrawString($number, $font, [System.Drawing.Brushes]::Black, [single]60, [single]40)
        $canvas.Dispose()
        $stream = [System.IO.MemoryStream]::new()
        $bitmap.Save($stream, [System.Drawing.Imaging.ImageFormat]::Png)
        $picture = [System.Net.Http.ByteArrayContent]::new($stream.ToArray())
        $picture.Headers.ContentType = [System.Net.Http.Headers.MediaTypeHeaderValue]::new('image/png')
        $picture.Headers.ContentDisposition = [System.Net.Http.Headers.ContentDispositionHeaderValue]::Parse('form-data; name="image_files"; filename="test.png"')
        $form = [System.Net.Http.MultipartFormDataContent]::new()
        Add-TextPart $form 'text_input' 'What number is written in this picture? Reply with the digits only.'
        $form.Add($picture)
        $r = Send-Request 'POST' "$($script:Base)/process" $form $true
        if ($r.Status -ne 200) { Add-Result '9 Picture is understood' 'FAIL' "status $($r.Status)"; return }
        $j = $r.Text | ConvertFrom-Json
        if ($j.file_type -ne 'image') { Add-Result '9 Picture is understood' 'FAIL' 'the server ignored the picture: PR 47 is not running there' }
        elseif ($j.result -like '*Echoing input*') { Add-Result '9 Picture is understood' 'FAIL' 'OpenAI failed: the service only repeated the question' }
        elseif (($j.result -replace '[^\d]', '') -eq $number) { Add-Result '9 Picture is understood' 'PASS' "read the number correctly, $($r.Ms) ms" }
        else { Add-Result '9 Picture is understood' 'INFO' 'the picture was accepted but the number was read wrong' }
    }

    Invoke-Check '10 Text to speech' {
        $json = '{"text": "The green lamp stands next to the wooden door."}'
        $r = Send-Request 'POST' "$($script:Base)/synthesize" ([System.Net.Http.StringContent]::new($json, [Text.Encoding]::UTF8, 'application/json')) $true
        if ($r.Status -eq 200 -and $r.Type -like 'audio/wav*' -and $r.Bytes.Length -gt 5000) {
            $script:Wav = $r.Bytes
            Add-Result '10 Text to speech' 'PASS' "$([math]::Round($r.Bytes.Length / 32000, 1)) seconds of speech, $($r.Ms) ms"
        }
        else { Add-Result '10 Text to speech' 'FAIL' "status $($r.Status)" }
    }

    if ($null -eq $script:Wav) {
        Add-Result '11 Speech to text' 'SKIP' 'needs the sound from test 10'
    }
    else {
        Invoke-Check '11 Speech to text' {
            $sound = [System.Net.Http.ByteArrayContent]::new($script:Wav)
            $sound.Headers.ContentType = [System.Net.Http.Headers.MediaTypeHeaderValue]::new('audio/wav')
            $r = Send-Request 'POST' "$($script:Base)/transcribe" $sound $true
            if ($r.Status -ne 200) { Add-Result '11 Speech to text' 'FAIL' "status $($r.Status)"; return }
            $heard = ($r.Text | ConvertFrom-Json).text
            if ($heard -match 'lamp' -and $heard -match 'door') { Add-Result '11 Speech to text' 'PASS' "heard: $heard" }
            else { Add-Result '11 Speech to text' 'INFO' "answered, but heard: $heard" }
        }
    }

    Invoke-Check '12 Long answers are not cut off' {
        $form = [System.Net.Http.MultipartFormDataContent]::new()
        Add-TextPart $form 'text_input' "Reference $(New-Reference). Count from 1 to 300, separated by commas. Write every number and nothing else."
        $r = Send-Request 'POST' "$($script:Base)/process" $form $true
        if ($r.Status -ne 200) { Add-Result '12 Long answers are not cut off' 'FAIL' "status $($r.Status)"; return }
        $j = $r.Text | ConvertFrom-Json
        if ($j.result -like '*Echoing input*') { Add-Result '12 Long answers are not cut off' 'FAIL' 'OpenAI failed: the service only repeated the question' }
        elseif ($j.result -match '300') { Add-Result '12 Long answers are not cut off' 'PASS' "$($j.completion_tokens) answer tokens" }
        else { Add-Result '12 Long answers are not cut off' 'FAIL' "the answer stopped after $($j.completion_tokens) tokens" }
    }
}

# ---------- Save ----------

$script:Key = ''
$script:Client.Dispose()
$lines = @("Live test, $([DateTime]::UtcNow.ToString('yyyy-MM-dd HH:mm')) UTC (computer clock)", '')
foreach ($row in $script:Results) { $lines += ("[{0}] {1}: {2}" -f $row.Result, $row.Test, $row.Detail) }
$target = Join-Path $PSScriptRoot 'live-test-result.txt'
$lines | Out-File -FilePath $target -Encoding utf8
Write-Host ''
Write-Host 'Done. Results are saved in live-test-result.txt' -ForegroundColor Cyan
