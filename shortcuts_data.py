# -*- coding: utf-8 -*-
"""
快捷鍵數據庫
定義所有常用的 Windows 快捷鍵
"""

from custom_shortcuts import merge_shortcuts_with_custom

BUILTIN_SHORTCUTS_DATA = {
    # 基本編輯快捷鍵
    'C': [
        {'keys': ['Ctrl', 'C'], 'action_zh': '複製', 'action_en': 'Copy'},
    ],
    'X': [
        {'keys': ['Ctrl', 'X'], 'action_zh': '剪下', 'action_en': 'Cut'},
    ],
    'V': [
        {'keys': ['Ctrl', 'V'], 'action_zh': '貼上', 'action_en': 'Paste'},
        {'keys': ['Win', 'V'], 'action_zh': '顯示剪貼簿歷史紀錄', 'action_en': 'Show Clipboard History'},
    ],
    'A': [
        {'keys': ['Ctrl', 'A'], 'action_zh': '全選', 'action_en': 'Select All'},
    ],
    'Z': [
        {'keys': ['Ctrl', 'Z'], 'action_zh': '撤銷', 'action_en': 'Undo'},
    ],
    'Y': [
        {'keys': ['Ctrl', 'Y'], 'action_zh': '重做', 'action_en': 'Redo'},
    ],
    'F': [
        {'keys': ['Ctrl', 'F'], 'action_zh': '搜尋', 'action_en': 'Search'},
    ],
    'N': [
        {'keys': ['Ctrl', 'N'], 'action_zh': '新建檔案', 'action_en': 'New File'},
        {'keys': ['Ctrl', 'Shift', 'N'], 'action_zh': '新建視窗', 'action_en': 'New Window'},
    ],
    
    # Delete 鍵
    'Delete': [
        {'keys': ['Delete'], 'action_zh': '刪除', 'action_en': 'Delete'},
        {'keys': ['Shift', 'Delete'], 'action_zh': '永久刪除', 'action_en': 'Permanent Delete'},
    ],
    
    # Windows 系統快捷鍵
    'D': [
        {'keys': ['Win', 'D'], 'action_zh': '顯示/隱藏桌面', 'action_en': 'Show/Hide Desktop'},
        {'keys': ['Win', 'Ctrl', 'D'], 'action_zh': '新增虛擬桌面', 'action_en': 'New Virtual Desktop'},
    ],
    'L': [
        {'keys': ['Win', 'L'], 'action_zh': '鎖定電腦', 'action_en': 'Lock Computer'},
    ],
    'E': [
        {'keys': ['Win', 'E'], 'action_zh': '開啟檔案總管', 'action_en': 'Open File Explorer'},
    ],
    'R': [
        {'keys': ['Win', 'R'], 'action_zh': '開啟執行視窗', 'action_en': 'Open Run Dialog'},
    ],
    'I': [
        {'keys': ['Win', 'I'], 'action_zh': '開啟設定', 'action_en': 'Open Settings'},
    ],
    'S': [
        {'keys': ['Win', 'S'], 'action_zh': '開啟搜尋', 'action_en': 'Open Search'},
        {'keys': ['Win', 'Shift', 'S'], 'action_zh': '開啟圖片剪取工具', 'action_en': 'Open Snipping Tool'},
    ],
    'W': [
        {'keys': ['Win', 'W'], 'action_zh': '開啟小工具 Widgets', 'action_en': 'Open Widgets'},
    ],
    '+': [
        {'keys': ['Win', '+'], 'action_zh': '開啟放大鏡', 'action_en': 'Open Magnifier'},
    ],
    
    # 功能鍵
    'Tab': [
        {'keys': ['Tab'], 'action_zh': '移動焦點到下一元素', 'action_en': 'Move Focus to Next Element'},
        {'keys': ['Alt', 'Tab'], 'action_zh': '切換視窗', 'action_en': 'Switch Windows'},
        {'keys': ['Win', 'Tab'], 'action_zh': '開啟任務檢視', 'action_en': 'Open Task View'},
    ],
    'Esc': [
        {'keys': ['Esc'], 'action_zh': '關閉對話框/菜單', 'action_en': 'Close Dialog/Menu'},
        {'keys': ['Ctrl', 'Shift', 'Esc'], 'action_zh': '工作管理員', 'action_en': 'Task Manager'},
    ],
    'Enter': [
        {'keys': ['Enter'], 'action_zh': '開啟檔案或資料夾', 'action_en': 'Open File or Folder'},
        {'keys': ['Alt', 'Enter'], 'action_zh': '顯示被選取項目的內容/屬性', 'action_en': 'Show Properties'},
    ],
    'Space': [
        {'keys': ['Win', 'Space'], 'action_zh': '切換輸入法/鍵盤佈局', 'action_en': 'Switch Input Method/Keyboard Layout'},
    ],
    
    # 方向鍵
    'Left': [
        {'keys': ['Left'], 'action_zh': '向左移動焦點', 'action_en': 'Move Focus Left'},
        {'keys': ['Win', 'Ctrl', 'Left'], 'action_zh': '切換到左側虛擬桌面', 'action_en': 'Switch to Left Virtual Desktop'},
    ],
    'Right': [
        {'keys': ['Right'], 'action_zh': '向右移動焦點', 'action_en': 'Move Focus Right'},
        {'keys': ['Win', 'Ctrl', 'Right'], 'action_zh': '切換到右側虛擬桌面', 'action_en': 'Switch to Right Virtual Desktop'},
    ],
    'Up': [
        {'keys': ['Up'], 'action_zh': '向上移動焦點', 'action_en': 'Move Focus Up'},
    ],
    'Down': [
        {'keys': ['Down'], 'action_zh': '向下移動焦點', 'action_en': 'Move Focus Down'},
    ],
    
    # F 功能鍵
    'F4': [
        {'keys': ['Alt', 'F4'], 'action_zh': '關閉視窗或應用程式', 'action_en': 'Close Window or Application'},
    ],
    'F5': [
        {'keys': ['F5'], 'action_zh': '重新整理', 'action_en': 'Refresh'},
    ],
    
    # 特殊符號
    '.': [
        {'keys': ['Win', '.'], 'action_zh': '開啟表情符號面板', 'action_en': 'Open Emoji Panel'},
    ],
    
    # Ctrl 鍵 (參與多個組合)
    'Ctrl': [
        {'keys': ['Ctrl', 'C'], 'action_zh': '複製', 'action_en': 'Copy'},
        {'keys': ['Ctrl', 'X'], 'action_zh': '剪下', 'action_en': 'Cut'},
        {'keys': ['Ctrl', 'V'], 'action_zh': '貼上', 'action_en': 'Paste'},
        {'keys': ['Ctrl', 'A'], 'action_zh': '全選', 'action_en': 'Select All'},
        {'keys': ['Ctrl', 'Z'], 'action_zh': '撤銷', 'action_en': 'Undo'},
        {'keys': ['Ctrl', 'Y'], 'action_zh': '重做', 'action_en': 'Redo'},
        {'keys': ['Ctrl', 'F'], 'action_zh': '搜尋', 'action_en': 'Search'},
        {'keys': ['Ctrl', 'N'], 'action_zh': '新建檔案', 'action_en': 'New File'},
        {'keys': ['Ctrl', 'Shift', 'N'], 'action_zh': '新建視窗', 'action_en': 'New Window'},
        {'keys': ['Ctrl', 'Shift', 'Esc'], 'action_zh': '工作管理員', 'action_en': 'Task Manager'},
    ],
    
    # Win 鍵 (參與多個組合)
    'Win': [
        {'keys': ['Win', 'D'], 'action_zh': '顯示/隱藏桌面', 'action_en': 'Show/Hide Desktop'},
        {'keys': ['Win', 'L'], 'action_zh': '鎖定電腦', 'action_en': 'Lock Computer'},
        {'keys': ['Win', 'E'], 'action_zh': '開啟檔案總管', 'action_en': 'Open File Explorer'},
        {'keys': ['Win', 'R'], 'action_zh': '開啟執行視窗', 'action_en': 'Open Run Dialog'},
        {'keys': ['Win', 'I'], 'action_zh': '開啟設定', 'action_en': 'Open Settings'},
        {'keys': ['Win', 'S'], 'action_zh': '開啟搜尋', 'action_en': 'Open Search'},
        {'keys': ['Win', 'W'], 'action_zh': '開啟小工具 Widgets', 'action_en': 'Open Widgets'},
        {'keys': ['Win', 'X'], 'action_zh': '開啟快捷功能選單', 'action_en': 'Open Quick Link Menu'},
        {'keys': ['Win', 'V'], 'action_zh': '顯示剪貼簿歷史紀錄', 'action_en': 'Show Clipboard History'},
        {'keys': ['Win', '.'], 'action_zh': '開啟表情符號面板', 'action_en': 'Open Emoji Panel'},
        {'keys': ['Win', '+'], 'action_zh': '開啟放大鏡', 'action_en': 'Open Magnifier'},
        {'keys': ['Win', 'Tab'], 'action_zh': '開啟任務檢視', 'action_en': 'Open Task View'},
        {'keys': ['Win', 'Space'], 'action_zh': '切換輸入法/鍵盤佈局', 'action_en': 'Switch Input Method/Keyboard Layout'},
        {'keys': ['Win', 'Shift', 'S'], 'action_zh': '開啟圖片剪取工具', 'action_en': 'Open Snipping Tool'},
        {'keys': ['Win', 'Ctrl', 'D'], 'action_zh': '新增虛擬桌面', 'action_en': 'New Virtual Desktop'},
        {'keys': ['Win', 'Ctrl', 'Left'], 'action_zh': '切換到左側虛擬桌面', 'action_en': 'Switch to Left Virtual Desktop'},
        {'keys': ['Win', 'Ctrl', 'Right'], 'action_zh': '切換到右側虛擬桌面', 'action_en': 'Switch to Right Virtual Desktop'},
    ],
    
    # Alt 鍵 (參與多個組合)
    'Alt': [
        {'keys': ['Alt', 'Tab'], 'action_zh': '切換視窗', 'action_en': 'Switch Windows'},
        {'keys': ['Alt', 'F4'], 'action_zh': '關閉視窗或應用程式', 'action_en': 'Close Window or Application'},
        {'keys': ['Alt', 'Enter'], 'action_zh': '顯示被選取項目的內容/屬性', 'action_en': 'Show Properties'},
    ],
    
    # Shift 鍵 (參與多個組合)
    'Shift': [
        {'keys': ['Shift', 'Delete'], 'action_zh': '永久刪除', 'action_en': 'Permanent Delete'},
        {'keys': ['Ctrl', 'Shift', 'N'], 'action_zh': '新建視窗', 'action_en': 'New Window'},
        {'keys': ['Win', 'Shift', 'S'], 'action_zh': '開啟圖片剪取工具', 'action_en': 'Open Snipping Tool'},
        {'keys': ['Ctrl', 'Shift', 'Esc'], 'action_zh': '工作管理員', 'action_en': 'Task Manager'},
    ],
}

