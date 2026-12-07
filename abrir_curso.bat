@echo off
cd /d "%~dp0"
echo Comprobando si hay una instancia anterior en el puerto 8765...
powershell -NoProfile -Command "$conns = Get-NetTCPConnection -LocalPort 8765 -State Listen -ErrorAction SilentlyContinue; foreach ($c in $conns) { $p = Get-Process -Id $c.OwningProcess -ErrorAction SilentlyContinue; if ($p -and $p.ProcessName -like 'python*') { Write-Host ('Cerrando servidor anterior (PID ' + $p.Id + ')...'); Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue } }"
timeout /t 1 /nobreak >nul
python server.py
pause
