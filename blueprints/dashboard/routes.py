"""
Dashboard Routes - User dashboard management
Handles: All dashboard routes for managing portfolio, projects, clients, messages, etc.
"""

import os
import json
import shutil
import requests
from datetime import datetime
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from flask import render_template, session, redirect, url_for, request, flash, current_app, jsonify, send_file
from utils.data import load_data, save_data
from utils.decorators import login_required, admin_required, disable_in_demo
from utils.helpers import allowed_file, get_clients_stats, create_backup, get_backups_list
from utils.security import get_admin_credentials
from utils.notifications import send_telegram_notification, get_telegram_credentials, load_smtp_config, send_event_notification_async, send_email
from models import User, db, Message
from . import dashboard_bp


@dashboard_bp.route('/')
@login_required
def index():
    """Main dashboard page"""
    username = session.get('username')
    is_admin = session.get('is_admin', False)
    data = load_data()

    if is_admin:
        stats = {
            'users': len(data.get('users', [])),
            'active_portfolios': len([
                u for u in data.get('users', []) if not u.get('is_demo', True)
            ]),
            'messages': 0,
            'visitors': 0
        }
        for port in data.get('portfolios', {}).values():
            stats['messages'] += len(port.get('messages', []))
            stats['visitors'] += port.get('visitors', {}).get('total', 0)
    else:
        user_data = data.get('portfolios', {}).get(username, {})
        stats = {
            'projects': len(user_data.get('projects', [])),
            'skills': len(user_data.get('skills', [])),
            'messages': len(user_data.get('messages', [])),
            'unread_messages': len([
                m for m in user_data.get('messages', [])
                if not m.get('read', False)
            ]),
            'visitors': user_data.get('visitors', {}).get('total', 0),
            'today_visitors': len(user_data.get('visitors', {}).get('today', []))
        }
    return render_template('dashboard/index.html', data=data, stats=stats)


@dashboard_bp.route('/general', methods=['GET', 'POST'])
@login_required
@disable_in_demo
def general():
    """Edit general information"""
    username = session.get('username')
    data = load_data(username=username)

    if request.method == 'POST':
        data['name'] = request.form.get('name', '')
        data['title'] = request.form.get('title', '')
        data['description'] = request.form.get('description', '')

        if 'photo' in request.files:
            file = request.files['photo']
            if file and file.filename and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filename = f"profile_{username}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{filename}"
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                data['photo'] = f"static/assets/uploads/{filename}"

        save_data(data, username=username)
        flash('General information saved successfully', 'success')
        return redirect(url_for('dashboard.general'))

    return render_template('dashboard/general.html', data=data)


@dashboard_bp.route('/about', methods=['GET', 'POST'])
@login_required
@disable_in_demo
def about():
    """Edit about section"""
    username = session.get('username')
    data = load_data(username=username)

    if request.method == 'POST':
        data['about'] = request.form.get('about', '')
        save_data(data, username=username)
        flash('About section saved successfully', 'success')
        return redirect(url_for('dashboard.about'))

    return render_template('dashboard/about.html', data=data)


@dashboard_bp.route('/skills', methods=['GET', 'POST'])
@login_required
@disable_in_demo
def skills():
    """Edit skills section"""
    username = session.get('username')
    data = load_data(username=username)

    if request.method == 'POST':
        skills = []
        skill_names = request.form.getlist('skill_name[]')
        skill_levels = request.form.getlist('skill_level[]')

        for name, level in zip(skill_names, skill_levels):
            name_clean = name.strip()
            if name_clean:
                try:
                    level_int = int(level)
                    if not (0 <= level_int <= 100):
                        level_int = 0
                except (ValueError, TypeError):
                    level_int = 0
                    
                skills.append({
                    'name': name_clean,
                    'level': level_int
                })

        data['skills'] = skills
        save_data(data, username=username)
        flash('Skills saved successfully', 'success')
        return redirect(url_for('dashboard.skills'))

    return render_template('dashboard/skills.html', data=data)


@dashboard_bp.route('/projects')
@login_required
@disable_in_demo
def projects():
    """List all projects"""
    username = session.get('username')
    data = load_data(username=username)
    return render_template('dashboard/projects.html', data=data)


@dashboard_bp.route('/projects/add', methods=['GET', 'POST'])
@login_required
@disable_in_demo
def add_project():
    """Add new project"""
    username = session.get('username')
    if request.method == 'POST':
        data = load_data(username=username)

        project_ids = [p.get('id', 0) for p in data.get('projects', [])]
        new_id = max(project_ids) + 1 if project_ids else 1

        image_path = "static/assets/project-placeholder.svg"
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filename = f"project_{username}_{new_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{filename}"
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                image_path = f"static/assets/uploads/{filename}"

        technologies = [
            tech.strip()[:50] for tech in request.form.getlist('technologies[]')
            if tech.strip()
        ]
        short_desc = request.form.get('short_description', '').strip()
        full_content = request.form.get('content', '').strip()

        new_project = {
            'id': new_id,
            'title': request.form.get('title', '').strip()[:200],
            'short_description': short_desc[:500],
            'content': full_content,
            'description': short_desc[:500],
            'image': image_path,
            'demo_url': request.form.get('demo_url', '').strip()[:500] or '#',
            'github_url': request.form.get('github_url', '').strip()[:500] or '#',
            'technologies': technologies
        }

        if 'projects' not in data:
            data['projects'] = []
        data['projects'].append(new_project)

        save_data(data, username=username)
        flash('Project added successfully', 'success')
        return redirect(url_for('dashboard.projects'))

    return render_template('dashboard/add_project.html')


