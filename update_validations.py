import re

file_path = 'quickbite.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace saveOb2
old_ob2 = """
    function saveOb2() {
        appState.onboarding.name = document.getElementById('ob-name').value;
        appState.onboarding.username = document.getElementById('ob-user').value;
        showScreen('screen-ob3');
    }
"""
new_ob2 = """
    function saveOb2() {
        const nameInput = document.getElementById('ob-name');
        const userInput = document.getElementById('ob-user');
        let valid = true;
        
        if(!nameInput.value.trim()) { showError('ob-name', 'Full name is required'); valid = false; }
        else { clearError('ob-name'); }
        
        const username = userInput.value.trim();
        if(!username) { showError('ob-user', 'Username is required'); valid = false; }
        else if(/\\s/.test(username)) { showError('ob-user', 'Username cannot contain spaces'); valid = false; }
        else { clearError('ob-user'); }

        if(!valid) return;

        appState.onboarding.name = nameInput.value;
        appState.onboarding.username = username;
        showScreen('screen-ob3');
    }
"""
if old_ob2 in content:
    content = content.replace(old_ob2, new_ob2)

# Replace saveOb3
old_ob3 = """
    function saveOb3() {
        appState.onboarding.studentId = document.getElementById('ob-id').value;
        appState.onboarding.class = document.getElementById('ob-class').value;
        showScreen('screen-ob4');
    }
"""
new_ob3 = """
    function saveOb3() {
        const idInput = document.getElementById('ob-id');
        const classInput = document.getElementById('ob-class');
        let valid = true;
        
        if(!idInput.value.trim()) { showError('ob-id', 'Student ID is required'); valid = false; }
        else { clearError('ob-id'); }
        
        if(!classInput.value.trim()) { showError('ob-class', 'Class is required'); valid = false; }
        else { clearError('ob-class'); }
        
        if(!appState.onboarding.year) {
            showToast('Please select your course year');
            valid = false;
        }

        if(!valid) return;

        appState.onboarding.studentId = idInput.value;
        appState.onboarding.class = classInput.value;
        showScreen('screen-ob4');
    }
"""
if old_ob3 in content:
    content = content.replace(old_ob3, new_ob3)

# Replace saveOb5
old_ob5 = """
    function saveOb5() {
        appState.onboarding.email = document.getElementById('ob-email').value;
        appState.onboarding.pwd = document.getElementById('ob-pwd').value;
        showScreen('screen-ob6');
        
        // Auto-finish onboarding and login
        setTimeout(() => {
            appState.userRole = 'student';
            appState.userName = appState.onboarding.name;
            showScreen('screen-home');
        }, 3000);
    }
"""
new_ob5 = """
    function saveOb5() {
        const emailInput = document.getElementById('ob-email');
        const pwdInput = document.getElementById('ob-pwd');
        const confirmInput = document.getElementById('ob-pwd-confirm');
        let valid = true;
        
        if(!emailInput.value.trim() || !validateEmail(emailInput.value.trim())) { 
            showError('ob-email', 'Valid email is required'); valid = false; 
        } else { clearError('ob-email'); }
        
        const pwd = pwdInput.value;
        if(pwd.length < 8 || !/[0-9]/.test(pwd) || !/[^a-zA-Z0-9]/.test(pwd)) { 
            showError('ob-pwd', 'Password must meet all requirements'); valid = false; 
        } else { clearError('ob-pwd'); }
        
        if(pwd !== confirmInput.value) {
            showError('ob-pwd-confirm', 'Passwords do not match'); valid = false;
        } else { clearError('ob-pwd-confirm'); }

        if(!valid) return;

        appState.onboarding.email = emailInput.value;
        appState.onboarding.pwd = pwd;
        showScreen('screen-ob6');
        
        // Auto-finish onboarding and login
        setTimeout(() => {
            appState.userRole = 'student';
            appState.userName = appState.onboarding.name;
            showScreen('screen-home');
        }, 3000);
    }
"""
if old_ob5 in content:
    content = content.replace(old_ob5, new_ob5)

# Replace saveNewItem
old_save_item = """
    function saveNewItem() {
        const n = document.getElementById('add-name').value;
        const p = parseInt(document.getElementById('add-price').value);
        const q = parseInt(document.getElementById('add-qty').value);
        
        const newItem = {
            id: foods.length + 1,
            name: n || 'New Dish',
            category: appState.tempAdminCat || 'Meals',
            price: p || 0,
            image: appState.tempAdminEmoji || '🍽️',
            color: '#F0F2F8',
            available: true,
            qty: q || 0
        };
        
        foods.push(newItem);
        showToast('Item added successfully');
        showScreen('screen-admin-menu');
    }
"""
new_save_item = """
    function saveNewItem() {
        const n = document.getElementById('add-name');
        const p = document.getElementById('add-price');
        const q = document.getElementById('add-qty');
        let valid = true;
        
        if(!n.value.trim()) { showError('add-name', 'Dish name is required'); valid = false; } else clearError('add-name');
        if(!p.value || parseInt(p.value) <= 0) { showError('add-price', 'Price must be greater than 0'); valid = false; } else clearError('add-price');
        if(!q.value || parseInt(q.value) < 0) { showError('add-qty', 'Quantity must be 0 or more'); valid = false; } else clearError('add-qty');
        
        if(!valid) {
            showToast('Please fill in all required fields correctly');
            return;
        }
        
        const newItem = {
            id: foods.length + 1,
            name: n.value.trim(),
            category: appState.tempAdminCat || 'Meals',
            price: parseInt(p.value),
            image: appState.tempAdminEmoji || 'file:///C:/Users/Chervan/.gemini/antigravity/brain/ef13bce6-f2be-4383-a4ad-c2d10a8096d4/frango_grelhado_1780790137514.png',
            color: '#F0F2F8',
            available: true,
            qty: parseInt(q.value)
        };
        
        foods.push(newItem);
        showToast('Item added successfully');
        showScreen('screen-admin-menu');
    }
"""
if old_save_item in content:
    content = content.replace(old_save_item, new_save_item)


with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
