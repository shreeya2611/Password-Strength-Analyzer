# Git Installation - Alternative Methods 🛠️

If you're getting "page doesn't exist" error, try these alternatives:

---

## **Method 1: Direct Download Link (Recommended)**

Use this exact link:
```
https://github.com/git-for-windows/git/releases/download/v2.45.0.windows.1/Git-2.45.0-64-bit.exe
```

**Steps:**
1. Copy the link above
2. Paste in your browser address bar
3. Press Enter
4. File will download automatically
5. Run the installer

---

## **Method 2: Use GitHub Releases Page**

1. Go to: https://github.com/git-for-windows/git/releases
2. Look for the latest version
3. Download: `Git-2.x.x-64-bit.exe`
4. Run the installer

---

## **Method 3: Use Windows Package Manager (easiest)**

Open **PowerShell as Administrator** and run:

```bash
winget install --id Git.Git -e --source winget
```

If you get "winget not found", skip to Method 4.

---

## **Method 4: Use Chocolatey**

If you have Chocolatey installed, open **PowerShell as Administrator** and run:

```bash
choco install git -y
```

If Chocolatey not installed:
```bash
Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))
```

Then install Git:
```bash
choco install git -y
```

---

## **Method 5: Manual Installation Without Git**

Since Git is not accessible, I can help you create a **simplified upload method** using GitHub's web interface:

### **5a. Create GitHub Account**
1. Go to: https://github.com/signup
2. Enter email, password, username
3. Verify your email

### **5b. Create Repository**
1. Go to: https://github.com/new
2. Repository name: `password-strength-analyzer`
3. Click **Create repository**

### **5c. Upload Files Manually**
1. Click **Add file** → **Upload files**
2. Select all these files from your computer:
   - `password_strength_analyzer.py`
   - `interactive_analyzer.py`
   - `README.md`
   - `SAMPLE_OUTPUT.txt`
3. Click **Commit changes**

**Done! Your project is on GitHub!** 🎉

---

## **Quick Checklist**

- [ ] Can you open other websites? (test: https://google.com)
- [ ] Internet connection working?
- [ ] Firewall or antivirus blocking downloads?

If answers are YES, try:
- **Restart your computer**
- **Restart your browser**
- **Clear browser cache** (Ctrl+Shift+Delete)
- **Try a different browser** (Chrome, Firefox, Edge)

---

## **After Git Installation**

Once Git is installed (using any method above), restart VS Code and run:

```bash
cd "c:\Users\Shreeyaa\Desktop\SOC Mini"
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/password-strength-analyzer.git
git branch -M main
git push -u origin main
```

---

## **Still Having Issues?**

Try this command in PowerShell to check if Git is installed:

```bash
git --version
```

If it shows a version number, Git is installed!

---

**Which method would you like to try? Or try Method 5 (manual web upload) - it's fastest!**
