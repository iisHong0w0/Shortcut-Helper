# -*- coding: utf-8 -*-
"""
快捷鍵輔助器主程式
"""

import tkinter as tk
from tkinter import messagebox
import threading
import time
import os
from pynput import keyboard
from config import config
from keyboard_gui import KeyboardGUI
from detail_page import DetailPage
from settings_page import SettingsPage
from custom_shortcuts_page import CustomShortcutsPage

class ShortcutHelper:
    def __init__(self):
        self.root = None
        self.current_page = None
        self.keyboard_listener = None
        
        # Insert 鍵狀態
        self.insert_pressed = False
        self.insert_press_time = 0
        self.is_visible = False
        self.toggle_mode = False
        self.pending_keyboard_refresh = False
        
        # 設定
        self.load_config()
        
        # 初始化 GUI
        self.init_gui()
        
        # 啟動鍵盤監聽
        self.start_keyboard_listener()
    
    def load_config(self):
        """載入配置"""
        self.hold_time = config.get('hold_time', 300) / 1000.0  # 轉換為秒
        self.toggle_mode = config.get('trigger_mode', 'hold') == 'toggle'
        self.transparency = config.get('transparency', 95) / 100.0
    
    def init_gui(self):
        """初始化 GUI"""
        self.root = tk.Tk()
        self.root.title('快捷鍵輔助器_iis20160512@gmail.com')
        try:
            logo_path = os.path.join(os.path.dirname(__file__), 'logo.ico')
            if os.path.exists(logo_path):
                self.root.iconbitmap(logo_path)
        except Exception as e:
            print(f"設定視窗圖示失敗: {e}")
        
        # 設定視窗大小
        window_width = 1000
        window_height = 700
        
        # 置中顯示
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        
        self.root.geometry(f'{window_width}x{window_height}+{x}+{y}')
        
        # 設定透明度
        self.root.attributes('-alpha', self.transparency)
        
        # 設定置頂
        self.root.attributes('-topmost', True)
        
        # 初始隱藏
        self.root.withdraw()
        
        # 顯示主頁面
        self.show_keyboard_page()
        
        # 綁定關閉事件
        self.root.protocol('WM_DELETE_WINDOW', self.hide_window)
    
    def show_keyboard_page(self):
        """顯示鍵盤頁面"""
        # 重新載入快捷鍵（包含自定義）
        from shortcuts_data import reload_shortcuts
        reload_shortcuts()
        
        self.clear_current_page()
        self.current_page = KeyboardGUI(
            self.root,
            on_key_click=self.show_detail_page,
            on_settings_click=self.show_settings_page,
            on_custom_shortcuts_click=self.show_custom_shortcuts_page
        )
        if self.pending_keyboard_refresh and hasattr(self.current_page, 'refresh_keyboard'):
            self.current_page.refresh_keyboard()
        self.pending_keyboard_refresh = False
    
    def show_detail_page(self, key):
        """顯示詳細頁面"""
        self.clear_current_page()
        self.current_page = DetailPage(
            self.root,
            key,
            on_back=self.show_keyboard_page
        )
    
    def show_settings_page(self):
        """顯示設置頁面"""
        self.clear_current_page()
        self.current_page = SettingsPage(
            self.root,
            on_back=self.show_keyboard_page,
            on_save=self.on_settings_saved
        )
    
    def handle_shortcuts_updated(self):
        from shortcuts_data import reload_shortcuts
        reload_shortcuts()
        if isinstance(self.current_page, KeyboardGUI):
            self.current_page.refresh_keyboard()
            self.pending_keyboard_refresh = False
        else:
            self.pending_keyboard_refresh = True
    
    def show_custom_shortcuts_page(self):
        """顯示自訂快捷鍵頁面"""
        self.clear_current_page()
        self.current_page = CustomShortcutsPage(
            self.root,
            on_back=self.show_keyboard_page,
            on_shortcuts_updated=self.handle_shortcuts_updated
        )
    
    def clear_current_page(self):
        """清除當前頁面"""
        if self.current_page:
            # 清理 tooltip
            if hasattr(self.current_page, 'cleanup_all_tooltips'):
                self.current_page.cleanup_all_tooltips()
            
            if hasattr(self.current_page, 'main_frame'):
                self.current_page.main_frame.destroy()
    
    def on_settings_saved(self):
        """設置儲存後的回調"""
        # 重新載入配置
        self.load_config()
        
        # 更新透明度
        self.root.attributes('-alpha', self.transparency)
    
    def show_window(self):
        """顯示視窗"""
        if not self.is_visible:
            self.root.deiconify()
            self.root.lift()
            self.root.focus_force()
            self.is_visible = True
    
    def hide_window(self):
        """隱藏視窗"""
        if self.is_visible:
            # 清理所有 tooltip
            if self.current_page and hasattr(self.current_page, 'cleanup_all_tooltips'):
                self.current_page.cleanup_all_tooltips()
            
            self.root.withdraw()
            self.is_visible = False
            
            # 如果是切換模式，重設狀態
            if self.toggle_mode:
                pass  # 保持狀態
    
    def toggle_window(self):
        """切換視窗顯示"""
        if self.is_visible:
            self.hide_window()
        else:
            self.show_window()
    
    def on_press(self, key):
        """鍵盤按下事件"""
        try:
            # 檢查是否為 Insert 鍵
            if key == keyboard.Key.insert:
                if not self.insert_pressed:
                    self.insert_pressed = True
                    self.insert_press_time = time.time()
                    
                    if self.toggle_mode:
                        # 切換模式：立即切換顯示
                        self.toggle_window()
                    else:
                        # 按住模式：啟動計時器
                        threading.Timer(
                            self.hold_time,
                            self.check_long_press
                        ).start()
        except Exception as e:
            print(f"按鍵事件處理錯誤: {e}")
    
    def on_release(self, key):
        """鍵盤釋放事件"""
        try:
            # 檢查是否為 Insert 鍵
            if key == keyboard.Key.insert:
                self.insert_pressed = False
                
                if not self.toggle_mode:
                    # 按住模式：釋放時隱藏
                    if self.is_visible:
                        self.hide_window()
            
            # Esc 鍵隱藏視窗
            if key == keyboard.Key.esc and self.is_visible:
                self.hide_window()
        
        except Exception as e:
            print(f"按鍵釋放事件處理錯誤: {e}")
    
    def check_long_press(self):
        """檢查是否長按"""
        if self.insert_pressed and not self.toggle_mode:
            # 仍在按住，顯示視窗
            self.show_window()
    
    def start_keyboard_listener(self):
        """啟動鍵盤監聽"""
        self.keyboard_listener = keyboard.Listener(
            on_press=self.on_press,
            on_release=self.on_release
        )
        self.keyboard_listener.start()
    
    def run(self):
        """運行主程式"""
        try:
            print("快捷鍵輔助器已啟動")
            print("按住 Insert 鍵顯示虛擬鍵盤")
            print("按 Esc 鍵隱藏視窗")
            print("---")
            
            self.root.mainloop()
        except KeyboardInterrupt:
            print("\n程式已停止")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """清理資源"""
        if self.keyboard_listener:
            self.keyboard_listener.stop()
        
        if self.root:
            self.root.quit()

def main():
    """主入口"""
    try:
        app = ShortcutHelper()
        app.run()
    except Exception as e:
        print(f"程式執行錯誤: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()

