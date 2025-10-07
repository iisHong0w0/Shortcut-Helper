# -*- coding: utf-8 -*-
"""
主題管理模組
定義黑暗和明亮模式的顏色配置
"""

# 主題顏色配置
THEMES = {
    'dark': {
        # 背景色
        'bg_primary': '#1e1e1e',      # 主背景
        'bg_secondary': '#2d2d2d',    # 次要背景
        'bg_tertiary': '#3d3d3d',     # 第三級背景
        
        # 文字色
        'text_primary': '#ffffff',     # 主要文字
        'text_secondary': '#cccccc',   # 次要文字
        'text_muted': '#999999',       # 靜音文字
        
        # 強調色
        'accent': '#2196F3',           # 強調色（藍色）
        'accent_hover': '#1976D2',     # 強調色懸停
        
        # 功能色
        'success': '#4CAF50',          # 成功色（綠色）
        'success_hover': '#45a049',    # 成功色懸停
        'warning': '#FF9800',          # 警告色（橙色）
        'error': '#F44336',            # 錯誤色（紅色）
        
        # 邊框色
        'border': '#404040',           # 邊框色
        'border_light': '#555555',     # 淺邊框色
        
        # 輸入框
        'input_bg': '#2d2d2d',         # 輸入框背景
        'input_fg': '#ffffff',         # 輸入框文字
        'input_border': '#404040',     # 輸入框邊框
        
        # 按鈕
        'btn_primary': '#2196F3',      # 主要按鈕
        'btn_primary_hover': '#1976D2', # 主要按鈕懸停
        'btn_secondary': '#555555',    # 次要按鈕
        'btn_secondary_hover': '#666666', # 次要按鈕懸停
    },
    
    'light': {
        # 背景色
        'bg_primary': '#ffffff',       # 主背景
        'bg_secondary': '#f5f5f5',     # 次要背景
        'bg_tertiary': '#e0e0e0',      # 第三級背景
        
        # 文字色
        'text_primary': '#212121',     # 主要文字
        'text_secondary': '#424242',   # 次要文字
        'text_muted': '#757575',       # 靜音文字
        
        # 強調色
        'accent': '#1976D2',           # 強調色（深藍色）
        'accent_hover': '#1565C0',     # 強調色懸停
        
        # 功能色
        'success': '#388E3C',          # 成功色（深綠色）
        'success_hover': '#2E7D32',    # 成功色懸停
        'warning': '#F57C00',          # 警告色（深橙色）
        'error': '#D32F2F',            # 錯誤色（深紅色）
        
        # 邊框色
        'border': '#e0e0e0',           # 邊框色
        'border_light': '#bdbdbd',     # 淺邊框色
        
        # 輸入框
        'input_bg': '#ffffff',         # 輸入框背景
        'input_fg': '#212121',         # 輸入框文字
        'input_border': '#e0e0e0',     # 輸入框邊框
        
        # 按鈕
        'btn_primary': '#1976D2',      # 主要按鈕
        'btn_primary_hover': '#1565C0', # 主要按鈕懸停
        'btn_secondary': '#e0e0e0',    # 次要按鈕
        'btn_secondary_hover': '#bdbdbd', # 次要按鈕懸停
    }
}

def get_theme_colors(theme_mode='dark'):
    """取得指定主題的顏色配置"""
    return THEMES.get(theme_mode, THEMES['dark'])

def get_color(color_name, theme_mode='dark'):
    """取得指定主題的特定顏色"""
    colors = get_theme_colors(theme_mode)
    return colors.get(color_name, colors['text_primary'])

def get_theme_name(theme_mode):
    """取得主題名稱"""
    names = {
        'dark': '黑暗模式',
        'light': '明亮模式'
    }
    return names.get(theme_mode, theme_mode)

def get_theme_name_en(theme_mode):
    """取得主題名稱（英文）"""
    names = {
        'dark': 'Dark Mode',
        'light': 'Light Mode'
    }
    return names.get(theme_mode, theme_mode)