@dashboard_bp.route('/projects/edit/<int:project_id>', methods=['GET', 'POST'])
@login_required
@disable_in_demo
def edit_project(project_id):
    """Edit existing project"""
    username = session.get('username')
    data = load_data(username=username)
    project = next(
        (p for p in data.get('projects', []) if p.get('id') == project_id),
        None)

    if not project:
        flash('Project not found', 'error')
        return redirect(url_for('dashboard.projects'))

    if request.method == 'POST':
        short_desc = request.form.get('short_description', '').strip()
        full_content = request.form.get('content', '').strip()

        project['title'] = request.form.get('title', '').strip()[:200]
        project['short_description'] = short_desc[:500]
        project['content'] = full_content
        project['description'] = short_desc[:500]
        project['demo_url'] = request.form.get('demo_url', '').strip()[:500] or '#'
        project['github_url'] = request.form.get('github_url', '').strip()[:500] or '#'

        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filename = f"project_{username}_{project_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{filename}"
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                project['image'] = f"static/assets/uploads/{filename}"

        project['technologies'] = [
            tech.strip()[:50] for tech in request.form.getlist('technologies[]')
            if tech.strip()
        ]

        save_data(data, username=username)
        flash('Project updated successfully', 'success')
        return redirect(url_for('dashboard.projects'))

    return render_template('dashboard/edit_project.html', project=project)


@dashboard_bp.route('/projects/delete/<int:project_id>', methods=['POST'])
@login_required
@disable_in_demo
def delete_project(project_id):
    """Delete project"""
    username = session.get('username')
    data = load_data(username=username)
    data['projects'] = [
        p for p in data.get('projects', []) if p.get('id') != project_id
    ]
    save_data(data, username=username)
    flash('Project deleted successfully', 'success')
    return redirect(url_for('dashboard.projects'))


@dashboard_bp.route('/contact', methods=['GET', 'POST'])
@login_required
@disable_in_demo
def contact():
    """Edit contact information"""
    username = session.get('username')
    data = load_data(username=username)

    if request.method == 'POST':
        if 'contact' not in data:
            data['contact'] = {}

        data['contact']['email'] = request.form.get('email', '')[:100]
        data['contact']['phone'] = request.form.get('phone', '')[:20]
        data['contact']['location'] = request.form.get('location', '')[:200]

        save_data(data, username=username)
        flash('Contact information saved successfully', 'success')
        return redirect(url_for('dashboard.contact'))

    return render_template('dashboard/contact.html', data=data)


@dashboard_bp.route('/social', methods=['GET', 'POST'])
@login_required
@disable_in_demo
def social():
    """Edit social media links"""
    username = session.get('username')
    data = load_data(username=username)

    if request.method == 'POST':
        if 'social' not in data:
            data['social'] = {}

        data['social']['linkedin'] = request.form.get('linkedin', '').strip()[:200]
        data['social']['github'] = request.form.get('github', '').strip()[:200]
        data['social']['twitter'] = request.form.get('twitter', '').strip()[:200]
        data['social']['website'] = request.form.get('website', '').strip()[:200]

        save_data(data, username=username)
        flash('Social links saved successfully', 'success')
        return redirect(url_for('dashboard.social'))

    return render_template('dashboard/social.html', data=data)


@dashboard_bp.route('/settings', methods=['GET', 'POST'])
@login_required
@disable_in_demo
def settings():
    """Dashboard settings page"""
    username = session.get('username')
    data = load_data(username=username)

    if request.method == 'POST':
        if 'settings' not in data:
            data['settings'] = {}

        selected_theme = request.form.get('theme', 'luxury-gold')
        valid_themes = [
            'luxury-gold', 'modern-dark', 'clean-light', 'terracotta-red',
            'vibrant-green', 'silver-grey'
        ]
        if selected_theme in valid_themes:
            data['settings']['theme'] = selected_theme
            save_data(data, username=username)
            flash(f'Theme changed to {selected_theme.replace("-", " ").title()} successfully', 'success')
        else:
            flash('Invalid theme selected', 'error')

        return redirect(url_for('dashboard.settings'))

    themes = [
        {'id': 'luxury-gold', 'name': 'Luxury Gold', 'icon': 'fas fa-crown', 'description': 'Premium & Classic'},
        {'id': 'modern-dark', 'name': 'Modern Dark', 'icon': 'fas fa-zap', 'description': 'Tech & Trendy'},
        {'id': 'clean-light', 'name': 'Clean Light', 'icon': 'fas fa-sun', 'description': 'Minimal & Fresh'},
        {'id': 'terracotta-red', 'name': 'Terracotta Red', 'icon': 'fas fa-fire', 'description': 'Warm & Modern'},
        {'id': 'vibrant-green', 'name': 'Vibrant Green', 'icon': 'fas fa-leaf', 'description': 'Natural & Fresh'},
        {'id': 'silver-grey', 'name': 'Silver Grey', 'icon': 'fas fa-gem', 'description': 'Sophisticated & Modern'}
    ]

    current_theme = data.get('settings', {}).get('theme', 'luxury-gold')
    bot_token, chat_id = get_telegram_credentials(username=username)
    telegram_status = bool(bot_token and chat_id)
    telegram_bot_token_display = (bot_token[:10] + '...' + bot_token[-5:]) if bot_token and len(bot_token) > 15 else ''
    smtp_cfg = load_smtp_config(username=username)
    smtp_host = smtp_cfg.get('host', '')
    smtp_port = smtp_cfg.get('port', '')
    smtp_email = smtp_cfg.get('email', '')
    smtp_status = bool(all([smtp_host, smtp_port, smtp_email, smtp_cfg.get('password')]))

    return render_template('dashboard/settings.html',
                           themes=themes,
                           current_theme=current_theme,
                           data=data,
                           telegram_bot_token=telegram_bot_token_display,
                           telegram_chat_id=chat_id,
                           telegram_status=telegram_status,
                           smtp_host=smtp_host,
                           smtp_port=smtp_port,
                           smtp_email=smtp_email,
                           smtp_status=smtp_status)


