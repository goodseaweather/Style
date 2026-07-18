# One-Click Windows Installer

## How to install

1. Copy the project folder to a Windows computer.
2. Right-click [install_windows.ps1](install_windows.ps1) and choose Run with PowerShell.
3. The installer will:
   - install Python dependencies
   - create a launcher script
   - place shortcuts on the Desktop and Start Menu

## Notes

If PowerShell blocks the script, run this once in PowerShell:

```powershell
Set-ExecutionPolicy Bypass -Scope Process
```

Then run the installer again.
