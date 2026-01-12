"""
Data Management Module - Handles loading and saving portfolio data
Multi-tenant data isolation with username-based separation
"""

import json
import os
from flask import current_app
from datetime import datetime


def load_data(username=None):
    """
    Load portfolio data for a specific user or global data
    
    Args:
        username (str, optional): Username to load data for
        
    Returns:
        dict: User portfolio data or global data
    """
    try:
        data = {}
        if os.path.exists('data.json'):
            with open('data.json', 'r', encoding='utf-8') as file:
                data = json.load(file)

        # If a username is provided, isolate their portfolio data
        if username:
            portfolios = data.get('portfolios', {})
            if username in portfolios:
                return portfolios[username]
            else:
                # Return default template for user if not exists
                return {
                    'name': username,
                    'title': 'Web Developer & Designer',
                    'description': 'Welcome to my professional portfolio.',
                    'skills': [],
                    'projects': [],
                    'messages': [],
                    'clients': [],
                    'settings': {
                        'theme': 'luxury-gold'
                    },
                    'visitors': {
                        'total': 0,
                        'today': [],
                        'unique_ips': []
                    }
                }
        return data
    except Exception as e:
        current_app.logger.error(f"Error loading data: {str(e)}")
        return {}


def save_data(user_data, username=None):
    """
    Save portfolio data with multi-tenant isolation
    
    Args:
        user_data (dict): Data to save
        username (str, optional): Username for data isolation
    """
    try:
        # Always load the full database first
        all_data = {}
        if os.path.exists('data.json'):
            with open('data.json', 'r', encoding='utf-8') as file:
                all_data = json.load(file)

        if username:
            # Isolate this user's data under their username key
            if 'portfolios' not in all_data:
                all_data['portfolios'] = {}
            all_data['portfolios'][username] = user_data
        else:
            # If no username, we are saving global data (users list, etc)
            all_data.update(user_data)

        with open('data.json', 'w', encoding='utf-8') as file:
            json.dump(all_data, file, ensure_ascii=False, indent=2)
    except Exception as e:
        current_app.logger.error(f"Error saving data: {str(e)}")


def get_current_theme(session_obj):
    """
    Get current user's theme for dashboard
    
    Args:
        session_obj: Flask session object
        
    Returns:
        str: Theme name
    """
    username = session_obj.get('username')
    if not username:
        return 'luxury-gold'
    user_data = load_data(username=username)
    return user_data.get('settings', {}).get('theme', 'luxury-gold')


def get_global_meta():
    """Get default SEO meta tags"""
    return {
        'title': 'Codexx Academy | Elite Proof-of-Work Ecosystem',
        'description': 'The premier ecosystem for verified professionals. Build in silence, show in public.',
        'keywords': 'Codexx Academy, Proof of Work, Elite Professionals, Portfolio Ecosystem'
    }
