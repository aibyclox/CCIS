@echo off
echo Updating Root_Access_(3)_CH_AVL26.pptx with the high-contrast dark text presentation ...
copy /Y "Root_Access_(3)_CH_AVL26_DarkText.pptx" "Root_Access_(3)_CH_AVL26.pptx"
if %ERRORLEVEL% EQU 0 (
    echo.
    echo [SUCCESS] Root_Access_(3)_CH_AVL26.pptx has been updated with the Dark Text presentation!
) else (
    echo.
    echo [ERROR] Please close the file in PowerPoint first, then run this again.
)
pause
