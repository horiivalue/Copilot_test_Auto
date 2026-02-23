import pyperclip
import pyautogui
import time

def paste_text_via_clipboard(text: str):
    if not isinstance(text, str):
        raise ValueError("text は文字列である必要があります。")

    # クリップボードに文字列をコピー
    pyperclip.copy(text)
    time.sleep(0.1)  # コピーが反映されるまで少し待機

    # 貼り付け（Windows/Linux: Ctrl+V, macOS: Command+V）
    pyautogui.hotkey("ctrl", "v")

if __name__ == "__main__":
    # Copilot を Win キーで起動
    pyautogui.press("win")
    time.sleep(0.5)
    pyautogui.write("copilot")
    pyautogui.press("enter")
    
    time.sleep(2)
    
    # Copilot に質問を入力
    paste_text_via_clipboard("Pythonでスクレイピングツールを作る方法を教えて")
    pyautogui.press("enter") 
