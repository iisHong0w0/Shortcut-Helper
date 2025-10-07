# -*- coding: utf-8 -*-
"""
多語言支援模組
"""

TRANSLATIONS = {
    'zh': {
        # 主介面
        'title': '快捷鍵輔助器',
        'search_placeholder': '搜尋快捷鍵或功能...',
        'settings': '設定',
        'close': '關閉',
        
        # 按鍵詳情頁面
        'key_shortcuts': '{key_name} 按鍵的快捷鍵',
        'back': '返回',
        'execute': '執行',
        'no_shortcuts': '此按鍵沒有相關快捷鍵',
        
        # 搜尋結果
        'search_results': '搜尋結果',
        'no_results': '找不到符合的快捷鍵',
        
        # 設定頁面
        'settings_title': '設定',
        'language': '語言',
        'trigger_mode': '觸發模式',
        'hold_mode': '按住模式',
        'toggle_mode': '切換模式',
        'transparency': '透明度',
        'hold_time': '長按時間（毫秒）',
        'theme_mode': '主題模式',
        'save': '儲存',
        'cancel': '取消',
        
        # 通知訊息
        'executed': '已執行',
        'settings_saved': '設定已儲存',
        'invalid_input': '輸入無效',
        
        # 快捷鍵格式
        'key_combination': '{keys}',
        
        # 懸浮提示
        'hover_shortcuts': '快捷鍵：',
        'click_for_details': '點擊查看詳情',
        
        # 自定義快捷鍵
        'custom_shortcuts': '自訂快捷鍵',
        'custom_shortcuts_title': '自訂快捷鍵管理',
        'custom_shortcuts_list': '已新增的快捷鍵',
        'add_shortcut': '新增快捷鍵',
        'edit': '編輯',
        'delete': '刪除',
        'add': '新增',
        'update': '更新',
        'key': '按鍵',
        'combination': '組合鍵',
        'description': '描述',
        'exec_type': '類型',
    },
    'en': {
        # Main interface
        'title': 'Keyboard Shortcuts Helper',
        'search_placeholder': 'Search shortcuts or functions...',
        'settings': 'Settings',
        'close': 'Close',
        
        # Key details page
        'key_shortcuts': 'Shortcuts for {key_name} Key',
        'back': 'Back',
        'execute': 'Execute',
        'no_shortcuts': 'No shortcuts for this key',
        
        # Search results
        'search_results': 'Search Results',
        'no_results': 'No matching shortcuts found',
        
        # Settings page
        'settings_title': 'Settings',
        'language': 'Language',
        'trigger_mode': 'Trigger Mode',
        'hold_mode': 'Hold Mode',
        'toggle_mode': 'Toggle Mode',
        'transparency': 'Transparency',
        'hold_time': 'Hold Time (ms)',
        'theme_mode': 'Theme Mode',
        'save': 'Save',
        'cancel': 'Cancel',
        
        # Notification messages
        'executed': 'Executed',
        'settings_saved': 'Settings saved',
        'invalid_input': 'Invalid input',
        
        # Shortcut format
        'key_combination': '{keys}',
        
        # Hover tooltip
        'hover_shortcuts': 'Shortcuts: ',
        'click_for_details': 'Click for details',
        
        # Custom shortcuts
        'custom_shortcuts': 'Custom Shortcuts',
        'custom_shortcuts_title': 'Custom Shortcuts Management',
        'custom_shortcuts_list': 'Added Shortcuts',
        'add_shortcut': 'Add Shortcut',
        'edit': 'Edit',
        'delete': 'Delete',
        'add': 'Add',
        'update': 'Update',
        'key': 'Key',
        'combination': 'Combination',
        'description': 'Description',
        'exec_type': 'Type',
    }
}

def get_text(key, lang='zh', **kwargs):
    """取得翻譯文字"""
    text = TRANSLATIONS.get(lang, TRANSLATIONS['zh']).get(key, key)
    if kwargs:
        text = text.format(**kwargs)
    return text

def get_language_name(lang_code):
    """取得語言名稱"""
    names = {
        'zh': '繁體中文',
        'en': 'English'
    }
    return names.get(lang_code, lang_code)

