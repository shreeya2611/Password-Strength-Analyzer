# Complete GitHub Connection Setup 🚀

## ⚠️ ERROR: Git Not Installed

Your computer doesn't have Git installed yet. Follow these steps to install and connect to GitHub.

---

## **STEP 1: Install Git**

### **Download Git for Windows**

1. Go to: https://git-scm.com/download/windows
2. Click the automatic installer (the large download button)
3. File will be: `Git-2.x.x-64-bit.exe`

### **Run Git Installer**

1. Open the downloaded file
2. Click **Next** through the installation
3. When asked "Choose the default editor", select **Visual Studio Code** from dropdown
4. Keep all defaults and click **Install**
5. **Restart your computer** after installation completes

---

## **STEP 2: Configure Git**

After restart, open PowerShell and run these commands:

```bash
git config --global user.name "Your Name Here"
git config --global user.email "your.email@gmail.com"
```

**Example:**
```bash
git config --global user.name "Shreeyaa"
git config --global user.email "shreeyaa@gmail.com"
```

Verify it worked:
```bash
git config --global --list
```

---

## **STEP 3: Create GitHub Account (if you don't have one)**

1. Go to: https://github.com/signup
2. Enter your email, create password, username
3. **Verify your email** (check inbox)

---

## **STEP 4: Create Personal Access Token**

1. Go to: https://github.com/settings/tokens
2. Click **"Generate new token"** → **"Generate new token (classic)"**
3. Name it: `git-password`
4. Expiration: `90 days`
5. Select scopes:
   - ✅ `repo` (all)
   - ✅ `gist`
6. Click **"Generate token"**
7. **COPY the token** (you won't see it again!)
8. Save it somewhere safe (Notepad for now)

---

## **STEP 5: Upload Project to GitHub**

### **5a. Create GitHub Repository**

1. Go to: https://github.com/new
2. Fill in:
   - **Repository name:** `password-strength-analyzer`
   - **Description:** `Python password strength analyzer`
   - **Public** (anyone can see)
   - ✅ Add .gitignore → Python
3. Click **Create repository**
4. **Copy the HTTPS URL** shown (example: `https://github.com/YOUR_USERNAME/password-strength-analyzer.git`)

### **5b. Initialize Git in Your Project**

Open **PowerShell** (not VSCode terminal yet) and run:

```bash
cd "c:\Users\Shreeyaa\Desktop\SOC Mini"
git init
git add .
git commit -m "Initial commit: Password Strength Analyzer"
git remote add origin https://github.com/YOUR_USERNAME/password-strength-analyzer.git
git branch -M main
git push -u origin main
```

**Replace:**
- `YOUR_USERNAME` with your GitHub username

### **5c. Enter Credentials When Prompted**

When PowerShell asks:
- **Username:** Your GitHub username
- **Password:** Paste the Personal Access Token you copied

---

## **COMPLETE COMMAND SEQUENCE** ✅

Copy and run this entire block:

```bash
cd "c:\Users\Shreeyaa\Desktop\SOC Mini"
git init
git add .
git commit -m "Initial commit: Password Strength Analyzer"
git remote add origin https://github.com/YOUR_USERNAME/password-strength-analyzer.git
git branch -M main
git push -u origin main
```

---

## **Verify Success** 🎉

1. Go to: `https://github.com/YOUR_USERNAME/password-strength-analyzer`
2. You should see all your files there:
   - ✅ password_strength_analyzer.py
   - ✅ interactive_analyzer.py
   - ✅ README.md
   - ✅ SAMPLE_OUTPUT.txt

---

## **Troubleshooting**

### ❌ "Git command not found" after restart
- Restart VS Code (close completely, reopen)
- If still not found, check your PATH or reinstall Git

### ❌ "Invalid authentication"
- Double-check your Personal Access Token (no extra spaces)
- Regenerate a new token if needed

### ❌ "fatal: 'origin' does not appear to be a git repository"
- Make sure you're in the correct folder: `cd "c:\Users\Shreeyaa\Desktop\SOC Mini"`
- Check you added the remote correctly: `git remote -v`

### ❌ "Repository already exists on origin"
- Run: `git remote remove origin`
- Then add it again with correct URL

---

## **Next Steps After Upload**

To push future changes:

```bash
git add .
git commit -m "Your message here"
git push
```

---

**Follow these steps and let me know when you complete Step 1 (Git installation)!** 
