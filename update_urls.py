#!/usr/bin/env python3
import os

# Dictionary of replacements
replacements = {
    # Route function name changes
    "url_for('landing'": "url_for('pages.landing'",
    "url_for('index')": "url_for('pages.index')",
    "url_for('dashboard')": "url_for('dashboard.index')",
    "url_for('dashboard_login')": "url_for('auth.login')",
    "url_for('dashboard_logout')": "url_for('auth.logout')",
    "url_for('user_portfolio'": "url_for('portfolio.user_portfolio'",
    "url_for('cv_preview')": "url_for('portfolio.cv_preview')",
    "url_for('download_cv')": "url_for('portfolio.download_cv')",
    "url_for('contact')": "url_for('portfolio.contact')",
    "url_for('contact_academy')": "url_for('pages.contact_academy')",
    "url_for('access_instructions')": "url_for('dashboard.access_instructions')",
    "url_for('dashboard_general')": "url_for('dashboard.general')",
    "url_for('dashboard_about')": "url_for('dashboard.about')",
    "url_for('dashboard_skills')": "url_for('dashboard.skills')",
    "url_for('dashboard_projects')": "url_for('dashboard.projects')",
    "url_for('dashboard_add_project')": "url_for('dashboard.add_project')",
    "url_for('dashboard_edit_project'": "url_for('dashboard.edit_project'",
    "url_for('dashboard_contact')": "url_for('dashboard.contact')",
    "url_for('dashboard_social')": "url_for('dashboard.social')",
    "url_for('dashboard_settings')": "url_for('dashboard.settings')",
    "url_for('dashboard_clients')": "url_for('dashboard.clients')",
    "url_for('dashboard_add_client')": "url_for('dashboard.add_client')",
    "url_for('dashboard_edit_client'": "url_for('dashboard.edit_client'",
    "url_for('dashboard_view_client'": "url_for('dashboard.view_client'",
    "url_for('dashboard_delete_client'": "url_for('dashboard.delete_client'",
    "url_for('dashboard_messages'": "url_for('dashboard.messages'",
    "url_for('dashboard_internal_messages')": "url_for('dashboard.internal_messages')",
    "url_for('dashboard_internal_compose'": "url_for('dashboard.internal_compose'",
    "url_for('dashboard_internal_send')": "url_for('dashboard.internal_send')",
    "url_for('dashboard_internal_view'": "url_for('dashboard.internal_view'",
    "url_for('dashboard_reply_message'": "url_for('dashboard.reply_message'",
    "url_for('dashboard_view_message'": "url_for('dashboard.view_message'",
    "url_for('dashboard_delete_message'": "url_for('dashboard.delete_message'",
    "url_for('dashboard_users')": "url_for('dashboard.users')",
    "url_for('dashboard_view_user'": "url_for('dashboard.view_user'",
    "url_for('dashboard_add_user')": "url_for('dashboard.add_user')",
    "url_for('toggle_user_demo'": "url_for('dashboard.toggle_user_demo'",
    "url_for('delete_user'": "url_for('dashboard.delete_user'",
    "url_for('dashboard_toggle_user_verification'": "url_for('dashboard.dashboard_toggle_user_verification'",
    "url_for('dashboard_change_password')": "url_for('dashboard.dashboard_change_password')",
}

# Also handle request.endpoint comparisons
endpoint_replacements = {
    "request.endpoint == 'dashboard'": "request.endpoint == 'dashboard.index'",
    "request.endpoint == 'dashboard_login'": "request.endpoint == 'auth.login'",
    "request.endpoint == 'dashboard_logout'": "request.endpoint == 'auth.logout'",
    "request.endpoint in ['dashboard_projects',": "request.endpoint in ['dashboard.projects',",
    "request.endpoint == 'dashboard_projects'": "request.endpoint == 'dashboard.projects'",
    "request.endpoint == 'dashboard_general'": "request.endpoint == 'dashboard.general'",
    "request.endpoint == 'dashboard_about'": "request.endpoint == 'dashboard.about'",
    "request.endpoint == 'dashboard_skills'": "request.endpoint == 'dashboard.skills'",
    "request.endpoint == 'dashboard_contact'": "request.endpoint == 'dashboard.contact'",
    "request.endpoint == 'dashboard_social'": "request.endpoint == 'dashboard.social'",
    "request.endpoint == 'dashboard_settings'": "request.endpoint == 'dashboard.settings'",
    "request.endpoint == 'dashboard_clients'": "request.endpoint == 'dashboard.clients'",
    "request.endpoint == 'dashboard_messages'": "request.endpoint == 'dashboard.messages'",
    "request.endpoint == 'dashboard_internal_messages'": "request.endpoint == 'dashboard.internal_messages'",
    "request.endpoint == 'dashboard_users'": "request.endpoint == 'dashboard.users'",
    "request.endpoint == 'access_instructions'": "request.endpoint == 'dashboard.access_instructions'",
}

# Find all HTML templates
template_dir = 'templates'
updated_count = 0

for root, dirs, files in os.walk(template_dir):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                original_content = content
                
                # Apply all replacements
                for old, new in replacements.items():
                    content = content.replace(old, new)
                
                for old, new in endpoint_replacements.items():
                    content = content.replace(old, new)
                
                # Write back if changed
                if content != original_content:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(content)
                    updated_count += 1
                    print(f"✓ Updated: {filepath}")
            except Exception as e:
                print(f"✗ Error processing {filepath}: {e}")

print(f"\n✓ Total files updated: {updated_count}")
