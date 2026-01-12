"""
Portfolio Routes - Public portfolio views
Handles: Portfolio display, project details, CV, contact forms
"""

import io
from datetime import datetime
from flask import render_template, session, redirect, url_for, request, flash, jsonify, send_file, current_app
from utils.data import load_data, save_data
from utils.helpers import track_visitor
from utils.decorators import disable_in_demo
from utils.security import check_rate_limit
from utils.notifications import send_telegram_notification
from . import portfolio_bp


@portfolio_bp.route('/portfolio/<username>')
def user_portfolio(username):
    """Public view of user portfolio"""
    user_data = load_data(username=username)
    all_data = load_data()
    users = all_data.get('users', [])
    
    user_entry = next((u for u in users if u['username'] == username), None)
    if not user_entry and username != 'admin':
        return render_template('404.html'), 404
    
    if user_entry:
        user_data['is_verified'] = user_entry.get('is_verified', False)
        user_data['username'] = username
    
    # Redirect admin users to home
    is_admin_user = (user_entry and user_entry.get('role') == 'admin') or username == 'admin'
    if is_admin_user:
        return redirect(url_for('pages.index'))
    
    track_visitor(username=username)
    current_theme = user_data.get('settings', {}).get('theme', 'luxury-gold')
    
    return render_template('index.html',
                           data=user_data,
                           is_public=True,
                           current_theme=current_theme)


@portfolio_bp.route('/portfolio/<username>/project/<int:project_id>')
def project_detail(username, project_id):
    """Project detail page"""
    user_data = load_data(username=username)
    if not user_data:
        return render_template('404.html'), 404

    project = next(
        (p for p in user_data.get('projects', []) if p.get('id') == project_id),
        None)

    if not project:
        return render_template('404.html'), 404

    return render_template('project_detail.html',
                           project=project,
                           data=user_data)


@portfolio_bp.route('/cv-preview')
@disable_in_demo
def cv_preview():
    """CV preview page"""
    username = session.get('username', 'admin')
    data = load_data(username=username)
    return render_template('cv_preview.html', data=data)


@portfolio_bp.route('/download-cv')
@disable_in_demo
def download_cv():
    """Download CV as PDF"""
    try:
        import weasyprint
        username = session.get('username', 'admin')
        data = load_data(username=username)
        html_content = render_template('cv_preview.html',
                                       data=data,
                                       pdf_mode=True)

        pdf_buffer = io.BytesIO()
        html = weasyprint.HTML(string=html_content, base_url=request.url_root)
        html.write_pdf(pdf_buffer)
        pdf_buffer.seek(0)

        filename = data.get("name", "CV").replace(' ', '_')
        return send_file(pdf_buffer,
                         mimetype='application/pdf',
                         as_attachment=True,
                         download_name=f'{filename}_CV.pdf')

    except ImportError:
        flash('PDF generation library not available. Please install weasyprint.', 'error')
        return redirect(url_for('portfolio.cv_preview'))
    except Exception as e:
        current_app.logger.error(f"PDF Generation Error: {str(e)}")
        flash(f'Error generating PDF: {str(e)}', 'error')
        return redirect(url_for('portfolio.cv_preview'))


@portfolio_bp.route('/contact', methods=['POST'])
def contact():
    """Portfolio contact form processing"""
    try:
        if request.form.get('website'):
            return jsonify({'success': True})

        if not check_rate_limit('portfolio_contact'):
            flash('Too many requests.', 'danger')
            return redirect(request.referrer or url_for('pages.index'))

        name = request.form.get('name')
        email = request.form.get('email')
        message_content = request.form.get('message')
        portfolio_owner = request.form.get('portfolio_owner')
        
        if not all([name, email, message_content, portfolio_owner]):
            flash('Required fields missing.', 'danger')
            return redirect(request.referrer or url_for('pages.index'))

        data = load_data(username=portfolio_owner)
        if 'messages' not in data:
            data['messages'] = []

        message_ids = [m.get('id', 0) for m in data.get('messages', [])]
        new_id = max(message_ids) + 1 if message_ids else 1

        new_message = {
            'id': new_id,
            'name': name,
            'email': email,
            'message': message_content,
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'read': False,
            'category': 'portfolio'
        }

        data['messages'].append(new_message)
        save_data(data, username=portfolio_owner)

        send_telegram_notification(
            f"📧 <b>New Portfolio Message</b>\n\n"
            f"👤 {name}\n"
            f"📧 {email}\n"
            f"💬 {message_content[:200]}",
            username=portfolio_owner)

        flash('Message sent successfully!', 'success')
        return redirect(request.referrer or url_for('pages.index'))

    except Exception as e:
        current_app.logger.error(f"Contact form error: {str(e)}")
        flash('Error sending message. Please try again.', 'danger')
        return redirect(request.referrer or url_for('pages.index'))