@dashboard_bp.route('/telegram', methods=['POST'])
@login_required
@disable_in_demo
def telegram_settings():
    """Update Telegram settings - per-user configuration"""
    username = session.get('username')
    bot_token = request.form.get('bot_token', '').strip()
    chat_id = request.form.get('chat_id', '').strip()

    if not bot_token or not chat_id:
        flash('Please provide both Bot Token and Chat ID', 'error')
        return redirect(url_for('dashboard.settings'))

    try:
        # Test connection to Telegram API
        test_url = f"https://api.telegram.org/bot{bot_token}/getMe"
        response = requests.get(test_url, timeout=5)

        if response.status_code != 200:
            flash('Invalid Telegram Bot Token. Please check and try again.', 'error')
            return redirect(url_for('dashboard.settings'))

        # Send test message
        test_message_url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        test_payload = {
            'chat_id': chat_id,
            'text': '✅ Telegram notifications configured successfully for your Codexx Portfolio!',
            'parse_mode': 'HTML'
        }
        test_response = requests.post(test_message_url, json=test_payload, timeout=5)

        if test_response.status_code != 200:
            flash('Invalid Telegram Chat ID or permission denied. Please check and try again.', 'error')
            return redirect(url_for('dashboard.settings'))

        # Save to user data (per-user configuration)
        data = load_data(username=username)
        if 'notifications' not in data:
            data['notifications'] = {}

        data['notifications']['telegram'] = {
            'bot_token': bot_token,
            'chat_id': chat_id,
            'configured_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        save_data(data, username=username)

        flash('✅ Telegram notifications configured successfully for your portfolio! Check your Telegram for a test message.', 'success')

    except requests.exceptions.RequestException as e:
        current_app.logger.error(f"Telegram configuration error: {str(e)}")
        flash('Connection error. Please check your internet connection and try again.', 'error')
    except Exception as e:
        current_app.logger.error(f"Telegram error: {str(e)}")
        flash('An error occurred. Please try again.', 'error')

    return redirect(url_for('dashboard.settings'))


@dashboard_bp.route('/telegram-test', methods=['POST'])
@login_required
@disable_in_demo
def telegram_test_connection():
    """Test Telegram connection"""
    username = session.get('username')
    bot_token, chat_id = get_telegram_credentials(username=username)

    if not bot_token or not chat_id:
        return jsonify({'success': False, 'error': 'Telegram not configured'})

    try:
        # Send test message
        test_url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        test_payload = {
            'chat_id': chat_id,
            'text': '🧪 <b>Connection Test Successful!</b>\n✅ Your Portfolio Bot is working perfectly!',
            'parse_mode': 'HTML'
        }
        test_response = requests.post(test_url, json=test_payload, timeout=5)

        if test_response.status_code == 200:
            return jsonify({
                'success': True,
                'message': 'Test message sent successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': f'Failed to send message: {test_response.status_code}'
            })
    except requests.exceptions.RequestException as e:
        current_app.logger.error(f"Telegram test error: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Connection error. Please check your internet connection.'
        })
    except Exception as e:
        current_app.logger.error(f"Telegram test error: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'An error occurred. Please try again.'
        })


@dashboard_bp.route('/smtp', methods=['POST'])
@login_required
@disable_in_demo
def smtp_settings():
    """Update SMTP settings - per-user configuration"""
    username = session.get('username')
    smtp_host = request.form.get('smtp_host', '').strip()
    smtp_port = request.form.get('smtp_port', '').strip()
    smtp_email = request.form.get('smtp_email', '').strip()
    smtp_password = request.form.get('smtp_password', '').strip()

    if not all([smtp_host, smtp_port, smtp_email, smtp_password]):
        flash('Please provide all SMTP settings', 'error')
        return redirect(url_for('dashboard.settings'))

    try:
        # Save to user data (per-user configuration)
        data = load_data(username=username)
        if 'notifications' not in data:
            data['notifications'] = {}

        data['notifications']['smtp'] = {
            'host': smtp_host,
            'port': smtp_port,
            'email': smtp_email,
            'password': smtp_password,
            'configured_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        save_data(data, username=username)

        flash('✅ SMTP settings saved successfully for your portfolio!', 'success')
    except Exception as e:
        current_app.logger.error(f"SMTP configuration error: {str(e)}")
        flash('An error occurred. Please try again.', 'error')

    return redirect(url_for('dashboard.settings'))


@dashboard_bp.route('/email-test', methods=['POST'])
@login_required
@disable_in_demo
def email_test_connection():
    """Test SMTP connection"""
    username = session.get('username')
    smtp_config = load_smtp_config(username=username)

    if not all([
        smtp_config.get('host'),
        smtp_config.get('email'),
        smtp_config.get('password')
    ]):
        return jsonify({'success': False, 'error': 'SMTP not configured'})

    try:
        user_data = load_data(username=username)
        user_email = smtp_config.get('email') or user_data.get('contact', {}).get('email')
        
        if not user_email:
            return jsonify({'success': False, 'error': 'No recipient email found'})

        # Send test email
        success = send_email(
            recipient=user_email,
            subject='🧪 SMTP Connection Test',
            body='This is a test email from your Codexx Portfolio. Your SMTP configuration is working correctly!',
            html=False,
            username=username
        )

        if success:
            return jsonify({
                'success': True,
                'message': 'Test email sent successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Failed to send test email'
            })
    except Exception as e:
        current_app.logger.error(f"SMTP test error: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'An error occurred: {str(e)}'
        })


