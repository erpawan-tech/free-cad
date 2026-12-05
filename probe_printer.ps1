# Serial probe for a Marlin printer. Sends only M115 (firmware info) and M105 (temperatures):
# no heating, no movement. Opening the port resets the board, so do not run it during a print.
# Close Repetier-Host first.
param([string]$Port = "COM22")

foreach ($baud in 250000, 115200, 57600, 38400, 19200, 9600) {
    $s = New-Object System.IO.Ports.SerialPort $Port, $baud, ([System.IO.Ports.Parity]::None), 8, ([System.IO.Ports.StopBits]::One)
    try {
        $s.Open()
    } catch {
        Write-Output "Cannot open ${Port}: $($_.Exception.Message)"
        $s.Dispose()
        exit 1
    }
    try {
        # pulse DTR to reset the Mega, then collect the boot messages
        $s.DtrEnable = $false; Start-Sleep -Milliseconds 250
        $s.DtrEnable = $true;  Start-Sleep -Seconds 6
        $boot = $s.ReadExisting()
        $s.Write("M115`n"); Start-Sleep -Milliseconds 1500
        $s.Write("M105`n"); Start-Sleep -Milliseconds 1500
        $reply = $s.ReadExisting()
    } finally {
        $s.Close(); $s.Dispose()
    }
    $text = $boot + $reply
    # show unreadable bytes as dots
    $clean = $text -replace '[^\x20-\x7E\r\n]', '.'
    Write-Output "===== $baud baud: $($text.Length) characters received ====="
    if ($clean.Length -gt 900) { $clean = $clean.Substring(0, 900) + " ..." }
    Write-Output $clean
    if ($text -match 'FIRMWARE_NAME|Marlin|ok T') {
        Write-Output "RESULT: the printer answers at $baud baud."
        exit 0
    }
}
Write-Output "RESULT: no readable Marlin reply at any tested baud rate."
exit 2
