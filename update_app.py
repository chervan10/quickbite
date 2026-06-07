import re

file_path = 'quickbite.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update foods array to include image property instead of emoji
food_images = {
    '1/2 Frango grelhado': r'file:///C:/Users/Chervan/.gemini/antigravity/brain/ef13bce6-f2be-4383-a4ad-c2d10a8096d4/frango_grelhado_1780790137514.png',
    'Matapa': r'file:///C:/Users/Chervan/.gemini/antigravity/brain/ef13bce6-f2be-4383-a4ad-c2d10a8096d4/matapa_1780790148988.png',
    'Peixe frito': r'file:///C:/Users/Chervan/.gemini/antigravity/brain/ef13bce6-f2be-4383-a4ad-c2d10a8096d4/peixe_frito_1780790160554.png',
    'Feijão + arroz': r'file:///C:/Users/Chervan/.gemini/antigravity/brain/ef13bce6-f2be-4383-a4ad-c2d10a8096d4/feijao_arroz_1780790172923.png',
    'Hot Dog': r'file:///C:/Users/Chervan/.gemini/antigravity/brain/ef13bce6-f2be-4383-a4ad-c2d10a8096d4/hot_dog_1780790184014.png',
    'Hamburger': r'file:///C:/Users/Chervan/.gemini/antigravity/brain/ef13bce6-f2be-4383-a4ad-c2d10a8096d4/hamburger_1780790195449.png',
    'Sumo natural': r'file:///C:/Users/Chervan/.gemini/antigravity/brain/ef13bce6-f2be-4383-a4ad-c2d10a8096d4/mango_juice_1780790206723.png',
    'Água mineral': r'file:///C:/Users/Chervan/.gemini/antigravity/brain/ef13bce6-f2be-4383-a4ad-c2d10a8096d4/water_bottle_1780790217411.png'
}

for name, img_path in food_images.items():
    pattern = r"(name:\s*['\"]" + re.escape(name) + r"['\"].*?)emoji:\s*['\"].*?['\"]"
    content = re.sub(pattern, r'\1image: "' + img_path.replace('\\', '/') + '"', content, flags=re.DOTALL)

# Update DOM elements to use the image instead of emoji
# renderMenu()
content = re.sub(
    r'<div style="background:\$\{f\.color\}; height:90px; border-radius:10px 10px 0 0; display:flex; align-items:center; justify-content:center; font-size:40px; cursor:pointer;" onclick="viewFood\(\$\{f\.id\}\)">\$\{f\.emoji\}</div>',
    r'<img src="${f.image}" style="width:100%; height:90px; object-fit:cover; border-radius:10px 10px 0 0; cursor:pointer; background:${f.color};" onclick="viewFood(${f.id})">',
    content
)

# viewFood()
content = re.sub(
    r'<div style="background:\$\{f\.color\}; height:180px; display:flex; align-items:center; justify-content:center; font-size:80px;">\$\{f\.emoji\}</div>',
    r'<img src="${f.image}" style="width:100%; height:180px; object-fit:cover; background:${f.color};">',
    content
)

# renderCart()
content = re.sub(
    r'<div style="width:50px; height:50px; background:\$\{f\.color\}; border-radius:10px; display:flex; align-items:center; justify-content:center; font-size:24px; margin-right:12px;">\$\{f\.emoji\}</div>',
    r'<img src="${f.image}" style="width:50px; height:50px; object-fit:cover; border-radius:10px; margin-right:12px; background:${f.color};">',
    content
)

# renderAdminMenu()
content = re.sub(
    r'<div style="width:40px; height:40px; background:\$\{f\.color\}; border-radius:8px; display:flex; align-items:center; justify-content:center; font-size:20px; margin-right:12px;">\$\{f\.emoji\}</div>',
    r'<img src="${f.image}" style="width:40px; height:40px; object-fit:cover; border-radius:8px; margin-right:12px; background:${f.color};">',
    content
)

# 2. Add validation logic and Forgot Password Screen
validation_functions = """
    // --- Validation Utilities ---
    function showError(inputId, message) {
        const input = document.getElementById(inputId);
        if(input) {
            input.classList.add('field-error');
            let errorMsg = input.nextElementSibling;
            if(!errorMsg || !errorMsg.classList.contains('error-msg')) {
                errorMsg = document.createElement('div');
                errorMsg.className = 'error-msg active';
                input.parentNode.insertBefore(errorMsg, input.nextSibling);
            }
            errorMsg.textContent = message;
            errorMsg.classList.add('active');
        }
    }

    function clearError(inputId) {
        const input = document.getElementById(inputId);
        if(input) {
            input.classList.remove('field-error');
            const errorMsg = input.nextElementSibling;
            if(errorMsg && errorMsg.classList.contains('error-msg')) {
                errorMsg.classList.remove('active');
            }
        }
    }

    function validateEmail(email) {
        return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
    }
"""

# Inject validation functions at the start of JS
content = content.replace('const foods = [', validation_functions + '\n    const foods = [')

# Update signin anchor for forgot password
content = content.replace('<span style="color: var(--accent); font-weight: 600; cursor: pointer;">Forgot Password?</span>', 
                          '<span onclick="showScreen(\'screen-forgot-pwd\')" style="color: var(--accent); font-weight: 600; cursor: pointer;">Forgot Password?</span>')

