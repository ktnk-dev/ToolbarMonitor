import os
import ctypes


class Folder:
    @staticmethod
    def create(folder_name: str) -> str:
        if not os.path.exists(folder_name): os.mkdir(folder_name)    
        return folder_name
    
    @staticmethod
    def delete(folder_name: str):
        if not os.path.exists(folder_name): raise FileNotFoundError
        try: os.remove(os.path.join(folder_name, 'desktop.ini'))
        except: pass
        ctypes.windll.kernel32.SetFileAttributesW(folder_name, 0x80)
        os.rmdir(folder_name)
    
    @staticmethod
    def set_icon(folder_name: str, icon_index=0):
        if not os.path.exists(folder_name): raise FileNotFoundError

        dll = r'C:\Windows\System32\shell32.dll'
        ini_path = os.path.join(folder_name, 'desktop.ini')
        ini_content = [
            '[.ShellClassInfo]',
            f'IconResource={dll},{icon_index}',
            '[ViewState]',
            'Mode=',
            'Vid=',
            'FolderType=Documents'
        ]

        with open(ini_path, 'w', encoding='utf-16') as f:
            f.write('\r\n'.join(ini_content))

        # 3. Устанавливаем атрибуты через Windows API
        FILE_ATTRIBUTE_READONLY = 0x01
        FILE_ATTRIBUTE_HIDDEN = 0x02
        FILE_ATTRIBUTE_SYSTEM = 0x04

        # Атрибут Read-only для папки (обязательно для отображения иконки)
        ctypes.windll.kernel32.SetFileAttributesW(folder_name, FILE_ATTRIBUTE_READONLY)

        # Атрибуты Hidden и System для самого файла desktop.ini
        ctypes.windll.kernel32.SetFileAttributesW(ini_path, FILE_ATTRIBUTE_HIDDEN | FILE_ATTRIBUTE_SYSTEM)
