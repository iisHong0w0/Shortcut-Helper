# -*- coding: utf-8 -*-
"""
測試所有模組是否能正常匯入
"""

def test_imports():
    """測試所有模組匯入"""
    print("測試模組匯入...")
    print("-" * 50)
    
    try:
        print("[OK] 測試 config.py...", end=" ")
        import config
        print("成功")
    except Exception as e:
        print(f"失敗: {e}")
    
    try:
        print("[OK] 測試 localization.py...", end=" ")
        import localization
        print("成功")
    except Exception as e:
        print(f"失敗: {e}")
    
    try:
        print("[OK] 測試 shortcuts_data.py...", end=" ")
        import shortcuts_data
        print("成功")
    except Exception as e:
        print(f"失敗: {e}")
    
    try:
        print("[OK] 測試 keyboard_gui.py...", end=" ")
        import keyboard_gui
        print("成功")
    except Exception as e:
        print(f"失敗: {e}")
    
    try:
        print("[OK] 測試 detail_page.py...", end=" ")
        import detail_page
        print("成功")
    except Exception as e:
        print(f"失敗: {e}")
    
    try:
        print("[OK] 測試 settings_page.py...", end=" ")
        import settings_page
        print("成功")
    except Exception as e:
        print(f"失敗: {e}")
    
    print("-" * 50)
    print("\n測試依賴套件...")
    print("-" * 50)
    
    try:
        print("[OK] 測試 pynput...", end=" ")
        from pynput import keyboard
        print("成功")
    except Exception as e:
        print(f"失敗: {e}")
        print("  請執行: pip install pynput")
    
    try:
        print("[OK] 測試 PIL (Pillow)...", end=" ")
        from PIL import Image
        print("成功")
    except Exception as e:
        print(f"失敗: {e}")
        print("  請執行: pip install Pillow")
    
    try:
        print("[OK] 測試 tkinter...", end=" ")
        import tkinter
        print("成功")
    except Exception as e:
        print(f"失敗: {e}")
        print("  tkinter 應該是 Python 內建的，請檢查 Python 安裝")
    
    print("-" * 50)
    print("\n測試快捷鍵資料...")
    print("-" * 50)
    
    try:
        from shortcuts_data import SHORTCUTS_DATA, get_keys_with_shortcuts, search_shortcuts
        
        keys_count = len(get_keys_with_shortcuts())
        print(f"[OK] 已載入 {keys_count} 個有快捷鍵的按鍵")
        
        total_shortcuts = sum(len(shortcuts) for shortcuts in SHORTCUTS_DATA.values())
        print(f"[OK] 總共 {total_shortcuts} 個快捷鍵組合")
        
        # 測試搜尋
        results = search_shortcuts("複製", "zh")
        print(f"[OK] 搜尋「複製」找到 {len(results)} 個結果")
        
    except Exception as e:
        print(f"[ERROR] 快捷鍵資料測試失敗: {e}")
    
    print("-" * 50)
    print("\n[完成] 測試完成！如果所有測試都通過，可以執行 main.py 啟動程式。")
    print("執行命令: python main.py")

if __name__ == '__main__':
    test_imports()