# Add Forgot Password Screen HTML
forgot_pwd_html = """
        <!-- SP-Forgot-Password -->
        <div id="screen-forgot-pwd" class="screen">
            <div class="screen-header">
                <div style="display:flex; align-items:center; cursor:pointer;" onclick="showScreen('screen-signin')">
                    <svg viewBox="0 0 24 24" style="width:20px; height:20px; fill:var(--white); margin-right:8px;"><path d="M20 11H7.83l5.59-5.59L12 4l-8 8 8 8 1.41-1.41L7.83 13H20v-2z"/></svg>
                    <span style="font-size:14px; font-weight:500;">Back</span>
                </div>
                <div style="font-size:14px; font-weight:600;">Reset Password</div>
                <div style="width:20px;"></div>
            </div>
            
            <div class="scroll-content p-16">
                <h3 style="font-size:18px; color:var(--primary); font-weight:700; margin-bottom:8px;">Reset your password</h3>
                <p style="font-size:11px; color:var(--text-muted); margin-bottom:24px;">Enter your student email and a new password to reset your account.</p>

                <div class="form-field">
                    <label class="field-label">Student Email / ID</label>
                    <input type="text" id="reset-email" class="field-input" placeholder="e.g. 202300046" oninput="clearError('reset-email')">
                </div>
                
                <div class="form-field">
                    <label class="field-label">New Password</label>
                    <input type="password" id="reset-pwd" class="field-input" placeholder="Min 8 characters" oninput="clearError('reset-pwd'); checkResetPwd()">
                    <div id="reset-pwd-bar" class="progress-bar" style="background:#e0e0e0; margin-top:6px; margin-bottom:6px;"><div id="reset-pwd-fill" class="progress-fill" style="width:0%; background:var(--danger);"></div></div>
                    <ul style="font-size:9px; color:#888; list-style:none; padding-left:4px; line-height:1.5;">
                        <li id="reset-req-len" style="display:flex; align-items:center;">&bull; Minimum 8 characters</li>
                        <li id="reset-req-num" style="display:flex; align-items:center;">&bull; Contains a number</li>
                        <li id="reset-req-spec" style="display:flex; align-items:center;">&bull; Contains a special character</li>
                    </ul>
                </div>

                <div class="form-field mt-16">
                    <label class="field-label">Confirm New Password</label>
                    <input type="password" id="reset-pwd-confirm" class="field-input" placeholder="Repeat your new password" oninput="clearError('reset-pwd-confirm')">
                </div>

                <button class="btn-primary" style="margin-top:24px;" onclick="doResetPassword()">Reset Password</button>
            </div>
        </div>
"""

content = content.replace('<!-- SP-OB1: Onboarding Start -->', forgot_pwd_html + '\n        <!-- SP-OB1: Onboarding Start -->')


# Inject Forgot Password logic into JS
forgot_pwd_js = """
    function checkResetPwd() {
        const p = document.getElementById('reset-pwd').value;
        const len = document.getElementById('reset-req-len');
        const num = document.getElementById('reset-req-num');
        const spec = document.getElementById('reset-req-spec');
        const fill = document.getElementById('reset-pwd-fill');

        let strength = 0;
        
        if (p.length >= 8) { len.style.color = 'var(--success)'; strength += 33; }
        else { len.style.color = '#888'; }

        if (/[0-9]/.test(p)) { num.style.color = 'var(--success)'; strength += 33; }
        else { num.style.color = '#888'; }

        if (/[^a-zA-Z0-9]/.test(p)) { spec.style.color = 'var(--success)'; strength += 34; }
        else { spec.style.color = '#888'; }

        fill.style.width = strength + '%';
        if (strength < 50) fill.style.background = 'var(--danger)';
        else if (strength < 90) fill.style.background = 'var(--warning)';
        else fill.style.background = 'var(--success)';
    }

    function doResetPassword() {
        const email = document.getElementById('reset-email').value.trim();
        const pwd = document.getElementById('reset-pwd').value;
        const confirm = document.getElementById('reset-pwd-confirm').value;
        
        let valid = true;
        if (!email) { showError('reset-email', 'Email/ID is required'); valid = false; }
        if (pwd.length < 8 || !/[0-9]/.test(pwd) || !/[^a-zA-Z0-9]/.test(pwd)) {
            showError('reset-pwd', 'Password does not meet requirements'); valid = false;
        }
        if (pwd !== confirm) { showError('reset-pwd-confirm', 'Passwords do not match'); valid = false; }

        if (!valid) return;

        showToast('Password reset successfully!');
        setTimeout(() => {
            showScreen('screen-signin');
        }, 1500);
    }
"""
content = content.replace('function showScreen(screenId)', forgot_pwd_js + '\n    function showScreen(screenId)')


# Add validations to existing functions (using safe regex/replaces)
# doSignIn
old_do_signin = """
    function doSignIn() {
        appState.userRole = appState.tempRole;
        if (appState.userRole === 'student') {
            appState.userName = 'Chervan';
            showScreen('screen-home');
        } else {
            appState.userName = 'Admin';
            showScreen('screen-admin-dash');
        }
    }
"""
new_do_signin = """
    function doSignIn() {
        const idInput = document.getElementById('login-id');
        const pwdInput = document.getElementById('login-pwd');
        let valid = true;
        if(!idInput.value.trim()) { showError('login-id', 'ID/Email is required'); valid = false; }
        if(!pwdInput.value) { showError('login-pwd', 'Password is required'); valid = false; }
        if(!valid) return;

        appState.userRole = appState.tempRole;
        if (appState.userRole === 'student') {
            appState.userName = 'Chervan';
            showScreen('screen-home');
        } else {
            appState.userName = 'Admin';
            showScreen('screen-admin-dash');
        }
    }
"""
content = content.replace(old_do_signin, new_do_signin)


with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
