# Remote Infrastructure & Syncthing Setup Guide (`minwork` ↔ `oaoa`)

This document contains exact copy-paste commands to configure:
1. **Tailscale VPN Mesh** (both machines)
2. **Windows OpenSSH Server** (`minwork` only) + **Passwordless SSH Key** (from `oaoa`)
3. **Windows RDP over Tailscale** (`minwork` Pro host → `oaoa` client only)
4. **Syncthing P2P** for `D:\Workspace\local` & `D:\Workspace\scratch`

---

## 1. Tailscale (Both `minwork` and `oaoa`)

1. Install (or installed automatically by `env-bootstrap`):
   ```powershell
   winget install --id Tailscale.Tailscale --exact
   ```
2. Sign in to the same Tailscale account on both `minwork` and `oaoa`.
3. Set clean hostnames in the Tailscale Admin Console (`minwork` and `oaoa`) and enable **MagicDNS**.
4. Verify from `oaoa`:
   ```powershell
   tailscale ping minwork
   ```

---

## 2. Windows OpenSSH Server (Run PowerShell **as Administrator** on `minwork`)

```powershell
# 1. Install built-in Windows OpenSSH Server
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0

# 2. Start sshd service and set it to start with Windows
Start-Service sshd
Set-Service -Name sshd -StartupType Automatic

# 3. (Recommended) Set PowerShell 7 as the default SSH shell on minwork
$pwshPath = (Get-Command pwsh.exe -ErrorAction SilentlyContinue).Source
if ($pwshPath) {
    New-ItemProperty -Path "HKLM:\SOFTWARE\OpenSSH" -Name DefaultShell -Value $pwshPath -PropertyType String -Force
}

# 4. Check firewall rule for OpenSSH (Port 22)
Get-NetFirewallRule -Name *OpenSSH-Server* | Select-Object Name, Enabled
```

### Configure SSH Key from `oaoa` to `minwork` (Avoid the `administrators_authorized_keys` trap)

1. **On `oaoa`**, generate an SSH key (if you do not have one) and display the public key:
   ```powershell
   ssh-keygen -t ed25519 -C "oaoa-to-minwork"
   Get-Content "$env:USERPROFILE\.ssh\id_ed25519.pub"
   ```
2. **On `minwork` (Run as Administrator)**:
   Because personal Windows accounts usually belong to `Administrators`, OpenSSH Server reads keys from `C:\ProgramData\ssh\administrators_authorized_keys` with strict permissions:
   ```powershell
   # Paste the contents of oaoa's id_ed25519.pub into the string below
   $pubKey = "ssh-ed25519 AAAA... oaoa-to-minwork"
   $authFile = "C:\ProgramData\ssh\administrators_authorized_keys"

   Add-Content -Path $authFile -Value $pubKey

   # Required: apply strict ACL (OpenSSH rejects the key if permissions are wrong)
   icacls.exe $authFile /inheritance:r /grant "Administrators:F" /grant "SYSTEM:F"
   ```
3. **On `oaoa`**, add this block to `%USERPROFILE%\.ssh\config`. Verify the Windows username on `minwork` with `$env:USERNAME` (currently `saigo`):
   ```sshconfig
   Host minwork
       HostName minwork
       User saigo
       IdentityFile ~/.ssh/id_ed25519
   ```
4. **Verify on `oaoa`:**
   ```powershell
   ssh minwork
   ```

---

## 3. Windows RDP over Tailscale (`minwork` Windows Pro only)

1. Open **Settings → System → Remote Desktop** on `minwork` and enable **Remote Desktop**.
2. **Do not forward port 3389 on your home router.** Connect only using the Tailscale MagicDNS name or IP address.
3. (Optional security hardening — Run as Administrator on `minwork`): Restrict the RDP Firewall rule to accept connections only from the Tailscale range `100.64.0.0/10` and the local LAN.
4. **Connect from `oaoa`:**
   - Press `Win + R` → type `mstsc /v:minwork` → sign in with your `minwork` Windows account.

---

## 4. Syncthing P2P (`D:\Workspace\local` & `D:\Workspace\scratch`)

1. Start Syncthing on both `minwork` and `oaoa` (open the web UI at `http://127.0.0.1:8384`).
2. Configure Syncthing to start automatically at Windows sign-in (via the Windows Startup folder or Task Scheduler running `syncthing --no-console --no-browser`).
3. Pair `minwork` ↔ `oaoa` using their **Device ID**.
4. Share exactly **2 folders**:
   - `D:\Workspace\local` (Folder ID: `workspace-local`)
   - `D:\Workspace\scratch` (Folder ID: `workspace-scratch`)
5. Verify each folder contains `.stignore`. `env-bootstrap.ps1` copies this file from `manifests/syncthing.stignore`.
6. *(Tip for external networks)*: In Syncthing remote device settings under **Addresses**, keep `dynamic` or add `tcp://minwork:22000`. That address connects directly over Tailscale even across different Wi-Fi networks.
