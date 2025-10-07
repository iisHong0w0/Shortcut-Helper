# -*- coding: utf-8 -*-
"""
自定義快捷鍵管理頁面
"""

import tkinter as tk
from tkinter import ttk, messagebox
from localization import get_text
from config import config
from theme import get_color
from custom_shortcuts import (
    get_all_custom_shortcuts,
    add_custom_shortcut,
    delete_custom_shortcut,
    update_custom_shortcut
)

SOURCE_LABELS = {
    'builtin': {'zh': '預設', 'en': 'Built-in'},
    'custom': {'zh': '自訂', 'en': 'Custom'}
}


class CustomShortcutsPage:
    def __init__(self, master, on_back=None, on_shortcuts_updated=None):
        self.master = master
        self.on_back = on_back
        self.on_shortcuts_updated = on_shortcuts_updated
        self.editing_shortcut = None  # 正在編輯的快捷鍵

        self.setup_ui()

    def handle_back(self):
        if self.on_back:
            self.on_back()

    def notify_shortcuts_updated(self):
        if self.on_shortcuts_updated:
            self.on_shortcuts_updated()

    def setup_ui(self):
        """設置UI"""
        lang = config.get('language', 'zh')
        theme_mode = config.get('theme_mode', 'dark')

        # 主容器
        self.main_frame = tk.Frame(self.master, bg=get_color('bg_primary', theme_mode))
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # 標題欄
        header_frame = tk.Frame(self.main_frame, bg=get_color('bg_secondary', theme_mode), height=60)
        header_frame.pack(fill=tk.X, side=tk.TOP)
        header_frame.pack_propagate(False)

        # 返回按鈕
        back_btn = tk.Button(
            header_frame,
            text="← " + get_text('back', lang),
            font=('Microsoft YaHei UI', 12),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode),
            activebackground=get_color('bg_tertiary', theme_mode),
            activeforeground=get_color('text_primary', theme_mode),
            bd=0,
            cursor='hand2',
            command=self.handle_back
        )
        back_btn.pack(side=tk.LEFT, padx=20, pady=15)

        # 標題
        title = tk.Label(
            header_frame,
            text=get_text('custom_shortcuts_title', lang) if lang == 'zh' else 'Custom Shortcuts Management',
            font=('Microsoft YaHei UI', 16, 'bold'),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode)
        )
        title.pack(side=tk.LEFT, padx=20)

        # 內容區域
        content_frame = tk.Frame(self.main_frame, bg=get_color('bg_primary', theme_mode))
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # 左側：快捷鍵列表
        left_frame = tk.Frame(content_frame, bg=get_color('bg_primary', theme_mode))
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        list_title = tk.Label(
            left_frame,
            text=get_text('custom_shortcuts_list', lang) if lang == 'zh' else 'Custom Shortcuts List',
            font=('Microsoft YaHei UI', 14, 'bold'),
            bg=get_color('bg_primary', theme_mode),
            fg=get_color('text_primary', theme_mode)
        )
        list_title.pack(anchor=tk.W, pady=(0, 10))

        # 快捷鍵列表（使用 Treeview）
        list_frame = tk.Frame(left_frame, bg=get_color('bg_secondary', theme_mode))
        list_frame.pack(fill=tk.BOTH, expand=True)

        columns = ('key', 'combo', 'description', 'type', 'source')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)

        self.tree.heading('key', text=get_text('key', lang) if lang == 'zh' else 'Key')
        self.tree.heading('combo', text=get_text('combination', lang) if lang == 'zh' else 'Combination')
        self.tree.heading('description', text=get_text('description', lang) if lang == 'zh' else 'Description')
        self.tree.heading('type', text=get_text('exec_type', lang) if lang == 'zh' else 'Type')
        self.tree.heading('source', text='來源' if lang == 'zh' else 'Source')

        self.tree.column('key', width=70, anchor='center')
        self.tree.column('combo', width=160)
        self.tree.column('description', width=220)
        self.tree.column('type', width=80, anchor='center')
        self.tree.column('source', width=70, anchor='center')

        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree.bind('<Double-1>', self.on_tree_double_click)

        # 列表操作按鈕
        list_btn_frame = tk.Frame(left_frame, bg=get_color('bg_primary', theme_mode))
        list_btn_frame.pack(fill=tk.X, pady=(10, 0))

        edit_btn = tk.Button(
            list_btn_frame,
            text=get_text('edit', lang) if lang == 'zh' else 'Edit',
            font=('Microsoft YaHei UI', 10),
            bg=get_color('btn_primary', theme_mode),
            fg='white',
            activebackground=get_color('btn_hover', theme_mode),
            activeforeground='white',
            bd=0,
            cursor='hand2',
            padx=20,
            pady=8,
            command=self.edit_selected
        )
        edit_btn.pack(side=tk.LEFT, padx=(0, 10))

        delete_btn = tk.Button(
            list_btn_frame,
            text=get_text('delete', lang) if lang == 'zh' else 'Delete',
            font=('Microsoft YaHei UI', 10),
            bg=get_color('error', theme_mode),
            fg='white',
            activebackground='#D32F2F',
            activeforeground='white',
            bd=0,
            cursor='hand2',
            padx=20,
            pady=8,
            command=self.delete_selected
        )
        delete_btn.pack(side=tk.LEFT)

        # 右側：添加/編輯表單
        right_frame = tk.Frame(content_frame, bg=get_color('bg_secondary', theme_mode), width=420)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(10, 0))
        right_frame.pack_propagate(False)

        form_title = tk.Label(
            right_frame,
            text=get_text('add_shortcut', lang) if lang == 'zh' else 'Add Shortcut',
            font=('Microsoft YaHei UI', 14, 'bold'),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode)
        )
        form_title.pack(anchor=tk.W, padx=20, pady=(20, 10))

        form_frame = tk.Frame(right_frame, bg=get_color('bg_secondary', theme_mode))
        form_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        self.create_form_item(form_frame, 'main_key', lang, theme_mode)
        self.create_modifiers_selection(form_frame, lang, theme_mode)
        self.create_form_item(form_frame, 'description_zh', lang, theme_mode)
        self.create_form_item(form_frame, 'description_en', lang, theme_mode)
        self.create_exec_type_selection(form_frame, lang, theme_mode)
        self.create_form_item(form_frame, 'exec_value', lang, theme_mode, multiline=True)

        btn_frame = tk.Frame(form_frame, bg=get_color('bg_secondary', theme_mode))
        btn_frame.pack(fill=tk.X, pady=(20, 0))

        self.save_btn = tk.Button(
            btn_frame,
            text=get_text('add', lang) if lang == 'zh' else 'Add',
            font=('Microsoft YaHei UI', 11, 'bold'),
            bg=get_color('success', theme_mode),
            fg='white',
            activebackground=get_color('success_hover', theme_mode),
            activeforeground='white',
            bd=0,
            cursor='hand2',
            padx=30,
            pady=10,
            command=self.save_shortcut
        )
        self.save_btn.pack(side=tk.LEFT, padx=(0, 10))

        self.cancel_btn = tk.Button(
            btn_frame,
            text=get_text('cancel', lang) if lang == 'zh' else 'Cancel',
            font=('Microsoft YaHei UI', 11),
            bg=get_color('bg_tertiary', theme_mode),
            fg=get_color('text_primary', theme_mode),
            activebackground=get_color('bg_primary', theme_mode),
            activeforeground=get_color('text_primary', theme_mode),
            bd=0,
            cursor='hand2',
            padx=30,
            pady=10,
            command=self.clear_form
        )
        self.cancel_btn.pack(side=tk.LEFT)

        self.load_shortcuts()

    def create_form_item(self, parent, field_name, lang, theme_mode, multiline=False):
        label_text = {
            'main_key': '主要按鍵' if lang == 'zh' else 'Main Key',
            'description_zh': '中文描述' if lang == 'zh' else 'Description (ZH)',
            'description_en': '英文描述' if lang == 'zh' else 'Description (EN)',
            'exec_value': '執行內容' if lang == 'zh' else 'Execution Value'
        }

        label = tk.Label(
            parent,
            text=label_text.get(field_name, field_name),
            font=('Microsoft YaHei UI', 10),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode)
        )
        label.pack(anchor=tk.W, pady=(10, 5))

        if multiline:
            text_widget = tk.Text(
                parent,
                font=('Microsoft YaHei UI', 10),
                bg=get_color('input_bg', theme_mode),
                fg=get_color('input_fg', theme_mode),
                insertbackground=get_color('text_primary', theme_mode),
                bd=1,
                relief=tk.SOLID,
                height=3
            )
            text_widget.pack(fill=tk.X, pady=(0, 5))
            setattr(self, f'{field_name}_input', text_widget)
        else:
            entry = tk.Entry(
                parent,
                font=('Microsoft YaHei UI', 10),
                bg=get_color('input_bg', theme_mode),
                fg=get_color('input_fg', theme_mode),
                insertbackground=get_color('text_primary', theme_mode),
                bd=1,
                relief=tk.SOLID
            )
            entry.pack(fill=tk.X, pady=(0, 5))
            setattr(self, f'{field_name}_input', entry)

    def create_modifiers_selection(self, parent, lang, theme_mode):
        label = tk.Label(
            parent,
            text='修飾鍵' if lang == 'zh' else 'Modifiers',
            font=('Microsoft YaHei UI', 10),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode)
        )
        label.pack(anchor=tk.W, pady=(10, 5))

        modifiers_frame = tk.Frame(parent, bg=get_color('bg_secondary', theme_mode))
        modifiers_frame.pack(fill=tk.X, pady=(0, 5))

        self.modifier_vars = {}
        for modifier in ['Ctrl', 'Alt', 'Shift', 'Win']:
            var = tk.BooleanVar(value=False)
            self.modifier_vars[modifier] = var

            cb = tk.Checkbutton(
                modifiers_frame,
                text=modifier,
                variable=var,
                font=('Microsoft YaHei UI', 9),
                bg=get_color('bg_secondary', theme_mode),
                fg=get_color('text_primary', theme_mode),
                selectcolor=get_color('bg_tertiary', theme_mode),
                activebackground=get_color('bg_secondary', theme_mode),
                activeforeground=get_color('text_primary', theme_mode)
            )
            cb.pack(side=tk.LEFT, padx=(0, 15))

    def create_exec_type_selection(self, parent, lang, theme_mode):
        label = tk.Label(
            parent,
            text='執行類型' if lang == 'zh' else 'Execution Type',
            font=('Microsoft YaHei UI', 10),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode)
        )
        label.pack(anchor=tk.W, pady=(10, 5))

        type_frame = tk.Frame(parent, bg=get_color('bg_secondary', theme_mode))
        type_frame.pack(fill=tk.X, pady=(0, 5))

        self.exec_type_var = tk.StringVar(value='keys')

        keys_rb = tk.Radiobutton(
            type_frame,
            text='按鍵組合' if lang == 'zh' else 'Key Combination',
            variable=self.exec_type_var,
            value='keys',
            font=('Microsoft YaHei UI', 9),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode),
            selectcolor=get_color('bg_tertiary', theme_mode),
            activebackground=get_color('bg_secondary', theme_mode),
            activeforeground=get_color('text_primary', theme_mode)
        )
        keys_rb.pack(side=tk.LEFT, padx=(0, 20))

        cmd_rb = tk.Radiobutton(
            type_frame,
            text='CMD 指令' if lang == 'zh' else 'CMD Command',
            variable=self.exec_type_var,
            value='cmd',
            font=('Microsoft YaHei UI', 9),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode),
            selectcolor=get_color('bg_tertiary', theme_mode),
            activebackground=get_color('bg_secondary', theme_mode),
            activeforeground=get_color('text_primary', theme_mode)
        )
        cmd_rb.pack(side=tk.LEFT)

    def load_shortcuts(self):
        lang = config.get('language', 'zh')

        for item in self.tree.get_children():
            self.tree.delete(item)

        shortcuts = get_all_custom_shortcuts()

        for shortcut in shortcuts:
            combo = ' + '.join(shortcut['keys'])
            description = shortcut['action_zh'] if lang == 'zh' else shortcut['action_en']
            exec_type = '按鍵' if shortcut['exec_type'] == 'keys' else 'CMD'
            source_label = SOURCE_LABELS.get(shortcut.get('source', 'custom'), {}).get(lang, shortcut.get('source', 'custom'))

            self.tree.insert('', tk.END, values=(
                shortcut['key'],
                combo,
                description,
                exec_type,
                source_label
            ), tags=(str(shortcut),))

    def on_tree_double_click(self, event):
        self.edit_selected()

    def parse_selected_shortcut(self):
        selection = self.tree.selection()
        if not selection:
            return None
        item = self.tree.item(selection[0])
        import ast
        shortcut_str = item['tags'][0]
        return ast.literal_eval(shortcut_str)

    def edit_selected(self):
        shortcut = self.parse_selected_shortcut()
        if not shortcut:
            messagebox.showwarning("警告", "請先選擇要編輯的快捷鍵")
            return

        if shortcut.get('source') == 'builtin':
            messagebox.showinfo("提示", "編輯預設快捷鍵會建立自訂覆蓋版本")

        self.main_key_input.delete(0, tk.END)
        self.main_key_input.insert(0, shortcut['key'])

        for modifier in self.modifier_vars:
            self.modifier_vars[modifier].set(modifier in shortcut['keys'])

        self.description_zh_input.delete(0, tk.END)
        self.description_zh_input.insert(0, shortcut['action_zh'])

        self.description_en_input.delete(0, tk.END)
        self.description_en_input.insert(0, shortcut['action_en'])

        self.exec_type_var.set(shortcut['exec_type'])

        self.exec_value_input.delete('1.0', tk.END)
        self.exec_value_input.insert('1.0', shortcut['exec_value'])

        self.editing_shortcut = shortcut

        lang = config.get('language', 'zh')
        self.save_btn.config(text=get_text('update', lang) if lang == 'zh' else 'Update')

    def delete_selected(self):
        shortcut = self.parse_selected_shortcut()
        if not shortcut:
            messagebox.showwarning("警告", "請先選擇要刪除的快捷鍵")
            return

        if not messagebox.askyesno("確認", "確定要刪除此快捷鍵嗎？"):
            return

        source = shortcut.get('source', 'custom')
        success, message = delete_custom_shortcut(shortcut['key'], shortcut['keys'], source=source if source in ('builtin', 'custom') else 'custom')

        if success:
            messagebox.showinfo("成功", message)
            self.notify_shortcuts_updated()
            self.load_shortcuts()
        else:
            messagebox.showerror("錯誤", message)

    def save_shortcut(self):
        lang = config.get('language', 'zh')

        main_key = self.main_key_input.get().strip()
        normalized_main_key = main_key.upper() if len(main_key) == 1 else main_key
        description_zh = self.description_zh_input.get().strip()
        description_en = self.description_en_input.get().strip()
        exec_type = self.exec_type_var.get()
        exec_value = self.exec_value_input.get('1.0', tk.END).strip()

        if not main_key:
            messagebox.showerror("錯誤", "請輸入主要按鍵")
            return
        if not description_zh or not description_en:
            messagebox.showerror("錯誤", "請輸入中英文描述")
            return
        if not exec_value:
            messagebox.showerror("錯誤", "請輸入執行內容")
            return

        keys = []
        for modifier, var in self.modifier_vars.items():
            if var.get():
                keys.append(modifier)
        if normalized_main_key not in keys:
            keys.append(normalized_main_key)

        if self.editing_shortcut:
            source = self.editing_shortcut.get('source', 'custom')
            success, message = update_custom_shortcut(
                self.editing_shortcut['key'],
                self.editing_shortcut['keys'],
                normalized_main_key,
                keys,
                description_zh,
                description_en,
                exec_type,
                exec_value,
                source=source if source in ('builtin', 'custom') else 'custom'
            )
        else:
            success, message = add_custom_shortcut(
                normalized_main_key,
                keys,
                description_zh,
                description_en,
                exec_type,
                exec_value
            )

        if success:
            messagebox.showinfo("成功", message)
            self.clear_form()
            self.load_shortcuts()
            self.notify_shortcuts_updated()
        else:
            messagebox.showerror("錯誤", message)

    def clear_form(self):
        lang = config.get('language', 'zh')

        self.main_key_input.delete(0, tk.END)
        self.description_zh_input.delete(0, tk.END)
        self.description_en_input.delete(0, tk.END)
        self.exec_value_input.delete('1.0', tk.END)

        for var in self.modifier_vars.values():
            var.set(False)

        self.exec_type_var.set('keys')

        self.editing_shortcut = None
        self.save_btn.config(text=get_text('add', lang) if lang == 'zh' else 'Add')

