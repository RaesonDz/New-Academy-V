#!/usr/bin/env python3
import os
import re

# Dictionary of replacements - focusing on remaining ones
replacements = {
    "url_for('catalog')": "url_for('pages.catalog')",
    "url_for('verification')": "url_for('pages.verification')",
    "url_for('about')": "url_for('pages.about')",
    "url_for('mastery')": "url_for('pages.mastery')",
    "url_for('standards')": "url_for('pages.standards')",
    "url_for('security_audit')": "url_for('pages.security_audit')",
    "url_for('dashboard_settings')": "url_for('dashboard.settings')",
    "url_for('dashboard_logout')": "url_for('auth.logout')",
    "url_for('dashboard_add_project')": "url_for('dashboard.add_project')",
    "url_for('dashboard_general')": "url_for('dashboard.general')",
    "url_for('dashboard_messages')": "url_for('dashboard.messages')",
    "url_for('access_instructions')": "url_for('dashboard.access_instructions')",
    "url_for('dashboard_internal_send')": "url_for('dashboard.internal_send')",
    "url_for('dashboard_internal_messages')": "url_for('dashboard.internal_messages')",
    "url_for('dashboard_internal_compose')": "url_for('dashboard.internal_compose')",
    "url_for('dashboard_internal_view')": "url_for('dashboard.internal_view')",
    "url_for('dashboard_reply_message')": "url_for('dashboard.reply_message')",
    "url_for('dashboard_delete_message')": "url_for('dashboard.delete_message')",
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
                
                # Write back if changed
                if content != original_content:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(content)
                    updated_count += 1
                    print(f"✓ Updated: {filepath}")
            except Exception as e:
                print(f"✗ Error processing {filepath}: {e}")

print(f"\n✓ Total files updated: {updated_count}")
