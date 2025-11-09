# Environment Variables for Render Deployment

## Required Environment Variables

When deploying to Render, add these environment variables in the Render Dashboard under your Web Service → Environment section.

### 1. SECRET_KEY
**Purpose**: Used by Flask for session management and security.

**How to generate**:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

**Example value**: 
```
a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2
```

**In Render**: 
- Key: `SECRET_KEY`
- Value: (paste the generated key)

---

### 2. MYSQL_HOST
**Purpose**: MySQL server hostname from Clever Cloud

**Value**: 
```
boi0pgurjvnohaskeimp-mysql.services.clever-cloud.com
```

**In Render**: 
- Key: `MYSQL_HOST`
- Value: `boi0pgurjvnohaskeimp-mysql.services.clever-cloud.com`

---

### 3. MYSQL_USER
**Purpose**: MySQL username from Clever Cloud

**Value**: 
```
uecut3bauoldwhig
```

**In Render**: 
- Key: `MYSQL_USER`
- Value: `uecut3bauoldwhig`

---

### 4. MYSQL_PASSWORD
**Purpose**: MySQL password from Clever Cloud

**Value**: 
```
YOUR_ACTUAL_PASSWORD_FROM_CLEVER_CLOUD
```

⚠️ **IMPORTANT**: Replace this with your actual password from Clever Cloud dashboard!

**In Render**: 
- Key: `MYSQL_PASSWORD`
- Value: (your actual Clever Cloud MySQL password)

---

### 5. MYSQL_DATABASE
**Purpose**: MySQL database name from Clever Cloud

**Value**: 
```
boi0pgurjvnohaskeimp
```

**In Render**: 
- Key: `MYSQL_DATABASE`
- Value: `boi0pgurjvnohaskeimp`

---

### 6. MYSQL_PORT
**Purpose**: MySQL server port

**Value**: 
```
3306
```

**In Render**: 
- Key: `MYSQL_PORT`
- Value: `3306`

---

## Quick Copy-Paste for Render

Add these in Render Dashboard (replace the password and secret key with actual values):

```
SECRET_KEY = <run: python -c "import secrets; print(secrets.token_hex(32))">
MYSQL_HOST = boi0pgurjvnohaskeimp-mysql.services.clever-cloud.com
MYSQL_USER = uecut3bauoldwhig
MYSQL_PASSWORD = <YOUR_PASSWORD_HERE>
MYSQL_DATABASE = boi0pgurjvnohaskeimp
MYSQL_PORT = 3306
```

## How to Add in Render

1. Go to your Web Service in Render Dashboard
2. Navigate to "Environment" tab
3. Click "Add Environment Variable"
4. Add each variable one by one
5. Click "Save Changes"
6. Render will automatically redeploy with new variables

## Security Notes

- ⚠️ Never commit `.env` file to Git
- ✅ Use `.env.example` as a template (no sensitive data)
- ✅ Store actual credentials only in Render's environment variables
- ✅ Generate a new SECRET_KEY for production (don't use example values)

## Testing Locally

Create a `.env` file (this file is gitignored):
```bash
SECRET_KEY=your-generated-secret-key-here
MYSQL_HOST=boi0pgurjvnohaskeimp-mysql.services.clever-cloud.com
MYSQL_USER=uecut3bauoldwhig
MYSQL_PASSWORD=your-actual-password
MYSQL_DATABASE=boi0pgurjvnohaskeimp
MYSQL_PORT=3306
```

Then install python-dotenv and load it in development:
```bash
pip install python-dotenv
```