# Clients Routes
@dashboard_bp.route('/clients')
@login_required
@disable_in_demo
def clients():
    """List all clients"""
    username = session.get('username')
    data = load_data(username=username)
    if 'clients' not in data:
        data['clients'] = []
        save_data(data, username=username)

    clients_list = sorted(data.get('clients', []),
                         key=lambda x: x.get('created_at', ''),
                         reverse=True)

    stats = get_clients_stats(username)
    return render_template('dashboard/clients.html',
                           clients=clients_list,
                           stats=stats)


@dashboard_bp.route('/clients/add', methods=['GET', 'POST'])
@login_required
@disable_in_demo
def add_client():
    """Add new client"""
    username = session.get('username')
    prefill = None
    
    prefill_msg_id = request.args.get('prefill_msg_id')
    if prefill_msg_id:
        data = load_data(username=username)
        message = next((m for m in data.get('messages', [])
                        if str(m.get('id')) == str(prefill_msg_id)), None)
        if message:
            prefill = message

    if request.method == 'POST':
        data = load_data(username=username)

        if 'clients' not in data:
            data['clients'] = []

        client_ids = [c.get('id', 0) for c in data.get('clients', [])]
        new_id = max(client_ids) + 1 if client_ids else 1

        new_client = {
            'id': new_id,
            'name': request.form.get('name', '').strip(),
            'email': request.form.get('email', '').strip(),
            'phone': request.form.get('phone', '').strip(),
            'company': request.form.get('company', '').strip(),
            'project_title': request.form.get('project_title', '').strip(),
            'project_description': request.form.get('project_description', '').strip(),
            'status': request.form.get('status', 'lead'),
            'price': request.form.get('price', '').strip(),
            'deadline': request.form.get('deadline', '').strip(),
            'start_date': request.form.get('start_date', '').strip() or datetime.now().strftime('%Y-%m-%d'),
            'notes': request.form.get('notes', '').strip(),
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'status_updated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }

        data['clients'].append(new_client)
        save_data(data, username=username)

        send_telegram_notification(
            f"📊 <b>New Lead Added</b>\n\n"
            f"👤 {new_client['name']}\n"
            f"📧 {new_client['email']}\n"
            f"📋 {new_client['project_title']}\n"
            f"💰 ${new_client['price'] if new_client['price'] else 'TBD'}",
            username=username)

        flash('Client added successfully', 'success')
        return redirect(url_for('dashboard.clients'))

    return render_template('dashboard/add_client.html', prefill=prefill)


@dashboard_bp.route('/clients/edit/<int:client_id>', methods=['GET', 'POST'])
@login_required
@disable_in_demo
def edit_client(client_id):
    """Edit existing client"""
    username = session.get('username')
    data = load_data(username=username)
    client = next(
        (c for c in data.get('clients', []) if c.get('id') == client_id), None)

    if not client:
        flash('Client not found', 'error')
        return redirect(url_for('dashboard.clients'))

    if request.method == 'POST':
        old_status = client.get('status', 'lead')
        new_status = request.form.get('status', 'lead')

        client['name'] = request.form.get('name', '').strip()
        client['email'] = request.form.get('email', '').strip()
        client['phone'] = request.form.get('phone', '').strip()
        client['company'] = request.form.get('company', '').strip()
        client['project_title'] = request.form.get('project_title', '').strip()
        client['project_description'] = request.form.get('project_description', '').strip()
        client['status'] = new_status
        client['price'] = request.form.get('price', '').strip()
        client['deadline'] = request.form.get('deadline', '').strip()
        client['start_date'] = request.form.get('start_date', '').strip()
        client['notes'] = request.form.get('notes', '').strip()

        if old_status != new_status:
            client['status_updated_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            status_emoji = {
                'lead': '🎯',
                'negotiation': '💬',
                'in-progress': '⚙️',
                'delivered': '✅'
            }
            send_telegram_notification(
                f"{status_emoji.get(new_status, '📊')} <b>Client Status Updated</b>\n\n"
                f"👤 {client['name']}\n"
                f"📋 {client['project_title']}\n"
                f"📍 {old_status.title()} → {new_status.replace('-', ' ').title()}\n"
                f"💰 ${client['price'] if client['price'] else 'TBD'}",
                username=username)

        save_data(data, username=username)
        flash('Client updated successfully', 'success')
        return redirect(url_for('dashboard.clients'))

    return render_template('dashboard/edit_client.html', client=client)


@dashboard_bp.route('/clients/view/<int:client_id>')
@login_required
def view_client(client_id):
    """View client details"""
    username = session.get('username')
    data = load_data(username=username)
    client = next(
        (c for c in data.get('clients', []) if c.get('id') == client_id), None)

    if not client:
        flash('Client not found', 'error')
        return redirect(url_for('dashboard.clients'))

    return render_template('dashboard/view_client.html', client=client)


@dashboard_bp.route('/clients/delete/<int:client_id>')
@login_required
@disable_in_demo
def delete_client(client_id):
    """Delete client"""
    username = session.get('username')
    data = load_data(username=username)
    data['clients'] = [
        c for c in data.get('clients', []) if c.get('id') != client_id
    ]
    save_data(data, username=username)
    flash('Client deleted successfully', 'success')
    return redirect(url_for('dashboard.clients'))


# Messages Routes
@dashboard_bp.route('/messages')
@login_required
@disable_in_demo
def messages():
    """List all messages"""
    username = session.get('username')
    category = request.args.get('category', 'all')
    
    data = load_data(username=username)
    all_messages = data.get('messages', [])
    
    if category != 'all':
        all_messages = [m for m in all_messages if m.get('category') == category]
    
    all_messages.sort(key=lambda x: x.get('date', ''), reverse=True)
    
    return render_template('dashboard/messages.html', messages=all_messages, current_category=category)


@dashboard_bp.route('/messages/internal')
@login_required
@disable_in_demo
def internal_messages():
    """List all internal messages"""
    username = session.get('username')
    data = load_data(username=username)
    all_messages = [m for m in data.get('messages', []) if m.get('category') == 'internal']
    all_messages.sort(key=lambda x: x.get('date', ''), reverse=True)
    return render_template('dashboard/internal_messages.html', messages=all_messages)


@dashboard_bp.route('/messages/internal/compose')
@dashboard_bp.route('/messages/internal/compose/<receiver_id>')
@login_required
@disable_in_demo
def internal_compose(receiver_id=None):
    """View for composing a new internal message"""
    receiver = None
    if receiver_id and receiver_id != 'admin':
        try:
            receiver = User.query.get(receiver_id)
        except:
            pass
    return render_template('dashboard/internal_compose.html', receiver=receiver)


@dashboard_bp.route('/messages/internal/send', methods=['POST'])
@login_required
@disable_in_demo
def internal_send():
    """Process sending a new internal message"""
    username = session.get('username')
    receiver_id = request.form.get('receiver_id')
    message_content = request.form.get('message')
    
    if not message_content:
        flash('Message content cannot be empty.', 'danger')
        return redirect(url_for('dashboard.internal_compose', receiver_id=receiver_id))
    
    try:
        data = load_data(username=username)
        if 'messages' not in data:
            data['messages'] = []
        
        message_ids = [m.get('id', 0) for m in data.get('messages', [])]
        new_id = max(message_ids) + 1 if message_ids else 1
        
        new_message = {
            'id': new_id,
            'name': username,
            'email': session.get('email', ''),
            'message': message_content[:5000],
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'read': False,
            'category': 'internal',
            'receiver_id': receiver_id
        }
        
        data['messages'].append(new_message)
        save_data(data, username=username)
        
        flash('Message sent successfully.', 'success')
        return redirect(url_for('dashboard.internal_messages'))
    except Exception as e:
        current_app.logger.error(f"Error sending internal message: {str(e)}")
        flash('System error.', 'danger')
        return redirect(url_for('dashboard.internal_messages'))


@dashboard_bp.route('/messages/internal/view/<message_id>')
@login_required
@disable_in_demo
def internal_view(message_id):
    """View an internal thread"""
    username = session.get('username')
    data = load_data(username=username)
    message = next((m for m in data.get('messages', [])
                    if str(m.get('id')) == str(message_id)), None)
    
    if not message:
        flash('Message not found.', 'danger')
        return redirect(url_for('dashboard.internal_messages'))
    
    replies = [m for m in data.get('messages', []) 
               if str(m.get('parent_id')) == str(message_id)]
    
    return render_template('dashboard/internal_view.html', message=message, replies=replies)


@dashboard_bp.route('/messages/reply/<message_id>', methods=['POST'])
@login_required
@disable_in_demo
def reply_message(message_id):
    """Reply to a message"""
    username = session.get('username')
    reply_content = request.form.get('reply', '').strip()
    
    if not reply_content:
        flash('Reply content cannot be empty.', 'danger')
        return redirect(url_for('dashboard.view_message', message_id=message_id))
    
    data = load_data(username=username)
    parent_message = next((m for m in data.get('messages', [])
                           if str(m.get('id')) == str(message_id)), None)
    
    if not parent_message:
        flash('Original message not found.', 'danger')
        return redirect(url_for('dashboard.messages'))
    
    message_ids = [m.get('id', 0) for m in data.get('messages', [])]
    new_id = max(message_ids) + 1 if message_ids else 1
    
    reply = {
        'id': new_id,
        'parent_id': message_id,
        'name': username,
        'email': session.get('email', ''),
        'message': reply_content[:5000],
        'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'read': False,
        'category': parent_message.get('category', 'portfolio')
    }
    
    data['messages'].append(reply)
    save_data(data, username=username)
    
    flash('Reply sent successfully.', 'success')
    return redirect(url_for('dashboard.view_message', message_id=message_id))


@dashboard_bp.route('/messages/view/<message_id>')
@login_required
@disable_in_demo
def view_message(message_id):
    """View specific message"""
    username = session.get('username')
    data = load_data(username=username)
    message = next((m for m in data.get('messages', [])
                    if str(m.get('id')) == str(message_id)), None)

    if not message:
        flash('Message not found', 'error')
        return redirect(url_for('dashboard.messages'))

    if not message.get('read', False):
        message['read'] = True
        save_data(data, username=username)

    replies = [m for m in data.get('messages', []) if str(m.get('parent_id')) == str(message_id)]
    return render_template('dashboard/view_message.html', message=message, replies=replies)


@dashboard_bp.route('/messages/delete/<message_id>')
@login_required
@disable_in_demo
def delete_message(message_id):
    """Delete message"""
    username = session.get('username')
    data = load_data(username=username)
    data['messages'] = [
        m for m in data.get('messages', [])
        if str(m.get('id')) != str(message_id)
    ]
    save_data(data, username=username)
    flash('Message deleted successfully', 'success')
    return redirect(url_for('dashboard.messages'))


# Admin Routes (Users Management)
@dashboard_bp.route('/users')
@login_required
@admin_required
@disable_in_demo
def users():
    """Manage users and permissions (Admin only)"""
    data = load_data()
    users_list = data.get('users', [])
    return render_template('dashboard/users.html', users=users_list)


@dashboard_bp.route('/user/<int:user_id>')
@login_required
@admin_required
@disable_in_demo
def view_user(user_id):
    """View detailed information about a specific user"""
    data = load_data()
    users_list = data.get('users', [])
    target_user = next((u for u in users_list if u.get('id') == user_id), None)

    if not target_user:
        flash('User not found.', 'error')
        return redirect(url_for('dashboard.users'))

    username = target_user['username']
    user_portfolio_data = load_data(username=username)

    stats = {
        'projects_count': len(user_portfolio_data.get('projects', [])),
        'skills_count': len(user_portfolio_data.get('skills', [])),
        'clients_count': len(user_portfolio_data.get('clients', [])),
        'messages_count': len(user_portfolio_data.get('messages', [])),
        'visitors_total': user_portfolio_data.get('visitors', {}).get('total', 0)
    }

    return render_template('dashboard/view_user.html',
                           target_user=target_user,
                           stats=stats,
                           is_verified=target_user.get('is_verified', False))


@dashboard_bp.route('/users/add', methods=['POST'])
@login_required
@admin_required
@disable_in_demo
def add_user():
    """Create a new user account from the Admin Panel"""
    username = request.form.get('username')
    password = request.form.get('password')
    email = request.form.get('email')
    role = request.form.get('role', 'user')
    is_demo = request.form.get('is_demo') == 'on'

    if not username or not password or not email:
        flash('All fields are required', 'error')
        return redirect(url_for('dashboard.users'))

    # Check for existing user in data.json
    data = load_data()
    if 'users' not in data:
        data['users'] = []

    if any(u['username'] == username for u in data['users']):
        flash('Username already exists', 'error')
        return redirect(url_for('dashboard.users'))

    # Hash password and create user object for data.json
    user_ids = [u.get('id', 0) for u in data['users']]
    new_id = max(user_ids) + 1 if user_ids else 1
    
    new_user = {
        'id': new_id,
        'username': username,
        'password_hash': generate_password_hash(password),
        'email': email,
        'role': role,
        'is_demo': is_demo,
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    data['users'].append(new_user)

    # Initialize portfolio for the new user
    if 'portfolios' not in data:
        data['portfolios'] = {}
    data['portfolios'][username] = {
        'username': username,
        'name': '',
        'title': '',
        'description': '',
        'about': '',
        'photo': '',
        'skills': [],
        'projects': [],
        'messages': [],
        'clients': [],
        'contact': {
            'email': '',
            'phone': '',
            'location': ''
        },
        'social': {
            'linkedin': '',
            'github': '',
            'twitter': ''
        },
        'settings': {
            'theme': 'luxury-gold'
        },
        'visitors': {
            'total': 0,
            'today': [],
            'unique_ips': []
        }
    }

    save_data(data)

    # Sync with PostgreSQL
    try:
        from models import Workspace
        ws = Workspace.query.first()
        if not ws:
            ws = Workspace(name='Default', slug='default')
            db.session.add(ws)
            db.session.commit()

        # Check if user already exists in DB
        existing_db_user = User.query.filter_by(username=username).first()
        if existing_db_user:
            existing_db_user.password_hash = new_user['password_hash']
            existing_db_user.email = email
            existing_db_user.role = role
        else:
            db_user = User(username=username,
                           password_hash=new_user['password_hash'],
                           email=email,
                           role=role,
                           workspace_id=ws.id)
            db.session.add(db_user)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Error syncing user to DB: {str(e)}")
        flash(f'Error syncing with database: {str(e)}', 'warning')

    flash(f'User {username} created successfully', 'success')
    return redirect(url_for('dashboard.users'))


@dashboard_bp.route('/user/<int:user_id>/toggle-demo', methods=['POST'])
@login_required
@admin_required
@disable_in_demo
def toggle_user_demo(user_id):
    """Toggle demo mode for a specific user"""
    from utils.notifications import send_user_notification
    
    data = load_data()
    users_list = data.get('users', [])

    for user in users_list:
        if user.get('id') == user_id:
            user['is_demo'] = not user.get('is_demo', True)
            flash(f'User {user["username"]} access updated.', 'success')
            
            # Send notification to user about access level change
            access_type = "Full Access" if not user['is_demo'] else "Demo Mode"
            advice = "You now have full platform capabilities. Explore the advanced features in your dashboard." if not user['is_demo'] else "Your account is currently in demo mode. Complete your profile to request full access."
            send_user_notification(
                user['username'],
                "Access Level Changed",
                f"Your account access level has been updated to: <b>{access_type}</b>.\n\n<i>Advice: {advice}</i>"
            )
            break

    save_data(data)
    return redirect(url_for('dashboard.view_user', user_id=user_id))


@dashboard_bp.route('/user/<int:user_id>/delete', methods=['POST'])
@login_required
@admin_required
@disable_in_demo
def delete_user(user_id):
    """Delete a user and their portfolio data"""
    data = load_data()
    users_list = data.get('users', [])

    target_user = next((u for u in users_list if u.get('id') == user_id), None)
    if not target_user:
        flash('User not found.', 'error')
        return redirect(url_for('dashboard.users'))

    if target_user['username'] == 'admin':
        flash('Cannot delete admin user.', 'error')
        return redirect(url_for('dashboard.users'))

    # Remove from users list
    data['users'] = [u for u in users_list if u.get('id') != user_id]

    # Remove their portfolio data
    if 'portfolios' in data and target_user['username'] in data['portfolios']:
        del data['portfolios'][target_user['username']]

    save_data(data)
    flash(f'User {target_user["username"]} has been deleted.', 'success')
    return redirect(url_for('dashboard.users'))


@dashboard_bp.route('/users/toggle-verification/<user_id>', methods=['POST'])
@login_required
@admin_required
@disable_in_demo
def toggle_user_verification(user_id):
    """Toggle user's verified status with criteria check"""
    from utils.notifications import send_user_notification
    
    try:
        data = load_data()
        users_list = data.get('users', [])
        target_user = None
        for u in users_list:
            if str(u.get('id')) == str(user_id):
                target_user = u
                break
        
        if not target_user:
            flash('User not found.', 'error')
            return redirect(url_for('dashboard.users'))

        # Check criteria only when enabling
        if not target_user.get('is_verified', False):
            # Conditions: Full Access (is_demo is False) AND at least 3 projects
            user_portfolio_data = load_data(username=target_user['username'])
            projects_count = len(user_portfolio_data.get('projects', []))
            is_full_access = not target_user.get('is_demo', True)

            if not is_full_access or projects_count < 3:
                flash(f'Criteria not met: Full Access and 3 projects required. (Current: {"Full Access" if is_full_access else "Demo"}, {projects_count} projects)', 'warning')
                return redirect(url_for('dashboard.view_user', user_id=user_id))
            
            target_user['is_verified'] = True
            flash('Verification Badge enabled successfully! Portfolio now visible in the main gallery.', 'success')
            
            # Send notification to user
            send_user_notification(
                target_user['username'],
                "Portfolio Verified",
                "Congratulations! Your professional portfolio has been officially verified by the Academy. Your proof-of-work is now showcased in our elite gallery.\n\n<i>Advice: Keep your portfolio updated with your latest high-impact projects to maintain your elite standing.</i>"
            )
        else:
            target_user['is_verified'] = False
            flash('Verification Badge disabled.', 'info')
            
            # Send notification to user
            send_user_notification(
                target_user['username'],
                "Verification Status Updated",
                "Your verification status has been updated. Please review your dashboard for required standards.\n\n<i>Advice: Ensure you have at least 3 high-quality projects and complete profile information to regain verification.</i>"
            )

        save_data(data)
        
        # Sync with Database
        try:
            user_obj = User.query.get(str(user_id))
            if user_obj:
                user_obj.is_verified = target_user['is_verified']
                db.session.commit()
        except Exception as e:
            current_app.logger.error(f"Error syncing verification to DB: {str(e)}")
            
        return redirect(url_for('dashboard.view_user', user_id=user_id))
    except Exception as e:
        current_app.logger.error(f"Error toggling verification: {str(e)}")
        flash('An error occurred while updating verification status.', 'error')
        return redirect(url_for('dashboard.users'))


# Access Instructions and Password Change
@dashboard_bp.route('/access-instructions')
@login_required
def access_instructions():
    """Show terms of use and how to get Full Access/Verified Badge"""
    return render_template('dashboard/access_instructions.html')


@dashboard_bp.route('/change-password', methods=['GET', 'POST'])
@login_required
@disable_in_demo
def change_password():
    """Change user password"""
    if request.method == 'POST':
        current_password = request.form.get('current_password', '').strip()
        new_password = request.form.get('new_password', '').strip()
        confirm_password = request.form.get('confirm_password', '').strip()
        username = session.get('username')

        if not current_password:
            flash('Current password is required', 'error')
        elif not new_password:
            flash('New password is required', 'error')
        elif len(new_password) < 8:
            flash('New password must be at least 8 characters long', 'error')
        elif new_password != confirm_password:
            flash('New password and confirmation do not match', 'error')
        else:
            data = load_data()
            user_found = False
            ADMIN_CREDENTIALS = get_admin_credentials()

            if 'users' in data:
                for user in data['users']:
                    if user.get('username') == username:
                        user_found = True
                        if username == ADMIN_CREDENTIALS.get('username'):
                            if not check_password_hash(ADMIN_CREDENTIALS['password_hash'], current_password):
                                flash('Current password is incorrect', 'error')
                                return render_template('dashboard/change_password.html')
                        else:
                            if not check_password_hash(user.get('password_hash', ''), current_password):
                                flash('Current password is incorrect', 'error')
                                return render_template('dashboard/change_password.html')

                        user['password_hash'] = generate_password_hash(new_password)
                        save_data(data)

                        flash('Password changed successfully. Please login again.', 'success')
                        session.clear()
                        return redirect(url_for('auth.login'))

            if not user_found:
                flash('User not found', 'error')

    return render_template('dashboard/change_password.html')


@dashboard_bp.route('/backups')
@login_required
def view_backups():
    """View all available backups - redirect to settings"""
    return redirect(url_for('dashboard.settings') + '#backups')


@dashboard_bp.route('/backup/create', methods=['POST'])
@login_required
def create_manual_backup():
    """Create a manual backup"""
    try:
        backup_info = create_backup(manual=True)
        if backup_info:
            flash(f'✓ Backup created successfully: {backup_info["filename"]}', 'success')
            username = session.get('username')
            send_event_notification_async(
                'backup_created',
                f'Manual backup: {backup_info["filename"]} ({backup_info["size_kb"]} KB)',
                username=username)
        else:
            flash('Error creating backup', 'error')
    except Exception as e:
        current_app.logger.error(f"Error creating manual backup: {str(e)}")
        flash('Error creating backup', 'error')
    return redirect(url_for('dashboard.settings') + '#backups')


@dashboard_bp.route('/backup/restore/<filename>', methods=['POST'])
@login_required
@disable_in_demo
def restore_backup(filename):
    """Restore a backup"""
    try:
        filename = secure_filename(filename)
        backup_path = os.path.join('backups', filename)

        if not os.path.exists(backup_path):
            flash('Backup file not found', 'error')
            return redirect(url_for('dashboard.settings') + '#backups')

        if os.path.exists('data.json'):
            recovery_backup = f'backups/recovery_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
            shutil.copy('data.json', recovery_backup)

        shutil.copy(backup_path, 'data.json')
        flash(f'✓ Portfolio restored from backup: {filename}', 'success')
        username = session.get('username')
        send_event_notification_async('backup_restored', f'Restored from: {filename}', username=username)
        return redirect(url_for('dashboard.settings') + '#backups')
    except Exception as e:
        current_app.logger.error(f"Error restoring backup: {str(e)}")
        flash('Error restoring backup', 'error')
        return redirect(url_for('dashboard.settings') + '#backups')


@dashboard_bp.route('/backup/download/<filename>')
@login_required
def download_backup(filename):
    """Download a backup file"""
    try:
        filename = secure_filename(filename)
        backup_path = os.path.join('backups', filename)

        if not os.path.exists(backup_path):
            flash('Backup file not found', 'error')
            return redirect(url_for('dashboard.settings') + '#backups')

        return send_file(backup_path, as_attachment=True, download_name=filename)
    except Exception as e:
        current_app.logger.error(f"Error downloading backup: {str(e)}")
        flash('Error downloading backup', 'error')
        return redirect(url_for('dashboard.settings') + '#backups')


@dashboard_bp.route('/backup/delete/<filename>', methods=['POST'])
@login_required
@disable_in_demo
def delete_backup(filename):
    """Delete a backup file"""
    try:
        filename = secure_filename(filename)
        backup_path = os.path.join('backups', filename)

        if not os.path.exists(backup_path):
            flash('Backup file not found', 'error')
            return redirect(url_for('dashboard.settings') + '#backups')

        os.remove(backup_path)

        backups = get_backups_list()
        updated_backups = [b for b in backups if b['filename'] != filename]
        with open('backups/backups.json', 'w', encoding='utf-8') as f:
            json.dump(updated_backups, f, ensure_ascii=False, indent=2)

        flash(f'✓ Backup deleted: {filename}', 'success')
    except Exception as e:
        current_app.logger.error(f"Error deleting backup: {str(e)}")
        flash('Error deleting backup', 'error')

    return redirect(url_for('dashboard.settings') + '#backups')


@dashboard_bp.route('/api/backups')
@login_required
def api_backups():
    """API endpoint to get backups list"""
    try:
        backups = get_backups_list()
        return jsonify(backups)
    except Exception as e:
        current_app.logger.error(f"Error fetching backups: {str(e)}")
        return jsonify([]), 500


@dashboard_bp.route('/chat', methods=['GET', 'POST'])
@dashboard_bp.route('/chat/<user_id>', methods=['GET', 'POST'])
@login_required
@disable_in_demo
def chat(user_id=None):
    """Internal chat system between users and admin"""
    current_user_id = str(session.get('user_id'))
    username = session.get('username')
    is_admin = session.get('is_admin')

    # For admin, if no user_id is provided, show the user list
    if is_admin and not user_id:
        # Fetch all users except admin to start conversations
        users = User.query.filter(User.username != 'admin').all()
        return render_template('dashboard/chat_list.html', users=users)

    # If a user is accessing, their user_id is always their own, unless they're admin
    target_user_id = user_id if is_admin else current_user_id

    # Internal chat routes are deprecated. Redirecting to consolidated messages.
    return redirect(url_for('dashboard.messages'))


@dashboard_bp.route('/notifications/latest')
def get_latest_notifications():
    """Fetch latest unread notifications for polling including all categories"""
    try:
        user_id = session.get('user_id')
        is_admin = session.get('is_admin', False)
        
        if is_admin:
            unread_messages = Message.query.filter(
                Message.is_read == False,
                Message.category.in_(['platform', 'internal']),
                Message.receiver_id == 'admin'
            ).order_by(Message.created_at.desc()).limit(5).all()
        elif user_id:
            unread_messages = Message.query.filter(
                Message.receiver_id == str(user_id),
                Message.is_read == False
            ).order_by(Message.created_at.desc()).limit(5).all()
        else:
            return jsonify([])
        
        notifications = []
        for msg in unread_messages:
            # For internal messages, the "thread ID" to link to is the parent_id (if it's a reply) or its own ID (if it's a parent)
            thread_id = msg.parent_id if msg.parent_id else msg.id
            
            notifications.append({
                'id': msg.id,
                'thread_id': thread_id,
                'name': msg.name or (msg.sender_name if hasattr(msg, 'sender_name') else 'Unknown'),
                'message': (msg.message[:50] + '...' if len(msg.message) > 50 else msg.message) if hasattr(msg, 'message') else (msg.content[:50] + '...' if len(msg.content) > 50 else msg.content),
                'category': msg.category,
                'time': msg.created_at.strftime('%H:%M') if hasattr(msg.created_at, 'strftime') else str(msg.created_at)
            })
        
        return jsonify(notifications)
    except Exception as e:
        current_app.logger.error(f"Error fetching notifications: {str(e)}")
        return jsonify([]), 500