# 鍵盤佈局定義（QWERTY）
KEYBOARD_LAYOUT = [
    ['Esc', 'F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8', 'F9', 'F10', 'F11', 'F12'],
    ['`', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '-', '+', 'Backspace'],
    ['Tab', 'Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P', '[', ']', '\\'],
    ['CapsLock', 'A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', ';', "'", 'Enter'],
    ['Shift', 'Z', 'X', 'C', 'V', 'B', 'N', 'M', ',', '.', '/', 'Shift'],
    ['Ctrl', 'Win', 'Alt', 'Space', 'Alt', 'Fn', 'Ctrl'],
]

# 特殊鍵寬度（相對寬度）
KEY_WIDTHS = {
    'Backspace': 2,
    'Tab': 1.5,
    'CapsLock': 1.75,
    'Enter': 2.25,
    'Shift': 2.5,
    'Ctrl': 1.5,
    'Win': 1.25,
    'Alt': 1.5,
    'Space': 6,
    'Fn': 1.25,
}

# 合併內建和自定義快捷鍵
SHORTCUTS_DATA = merge_shortcuts_with_custom(BUILTIN_SHORTCUTS_DATA)

def reload_shortcuts():
    """重新載入快捷鍵（包含自定義）"""
    global SHORTCUTS_DATA
    SHORTCUTS_DATA = merge_shortcuts_with_custom(BUILTIN_SHORTCUTS_DATA)

def get_all_shortcuts_with_key(key):
    """取得包含指定按鍵的所有快捷鍵"""
    return SHORTCUTS_DATA.get(key, [])

def search_shortcuts(query, lang='zh'):
    """搜尋快捷鍵（根據功能描述或按鍵組合）"""
    results = []
    query = query.lower()
    
    for key, shortcuts in SHORTCUTS_DATA.items():
        for shortcut in shortcuts:
            # 搜尋按鍵組合
            keys_str = '+'.join(shortcut['keys']).lower()
            
            # 搜尋功能描述
            action_key = 'action_zh' if lang == 'zh' else 'action_en'
            action = shortcut[action_key].lower()
            
            if query in keys_str or query in action or query in key.lower():
                results.append({
                    'keys': shortcut['keys'],
                    'action': shortcut[action_key],
                    'key': key
                })
    
    return results

def get_keys_with_shortcuts():
    """取得所有具有快捷鍵的按鍵列表"""
    return list(SHORTCUTS_DATA.keys())
