@echo off
setlocal
pushd "%~dp0"
where py.exe >nul 2>&1
if not errorlevel 1 (
  py -3 -B serve.py
  if not errorlevel 1 goto done
)
where python.exe >nul 2>&1
if not errorlevel 1 (
  python -B serve.py
  if not errorlevel 1 goto done
)
start "" "index.html"
:done
popd
endlocal
