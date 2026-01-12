"""
Decorators Module - Authentication and authorization decorators
"""

from functools import wraps
from flask import session, redirect, url_for, flash


def login_required(f):
    """Decorator to require admin login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_logged_in' not in session:
            flash('Please login to access this page.', 'error')
            return redirect(url_for('dashboard_login'))
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    """Decorator to require admin role"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('is_admin'):
            flash('Admin access required.', 'error')
            return redirect(url_for('dashboard.index'))
        return f(*args, **kwargs)
    return decorated_function


def disable_in_demo(f):
    """Decorator to disable actions in demo mode with specific endpoint rules"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        from app import load_data
        
        # Refresh session data from data.json if user is logged in
        if 'admin_logged_in' in session and session.get('user_id'):
            try:
                data = load_data()
                users = data.get('users', [])
                for user in users:
                    if user.get('id') == session.get('user_id'):
                        # Update session with latest status from database
                        session['is_demo_mode'] = user.get('is_demo', True)
                        session['is_admin'] = (user.get('role') == 'admin')
                        break
            except Exception as e:
                from flask import current_app
                current_app.logger.error(f"Error refreshing session: {str(e)}")

        if session.get('is_demo_mode'):
            # FULL CONTROL endpoints
            allowed_endpoints = [
                'dashboard.index',
                'dashboard.general',
                'dashboard.about',
                'dashboard.skills',
                'dashboard.projects',
                'dashboard.add_project',
                'dashboard.edit_project',
                'dashboard.delete_project',
                'dashboard.contact',
                'dashboard.messages',
                'dashboard.view_message',
                'dashboard.delete_message',
                'dashboard.change_password',
                'dashboard.users'
            ]

            # BLOCKED/RESTRICTED endpoints
            restricted_endpoints = [
                'dashboard.social',
                'dashboard.clients',
                'dashboard.add_client',
                'dashboard.edit_client',
                'dashboard.view_client',
                'dashboard.delete_client',
                'dashboard.settings',
                'dashboard.smtp',
                'dashboard.telegram',
                'backups.list',
                'backups.create',
                'backups.download',
                'backups.delete',
                'users.toggle_demo'
            ]

            # Check if current endpoint is in restricted list
            from flask import request
            endpoint = request.endpoint
            
            if endpoint in restricted_endpoints:
                flash('This action is not available in demo mode.', 'warning')
                return redirect(url_for('dashboard.index'))

        return f(*args, **kwargs)
    
    return decorated_function
