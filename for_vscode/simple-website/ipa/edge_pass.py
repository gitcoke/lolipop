from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
# 方法1: パスを直接指定する場合
driver = webdriver.Edge(service=EdgeService(executable_path=r'C:\Users\T6800080\Downloads\edgedriver_win64\msedgedriver.exe')) # 'C:/path/to/' は実際のパスに置き換えてください
# 方法2: webdriver_manager を利用する場合 (自動でダウンロード・管理してくれる便利なライブラリ)
driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
# 以降の Selenium の処理
